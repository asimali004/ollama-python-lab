import asyncio
import unittest
from unittest.mock import patch
import project as p
ollama=p.ollama

class EvidenceDeskTests(unittest.TestCase):
    def setUp(self):
        self.attempts=[]
        def denied(*a,**kw):
            self.attempts.append("network")
            raise AssertionError("Unplanned network attempt")
        self.patches=[patch("socket.create_connection",side_effect=denied),
                      patch("socket.socket.connect",side_effect=denied)]
        for x in self.patches:x.start()
    def tearDown(self):
        for x in reversed(self.patches):x.stop()
        self.assertFalse(self.attempts)
    def execute(self,mode="normal",question=None,stream=False):
        fixture=p.FixtureServer(mode)
        c=fixture.sync_client()
        try:return p.ask(c,question or p.DEMO_QUESTIONS[0],stream=stream),fixture
        finally:c.close()
    def test_actual_sdk_structured_chat_exact_citation(self):
        answer,f=self.execute()
        self.assertEqual(answer.answer,p.NOTES["NOTE-01"])
        self.assertEqual(answer.citations[0].source_id,"NOTE-01")
        self.assertEqual(answer.status,"supported")
        self.assertEqual(len(f.calls),1)
        method,path,body=f.calls[0]
        self.assertEqual((method,path),("POST","/api/chat"))
        self.assertEqual(body["format"],p.Answer.model_json_schema())
        self.assertEqual(body["model"],p.FIXTURE_MODEL)
    def test_second_question_gets_correct_note(self):
        result,_=self.execute(question=p.DEMO_QUESTIONS[1])
        self.assertEqual(result.citations[0].source_id,"NOTE-02")
        self.assertEqual(result.answer,p.NOTES["NOTE-02"])
    def test_unknown_question_abstains(self):
        r,_=self.execute(question=p.DEMO_QUESTIONS[2])
        self.assertEqual(r.model_dump(),{"status":"unsupported","answer":"","citations":[]})
    def test_streaming_matches_nonstream(self):
        stream,f=self.execute(stream=True)
        normal,_=self.execute()
        self.assertEqual(stream.model_dump(),normal.model_dump())
        self.assertTrue(f.calls[0][2]["stream"])
    def test_stream_failure_is_not_partial_answer(self):
        with self.assertRaises(ollama.ResponseError):self.execute(mode="stream_error",stream=True)
    def test_bad_citation_is_rejected(self):
        with self.assertRaisesRegex(p.EvidenceError,"source ID"):self.execute(mode="bad_citation")
    def test_bad_json_and_model_error(self):
        with self.assertRaisesRegex(p.EvidenceError,"Invalid structured"):self.execute(mode="bad_json")
        with self.assertRaises(ollama.ResponseError) as ctx:self.execute(mode="missing_model")
        self.assertEqual(ctx.exception.status_code,404)
    def test_invalid_evidence_and_added_claim_rejected(self):
        import json
        ev={"NOTE-01":p.NOTES["NOTE-01"]}
        cheating={"status":"supported","answer":ev["NOTE-01"]+" Everyone must comply.",
                  "citations":[{"source_id":"NOTE-01","quote":ev["NOTE-01"]}]}
        with self.assertRaisesRegex(p.EvidenceError,"additional claims"):
            p.parse_and_verify(json.dumps(cheating),ev)
        cheating["answer"]="changed";cheating["citations"][0]["quote"]="changed"
        with self.assertRaisesRegex(p.EvidenceError,"exact retrieved note"):
            p.parse_and_verify(json.dumps(cheating),ev)
    def test_async_client_concurrent_stream(self):
        async def run():
            f=p.FixtureServer();c=f.async_client()
            try:
                a,b=await asyncio.gather(p.ask_async(c,p.DEMO_QUESTIONS[0],stream=True),
                                         p.ask_async(c,p.DEMO_QUESTIONS[2]))
                self.assertEqual(a.citations[0].source_id,"NOTE-01")
                self.assertEqual(b.status,"unsupported")
                self.assertEqual(len(f.calls),2)
            finally:await c.close()
        asyncio.run(run())
    def test_local_gate_disallows_uninstalled_and_cloud(self):
        class LocalStub:
            class Installed:
                model="existing:tiny"
                size=42
            def list(self):return type("ListResponse",(),{"models":[self.Installed()]})()
        c=LocalStub();p.check_local_model(c,"existing:tiny")
        for name in ("not-present","cloud-model:latest","https://example.invalid/model"):
            with self.subTest(name=name),self.assertRaises(ValueError):p.check_local_model(c,name)
if __name__=="__main__":unittest.main(verbosity=2)
