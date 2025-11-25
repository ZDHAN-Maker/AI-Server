import express from "express";
import cors from "cors";
import axios from "axios";
import gemmaRoute from "./local-server/routes/GemmaRoute.js";

const app = express();
app.use(cors());
app.use(express.json());

const OLLAMA_URL = "http://localhost:11434/api/generate";
const MODEL = "qwen2.5:7b-instruct-q4_K_M";

// ROUTE UTAMA UNTUK GENERATE QUIZ
app.post("/generate", async (req, res) => {
    try {
        const { prompt } = req.body;

        if (!prompt) {
            return res.status(400).json({ 
                success: false, 
                error: "Prompt is required" 
            });
        }

        const response = await axios.post(OLLAMA_URL, {
            model: MODEL,
            prompt,
            stream: false
        });

        return res.json({
            success: true,
            raw: response.data
        });

    } catch (err) {
        return res.status(500).json({
            success: false,
            error: err.message
        });
    }
});
app.use("/api/quiz", gemmaRoute);

const PORT = 8000;
app.listen(PORT, () => console.log(`AI Server running at http://localhost:${PORT}`));
