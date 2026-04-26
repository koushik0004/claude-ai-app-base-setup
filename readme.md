The video **"Claude Code + OpenRouter = Free UNLIMITED Coding"** by Bart Slodyczka provides a comprehensive guide on how to bypass the hardware and cost limitations of Claude Code by using **OpenRouter** to access free cloud-hosted AI models.

### **Video Summary & Key Insights**
* **The Hardware Problem:** Most high-end coding models require significant VRAM (e.g., 14GB+ for even small models), making them impossible to run on standard laptops or low-power devices like a Raspberry Pi [[00:16](http://www.youtube.com/watch?v=p4KD56w2kpc&t=16)].
* **The OpenRouter Solution:** By using OpenRouter, you can access hundreds of cloud-hosted models (Claude, GPT, Gemini, and open-source models like Qwen) with a single API key [[01:07](http://www.youtube.com/watch?v=p4KD56w2kpc&t=67)].
* **Zero Cost Coding:** Many models on OpenRouter (like Qwen 3 Coder 480B) are completely free with $0 input and output tokens [[01:42](http://www.youtube.com/watch?v=p4KD56w2kpc&t=102)].
* **Flexibility:** You can easily swap between free models or high-performance paid models (like DeepSeek/MiniAX) by changing a single line in your configuration [[07:30](http://www.youtube.com/watch?v=p4KD56w2kpc&t=450)].

---

### **Steps to Use Claude Code for Free**
1.  **Installation:** Install the Claude Code CLI via npm: `npm install -g @anthropic-ai/claude-code` [[02:05](http://www.youtube.com/watch?v=p4KD56w2kpc&t=125)].
2.  **API Key:** Create an account on [OpenRouter.ai](https://openrouter.ai/) and generate a new API key [[03:21](http://www.youtube.com/watch?v=p4KD56w2kpc&t=201)].
3.  **Model Selection:** Browse the "Free" models on OpenRouter. The video suggests using `openrouter/free` for the most reliable connection [[04:40](http://www.youtube.com/watch?v=p4KD56w2kpc&t=280)].
4.  **Configuration:** Update your `settings.json` file to point the CLI toward OpenRouter instead of Anthropic's servers.

---

### **`settings.json` Tweaks**
To enable free access, you must add these four variables to the `environmentVariables` block of your configuration:

* **`OPENROUTER_API_KEY`**: Your unique key from OpenRouter [[03:00](http://www.youtube.com/watch?v=p4KD56w2kpc&t=180)].
* **`ANTHROPIC_BASE_URL`**: Set this to `https://openrouter.ai/api/v1` [[03:00](http://www.youtube.com/watch?v=p4KD56w2kpc&t=180)].
* **`ANTHROPIC_O_TOKEN`**: Enter the model slug, such as `openrouter/free` or `qwen/qwen-2.5-coder-32b-instruct` [[04:03](http://www.youtube.com/watch?v=p4KD56w2kpc&t=243)].
* **`ANTHROPIC_API_KEY`**: **Crucial!** This must be set to an empty string (`""`) to force the CLI to use the OpenRouter gateway [[03:10](http://www.youtube.com/watch?v=p4KD56w2kpc&t=190)].

---

### **Generated Documentation**
I have compiled all the steps, settings, and pro-tips into a `README.md` file for your reference.

Your README.md file is ready
[file-tag: code-generated-file-0-1777098093337761483]

*Note: If you encounter rate limits on specific free models, try switching the `ANTHROPIC_O_TOKEN` to a different model or using the `openrouter/free` router which automatically handles load balancing [[05:43](http://www.youtube.com/watch?v=p4KD56w2kpc&t=343)].*



http://googleusercontent.com/youtube_content/1