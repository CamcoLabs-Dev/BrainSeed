# Open BrainSeed in Codex or Claude Code

For the guided setup, choose one assistant that can run commands in a local folder. Keep a local copy of this repository and start the assistant from its root, the folder that contains `README.md` and `AGENTS.md`. BrainSeed's `search`, `db`, and `doctor` commands also work directly in a terminal without a model account. [Before you install](before-you-install.md)

To get a local copy, download and extract the source from GitHub or run `git clone https://github.com/Rcaramazana/BrainSeed.git`. [BrainSeed repository](https://github.com/Rcaramazana/BrainSeed)

## Codex

**Desktop.** Open the ChatGPT desktop app, select **Codex**, and sign in. Use **+** beside **Projects**, choose **Local**, name the project `BrainSeed`, and add the checkout under **Source folders**. If the project already exists, use **Edit project** to attach the checkout and make it the primary folder. Start a chat in that project. [Open a local project](https://learn.chatgpt.com/training/codex-lab/index.html?step=project) · [Project folders and settings](https://learn.chatgpt.com/docs/projects#use-local-projects-for-folders-and-codebases)

**Terminal.** Install the Codex CLI, then start it from the checkout and complete the sign-in if prompted. Codex reads the project's `AGENTS.md` at startup. [Codex CLI setup](https://learn.chatgpt.com/docs/codex/cli) · [Codex project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

```sh
cd "/path/to/BrainSeed"
codex
```

**Access.** Local Codex is included in ChatGPT plans, including Free, with plan-specific usage limits. The local clients also support usage-based API access. [ChatGPT plan access](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [Authentication options](https://learn.chatgpt.com/docs/auth#openai-authentication)

## Claude Code

**Desktop.** Sign in to Claude Desktop, open the **Code** tab, and start a session. In the environment selector under the message box, choose **Local**. From the folder menu, choose **Open folder…** and select the BrainSeed checkout. The folder is the working project for this local session. [Claude Code desktop setup](https://code.claude.com/docs/en/desktop-quickstart)

**Terminal.** Install Claude Code, start it from the checkout, and follow the sign-in prompts. BrainSeed's `CLAUDE.md` imports the shared `AGENTS.md`, so both agents have the same project instructions. [Claude Code quickstart](https://code.claude.com/docs/en/quickstart) · [Claude Code instruction imports](https://code.claude.com/docs/en/memory#share-one-file-with-other-coding-tools)

```sh
cd "/path/to/BrainSeed"
claude
```

**Access.** The desktop Code tab requires an eligible Claude subscription. The Claude Code CLI also supports Claude Console and other documented access options. [Desktop access](https://code.claude.com/docs/en/desktop-quickstart) · [CLI access](https://code.claude.com/docs/en/quickstart#before-you-begin)

## Verify your first session

1. Paste the setup prompt into the local session. Ask the assistant to confirm that its working folder contains `README.md` and `AGENTS.md`. [Copy-and-paste prompt](onboarding.md#copy-and-paste-prompt)
2. Have the assistant follow the README install steps in the local `.venv` and run `brainseed doctor`. Look for exit code `0` and `"status": "ok"`. If the shell cannot find the command after installation, invoke `.venv/bin/brainseed doctor` on macOS or Linux, or `.\.venv\Scripts\brainseed.exe doctor` in PowerShell. [Install and verify](../README.md#install-and-verify)
3. Verify one result using the synthetic Markdown or inventory example. Once you have a result, give the assistant the specific notes directory or database path for the workflow you chose. Grant access to those files using the client's permissions if needed. Keep your working data outside the code checkout. [Markdown example](../README.md#search-your-first-note) · [Inventory example](structured-data.md#try-an-inventory-example)

File access and command execution in these sessions are local. When you use a hosted model, prompts and selected file or tool output may be sent to the provider. Use synthetic data for the first run and share only what the workflow needs. [Codex data terms](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan) · [Claude Code data usage](https://code.claude.com/docs/en/data-usage)
