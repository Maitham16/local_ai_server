# Build a Private AI Server with Ollama and Python

This project uses Python’s standard library to send one sample note and a question to a local Ollama model. It includes a connection check, a complete example and a fictional note. You can follow the core build on one computer.

## 1. Set up Ollama and Python

Install [Python](https://www.python.org/downloads/), [Ollama](https://ollama.com/download) and your preferred editor. The tutorial uses [VS Code](https://code.visualstudio.com/). Start Ollama and use a terminal to check the installations.

```text
python3 --version
ollama --version
ollama pull qwen3:1.7b
ollama list
```

In Windows PowerShell, use `py --version` and replace `python3` with `py` in the later commands. The pull needs internet access and downloads about 1.4 GB. Model memory and response speed depend on your computer. The exercises were run with Ollama 0.40.13 and Python 3.13 on macOS, with a separate Linux lab for the network check.

The default address is `http://127.0.0.1:11434`. Use a local model. To disable Ollama’s cloud features completely, see the [local settings in Ollama’s FAQ](https://docs.ollama.com/faq#how-do-i-disable-cloud-features).

## 2. Open the downloads

- **Starter ZIP**. Extract it and open the `Local-AI-Server-Starter` folder. Both Python files begin empty. The sample note is supplied.
- **Complete ZIP**. Extract it separately. The complete scripts let you check your work or try the tutorial before writing the code.

The tutorial’s first connection check types a literal URL. The complete file adds a small option to override the base address with `OLLAMA_URL`. On this Mac’s isolated recording server the port was 11435. For a standard installation keep port 11434.

## 3. Run the connection check

```text
python3 check_server.py
```

Look for `Status: 200` and `qwen3:1.7b`. This asks for the models already installed. If you see a connection error, check the Ollama process and its port. If you see no models, finish the model download.

## 4. Ask a question

```text
python3 ask.py
```

Type `Which port should the next test use?` and press Enter. The expected answer is 8080. Open the note to verify the answer. Then edit the new port in the note to 5050, save, and ask again. The script sends the whole sample text for each request. Keep notes short and always verify the answer against the file.

To select an alternate local port on macOS or Linux, prefix the command with `OLLAMA_URL=http://127.0.0.1:11435`. In PowerShell, set `$env:OLLAMA_URL = "http://127.0.0.1:11435"` before running the script. Only use an endpoint you control.

## 5. Optional client on a second device

Use your own host and client on a trusted LAN. Keep the Ollama HTTP service listening on the host’s loopback interface. Prepare OpenSSH on the host, create an account for the client and confirm that you can sign in. Consult your OS instructions for [macOS Remote Login](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac), [Windows OpenSSH](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse), or your Linux distribution. Verify the host’s key fingerprint using a trusted source, such as the host’s own console, when you first connect.

Run this in a terminal on the client. Replace `your-user` and `host-on-your-lan` with the actual account and host.

```text
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:11434:127.0.0.1:11434 your-user@host-on-your-lan
```

If the client already runs Ollama locally, use 11435 for the **client** port (the first port in the SSH line) and set `OLLAMA_URL` on the client accordingly. Leave the host port at the port its server actually uses. Leave that terminal open and run the Python scripts in a second terminal. The client’s loopback port reaches the server’s loopback through the authenticated tunnel. Keep the SSH and Ollama ports off the public internet.

To test offline use after setup, disconnect your router’s internet uplink while keeping the local network and the tunnel active. Only do this on a network you manage, and when interrupting internet access is acceptable. The video demonstrates the idea in an isolated lab. Change the sample note, submit a fresh question, and verify the new answer.
