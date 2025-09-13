const express = require("express");
const mongoose = require("mongoose");
const cors = require("cors");
const bodyParser = require("body-parser");

const app = express();
const PORT = 5001;

// Middleware
app.use(cors());
app.use(bodyParser.json());

// MongoDB Connection
mongoose.connect("mongodb://localhost:27017/voting_db", {
    useNewUrlParser: true,
    useUnifiedTopology: true,
}).then(() => console.log("✅ Connected to MongoDB"))
  .catch(err => console.error("❌ MongoDB connection error:", err));

// User Schema
const userSchema = new mongoose.Schema({
    email: String,
    password: String,
    hasVoted: { type: Boolean, default: false },
    vote: { type: String, default: null }
});

const User = mongoose.model("User", userSchema);

// Login Route
app.post("/login", async (req, res) => {
    const { email, password } = req.body;

    try {
        const user = await User.findOne({ email });

        if (!user) return res.status(401).json({ message: "User not found" });
        if (user.password !== password) return res.status(401).json({ message: "Invalid password" });

        res.json({ hasVoted: user.hasVoted });
    } catch (err) {
        console.error(err);
        res.status(500).json({ message: "Server error" });
    }
});

// Vote Route
app.post("/vote", async (req, res) => {
    const { email, category } = req.body;

    try {
        const user = await User.findOne({ email });

        if (!user) return res.status(404).json({ message: "User not found" });
        if (user.hasVoted) return res.status(403).json({ message: "You have already voted" });

        user.hasVoted = true;
        user.vote = category;
        await user.save();

        res.json({ message: "Vote recorded" });
    } catch (err) {
        console.error(err);
        res.status(500).json({ message: "Server error" }
            
        );
    }
});

// Start Server
app.listen(PORT, () => {
    console.log(`🚀 Server running at http://localhost:${PORT}`);
});
