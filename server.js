// 정적 서버 — Railway/로컬 공용. 추후 온라인 멀티(Colyseus)를 여기에 얹는다.
import express from "express";
import { fileURLToPath } from "url";
import { dirname } from "path";

const __dirname = dirname(fileURLToPath(import.meta.url));
const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.static(__dirname));

app.get("/health", (_req, res) => res.send("ok"));

app.listen(PORT, () => {
  console.log(`🦖 godzilla-doodle running on http://localhost:${PORT}`);
});
