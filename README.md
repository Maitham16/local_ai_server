# Build a Private AI Server with Python and Ollama

Run a small AI model on a desktop and ask it questions from a laptop. You can build and test both Python scripts on one computer first.

1. **[Download the Starter ZIP](https://github.com/Maitham16/local_ai_server/releases/download/v1.0.1/Local-AI-Server-Starter.zip)** to type along from two empty Python files.
2. **[Download the Complete ZIP](https://github.com/Maitham16/local_ai_server/releases/download/v1.0.1/Local-AI-Server-Complete.zip)** to run the finished example or compare your code.

Both downloads include the same fictional project note. Python sends the question and a copy of the full note to the Ollama server you choose. Use a server you control.

## 1. Set up Ollama and Python

Install [Python 3](https://www.python.org/downloads/), [VS Code](https://code.visualstudio.com/Download) and [Ollama](https://ollama.com/download) on the computer that will run the model. Start Ollama and open a fresh terminal. On Windows, replace `python3` with `py` throughout.

```text
python3 --version
ollama --version
ollama pull qwen3:1.7b
ollama list
```

Look for `qwen3:1.7b` in the list. The first download needs internet access and takes about 1.4 GB of disk space. Working memory and response speed depend on your computer. The scripts use only Python’s standard library. The tutorial uses Python 3.13 and Ollama 0.40.13.

Use the downloaded model. See [Ollama’s local-only settings](https://docs.ollama.com/faq#how-do-i-disable-ollama-cloud-features) to disable cloud features. Restart Ollama after changing its configuration.

## 2. Open the downloads

Double-click the starter ZIP on macOS, or right-click it and choose **Extract All** on Windows. In VS Code, choose **File → Open Folder**. Open `Local-AI-Server-Starter` and check for `ask.py`, `check_server.py` and `project-note.md`. The two Python files start empty. Type and save each script as you follow the lesson.

To run the finished scripts immediately, extract the complete ZIP separately and open `Local-AI-Server-Complete` instead. Use **Terminal → New Terminal** in the project folder you chose.

## 3. Run the connection check

With Ollama running, enter these commands in the project folder. Use `curl.exe` in Windows PowerShell.

```text
curl http://127.0.0.1:11434
python3 check_server.py
```

The first command should print `Ollama is running`. The script lists installed models. Look for `Status: 200` and `qwen3:1.7b`. If you see a connection error, check that Ollama is running. If the model is missing, repeat the download in step 1.

The lesson teaches `OLLAMA_URL` when you write the first connection script. Both Python scripts read this optional setting and default to `http://127.0.0.1:11434`. The demonstration uses **11434 on both computers**. Leave the setting unset for the usual setup.

## 4. Ask a question

```text
python3 ask.py
```

At the question prompt, type `Which port should the next test use?` and press Enter. Wait for the reply. Open `project-note.md` and check the sentence that says the service moved from port 8000 to 8080. The expected answer is **8080**.

The numbers in the note describe a fictional service. They are separate from Ollama’s connection port. Keep the note unchanged until the final test.

If you’re using one computer, skip to step 6.

## 5. Optional client on a second device

Use two computers you control on a trusted local network. The **server** runs Ollama. The **client** needs Python, an SSH client and a copy of the finished project folder. Keep Ollama listening on the server’s loopback address, `127.0.0.1`. Keep both services off the public internet.

### Identify the server

On the server, enable SSH for the account you intend to use. Follow [macOS Remote Login](https://support.apple.com/guide/mac-help/allow-a-remote-computer-to-access-your-mac-mchlp1066/mac), [Windows OpenSSH](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh_install_firstuse) or your Linux distribution’s OpenSSH instructions.

In a terminal **on the server**, run these two commands as that account.

```text
whoami
hostname
```

The lab returns `viewer` and `server`. In every client command below, replace `viewer@server` with your own SSH login name and the server’s host name. If the name does not resolve, use the local IP address shown in the server’s network settings. The lab already has a sign-in key and its SSH port configured.

### Verify the server and test the login

On the server itself, display the fingerprint of its public host key. For an ED25519 key on Linux or macOS, use this command.

```sh
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub
```

For the [default Windows OpenSSH host key](https://learn.microsoft.com/en-us/windows-server/administration/openssh/openssh-server-configuration), use PowerShell on the server.

```powershell
ssh-keygen -lf "$env:ProgramData\ssh\ssh_host_ed25519_key.pub"
```

On the **client**, test the login with this command using your own account and host.

```text
ssh viewer@server hostname
```

On a first connection, compare the key type and the entire `SHA256` fingerprint in the prompt with the one displayed on the server. Accept only if they match. If they differ, stop and check the host, key type and address. Sign in when prompted. The command should return the server’s name and give you the client prompt back.

The recording lab had one previously verified host key. The command `ssh-keygen -lf ~/.ssh/known_hosts` shows that saved fingerprint in the lab. For a new connection, use the prompt and the server’s own fingerprint as described in [OpenSSH host verification](https://man.openbsd.org/ssh.1#VERIFYING_HOST_KEYS).

### Terminal 1 on the client — keep the tunnel open

Choose **one** of the following commands. The first address and port belong to the client. The second pair belong to the server.

**Usual setup** — forward client port 11434 to the server’s port 11434.

```text
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:11434:127.0.0.1:11434 viewer@server
```

**If client port 11434 is busy** — for example, if the laptop also runs Ollama, use 11435 on the client. Keep 11434 on the server.

```text
ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:11435:127.0.0.1:11434 viewer@server
```

After successful sign-in the terminal can stay quiet with no new prompt. Leave it open. If you see an error, resolve it before testing the tunnel.

### Terminal 2 on the client — check the port you chose

Open a second, fresh terminal in the client’s project folder. Run only the block that matches your client port and operating system. The Python scripts use `OLLAMA_URL`. The `curl` command uses the address you type.

**Client port 11434, macOS or Linux**

```sh
curl http://127.0.0.1:11434
python3 check_server.py
python3 ask.py
```

**Client port 11434, Windows PowerShell**

```powershell
curl.exe http://127.0.0.1:11434
py check_server.py
py ask.py
```

**Client port 11435, macOS or Linux**

```sh
export OLLAMA_URL=http://127.0.0.1:11435
curl http://127.0.0.1:11435
python3 check_server.py
python3 ask.py
```

**Client port 11435, Windows PowerShell**

```powershell
$env:OLLAMA_URL = "http://127.0.0.1:11435"
curl.exe http://127.0.0.1:11435
py check_server.py
py ask.py
```

Look for the same checks as in step 3. At the question prompt, repeat the question from step 4 and compare the answer with the client’s copy of the note. Keep this terminal open for the final test.

## 6. Change the note and verify the answer

If you’re using two computers, leave the tunnel open throughout these tests. Work on the client in Terminal 2. On one computer, keep using your original project folder.

1. In `project-note.md`, replace **8080** with **5050**. Leave **8000** alone and save.
2. Run `python3 ask.py` again, or `py ask.py` on Windows. Ask `Which port should the next test use?` Each new run rereads the file.
3. Check the reply against the note. In the tutorial the model gave **8000**, the old port. The sentence says the service moved **to 5050**.
4. Run the script again and ask `Which port did the test service move to? Reply with only the new port number.` The model returned **5050** in the demo. Your results may vary.
5. For one last test, remove the sentence with the port numbers, save and repeat the question in a fresh run. Does the model tell you the answer is missing? Restore the original sentence when you finish.

The video uses two isolated Linux network environments on one Mac. The tools and model were downloaded first. The client and server could reach each other without access to the public internet.

After the final test, return to **Terminal 1** and press **Ctrl+C** to close the tunnel. Ollama continues running on the server. Close Terminal 2 to discard any temporary port setting.
