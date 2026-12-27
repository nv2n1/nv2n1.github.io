---
title: "trustmux(1)"
name: "trustmux"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trustmux/"
description: "trustmux – manage the Trustmux daemon"
---

<p>trustmux – manage the Trustmux daemon</p> <h2>SYNOPSIS</h2>
<pre><code>trustmux COMMAND [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>trustmux</b> is the single command-line interface for the Trustmux daemon — a lightweight server that lets you monitor and interact with your tmux/Byobu sessions from a phone browser over your Tailscale network.</p>
<p>All operations are subcommands of <b>trustmux</b>: initial setup, starting and stopping the daemon, login-hook management, and device pairing.</p> <h2>COMMANDS</h2> <h3>Daemon lifecycle</h3>
<dl> 
<dt><b>setup</b></dt> 
<dd>One-time setup: verify Tailscale is installed and connected, then configure <b>tailscale serve</b> for HTTPS on the daemon port (7432 by default; see <b>--port</b>).</dd> 
<dt><b>start</b></dt> 
<dd>Start the daemon in HTTPS mode via <b>tailscale serve</b> (default, recommended).</dd> 
<dt><b>start-local</b></dt> 
<dd>Start the daemon bound to 127.0.0.1 only, for access via an SSH port-forward. No TLS certificate is generated; the tunnel provides encryption.</dd> 
<dt><b>start-direct</b></dt> 
<dd>Start the daemon with a self-signed TLS certificate, binding on all interfaces for LAN/direct access without Tailscale.</dd> 
<dt><b>stop</b></dt> 
<dd>Send SIGTERM to the running daemon. Tailscale serve configuration is left in place.</dd> 
<dt><b>restart</b></dt> 
<dd>Stop then start the daemon in HTTPS mode.</dd> 
<dt><b>status</b></dt> 
<dd>Show whether the daemon is running and the URL to connect to.</dd> 
<dt><b>log</b></dt> 
<dd>Tail this instance's daemon log (see <b>FILES</b>).</dd> 
<dt><b>list</b></dt> 
<dd>List every instance that has a state directory, with the port, scheme and pid of any that are running. Instances whose daemon is stopped are shown with dashes.</dd> 
<dt><b>rm</b></dt> 
<dd>Delete this instance's state directory — session tokens, TLS keypair, log, socket and pid file — and remove its login hook so it does not start again at the next login.</dd>
<dd>An instance is created by its first <b>start</b> and persists until removed, so this is the only way to retire one. Refused while the instance's daemon is running, and refused for the <b>default</b> instance; <b>--force</b> overrides both, stopping a running daemon first.</dd></dl> <h3>Login hook</h3>
<dl> 
<dt><b>enable</b></dt> 
<dd>Run first-time setup if needed, start the daemon, and install a hook in the user's shell login file (<i>~/.profile</i>, <i>~/.bash_profile</i>, or <i>~/.zprofile</i>) so the daemon starts automatically on each login. Only available for the <b>default</b> instance, since it starts the daemon in <b>tailscale serve</b> mode; see <b>--name</b>.</dd> 
<dt><b>disable</b></dt> 
<dd>Stop the running daemon and remove the login hook so the daemon no longer starts automatically. Only this instance's hook is removed, so disabling one leaves any others in place. Paired device tokens are preserved.</dd>
</dl> <h3>Device pairing</h3>
<dl> 
<dt><b>pair</b></dt> 
<dd>Ask the running daemon to generate a one-time 6-digit pairing code (valid for 60 seconds) and display it along with the URL your phone should open. If <b><a href="/docs/linux/man/1-qrencode/">qrencode</a></b>(1) is installed, a QR code is printed for one-scan pairing. The command then waits for the code to be used and returns as soon as a device pairs, or when the code expires, whichever comes first. It clears the screen and prints either <b>pair accepted from <i>IP</i></b> (exit status 0) or <b>no client paired</b> (exit status 1).</dd> 
<dt><b>unpair</b></dt> 
<dd>List all currently paired devices (IP address, browser label, and pairing time) and offer an interactive menu to remove one or all of them.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>setup --quiet</b></dt> 
<dd>Suppress the &quot;Next steps&quot; output after a successful setup.</dd> 
<dt><b>--port</b><i> PORT</i></dt> 
<dd>TCP port the daemon listens on (default: 7432). Accepted by <b>setup</b>, <b>start</b>, <b>start-local</b>, <b>start-direct</b>, <b>stop</b>, <b>restart</b>, <b>status</b> and <b>enable</b>.</dd>
<dd>Only the port changes; each mode binds the same address it always has. <b>stop</b> and <b>status</b> do not normally need the flag: they ask the running daemon over the admin socket which port it is on, so a daemon started on a non-default port is still found without repeating <b>--port</b>. The same answer gives <b>pair</b> the correct URL and QR code.</dd> 
 
<dd><b>enable</b> records the port in the login hook it writes, so a non-default port survives logout; re-running <b>enable --port</b> rewrites an existing hook rather than leaving the old port in place.</dd></dl>
<dl> 
<dt><b>--advertise</b><i> SOURCE</i></dt> 
<dd>Address a phone should use, for when it is not the one this host can see. Accepted by <b>start</b>, <b>start-local</b>, <b>start-direct</b>, <b>restart</b> and <b>enable</b>. Repeatable.</dd>
<dd>Behind NAT — a cloud instance, most often — the daemon only ever sees an internal address, so both the URL <b>pair</b> prints and the names in the certificate <b>start-direct</b> generates describe a host nothing outside can route to. <i>SOURCE</i> overrides that. It does <i>not</i> change what the daemon binds; combine it with a firewall rule that admits the port.</dd> 
 
<dd><i>SOURCE</i> is one of:</dd></dl> <dl> 
<dt><i>HOST</i></dt> 
<dd>or <i>HOST:PORT</i> A literal address or name. The daemon's own scheme and port fill in what is omitted, so <b>--advertise 203.0.113.45</b> on a daemon serving HTTPS on 7432 advertises <i>https://203.0.113.45:7432/</i>.</dd> 
<dt><i>URL</i></dt> 
<dd>A full <i>http://</i> or <i>https://</i> URL, which overrides both scheme and port — for a reverse proxy terminating TLS on 443 in front of the daemon. A path, query or fragment is rejected: trustmux serves from the root, and the pairing code is carried in the fragment.</dd> 
<dt><b>cmd:</b><i>PROGRAM</i></dt> 
<dd>Run <i>PROGRAM</i> and take one address per line of its standard output.</dd>
<dd><b>cmd:</b> is how an address that changes stays correct. A cloud instance with an ephemeral public address gets a different one across a stop/start cycle, so a literal written down once would quietly go stale, while <b>cmd:</b> is re-run on every daemon start.</dd> 
 
<dd><i>PROGRAM</i> is split into arguments with shell-style quoting but is <i>not</i> run by a shell: no pipelines, no redirection, no <i>$(...)</i>. Those characters are rejected rather than passed through to the program, so put a pipeline in a script and name the script. An absolute path is safest, a daemon's <b>PATH</b> being whatever started it.</dd> 
 
<dd>Resolution is strict, and any failure stops the daemon rather than falling back to the address it would have guessed: a non-zero exit, no output, a blank line, a value that is not an address, or more than 5 seconds across all sources. This is deliberate. A shell wrapper whose <b>curl</b> fails typically prints an empty line and still exits 0, and treating that as &quot;nothing to advertise&quot; would hand out an unreachable URL and a certificate for the wrong host — neither of which a warning would fix.</dd> 
 
<dd>Every resolved address is added to the certificate as a subject alternative name; the first supplies the URL that <b>pair</b>, <b>status</b> and <b>start</b> print. A browser rejects a certificate that omits the name in the URL bar outright, rather than offering the click-through a self-signed certificate gets, so advertising an address without certifying it would be worse than useless.</dd></dl>
<dl> 
<dt><b>--no-advertise</b></dt> 
<dd>Advertise nothing, ignoring any source in <b>TRUSTMUX_ADVERTISE</b> or the instance's configuration file. Accepted wherever <b>--advertise</b> is.</dd> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>Act on the named instance instead of <b>default</b>. Accepted by every subcommand. Each instance keeps its own pid file, admin socket, log, session tokens and TLS certificate, so several daemons can run at once — on different ports, or on the same port at different bind addresses.</dd>
<dd><i>NAME</i> must match `<b>[A-Za-z0-9][A-Za-z0-9._-]{0,31}</b>': it becomes a directory name and is written into the login hook, so separators, leading dots and shell metacharacters are rejected rather than sanitised.</dd> 
 
<dd>Only the <b>default</b> instance can use <b>tailscale serve</b> mode. <b>serve</b> publishes on the tailnet's port 443, which just one daemon can own — a second would silently take over the mapping and leave the first running but unreachable. Named instances therefore use <b>start-direct</b> or <b>start-local</b>, and <b>setup</b>, <b>start</b>, <b>restart</b> and <b>enable</b> refuse them with a message pointing at those modes. Note that <b>--port</b> does not lift this restriction: it moves only the loopback backend that <b>tailscale serve</b> proxies to, not the tailnet-facing port.</dd></dl>
<dl> 
<dt><b>--force</b></dt> 
<dd>Accepted by <b>rm</b>. Remove the instance even though its daemon is running (it is stopped first), or even though it is the <b>default</b> instance.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>TRUSTMUX_PORT</b></dt> 
<dd>Default port when <b>--port</b> is not given, for users who always want a different port. An out-of-range or non-numeric value is an error, not a silent fallback.</dd> 
<dt><b>TRUSTMUX_INSTANCE</b></dt> 
<dd>Default instance when <b>--name</b> is not given. An invalid name is an error, not a silent fallback.</dd> 
<dt><b>TRUSTMUX_ADVERTISE</b></dt> 
<dd>Default advertise source when <b>--advertise</b> is not given. Holds a single source, not a list: no separator would be safe, since `<b>:</b>' collides with both URL schemes and the <b>cmd:</b> prefix while `<b>,</b>' can appear inside a command's arguments. A <b>cmd:</b> source already yields as many addresses as it likes, so nothing is out of reach.</dd> 
<dt><b>TRUSTMUX_CONFIG_DIR</b></dt> 
 
<dt><b>TRUSTMUX_STATE_DIR</b></dt> 
<dd>Override the configuration and state base directories individually. Each takes precedence over the corresponding XDG variable. Pointing both at a scratch directory is the supported way to run a throwaway daemon — from a development tree, for instance — without touching the real one. <b>start ,</b> <b>stop ,</b> <b>status</b> and <b>list</b> act only on a daemon that this instance itself started, determined from its own admin socket and pid file rather than from who holds a port, so the isolation holds even when the scratch daemon shares a port with the real one.</dd>
</dl> <h2>FILES</h2>
<p>Files live in the XDG base directories, with one subdirectory per instance: <i>$XDG_CONFIG_HOME</i> (default <i>~/.config</i>) holds the one file the user writes by hand, and <i>$XDG_STATE_HOME</i> (default <i>~/.local/state</i>) holds everything the daemon owns.</p>
<p>Below, <i>INSTANCE</i> is the <b>--name</b> name, or <b>default</b> when unset.</p> <h3>Configuration</h3>
<dl> 
<dt><i>$XDG_CONFIG_HOME/trustmux/machines.json</i></dt> 
<dd>Optional: sibling machine list for the in-app machine selector. Shared by every instance.</dd> 
<dt><i>$XDG_CONFIG_HOME/trustmux/instances/INSTANCE.json</i></dt> 
<dd>Optional per-instance settings, hand-written. One key so far: <b>advertise</b>, a string or list of strings, each a <b>--advertise</b> source.</dd>
</dl> <pre>{&quot;advertise&quot;: [&quot;cmd:/usr/local/bin/external-ip&quot;, &quot;tmux.example.com&quot;]}</pre> <dl> 
 
<dd>This is the durable home for a source, and the only one a login hook will find: <b>--advertise</b> applies to one daemon and then is gone. Sources are re-resolved on every start, which is what makes writing one down safe even when the address behind it changes.</dd> 
 
<dd>Because a source can name a program to run, a file writable by group or other is refused rather than read; keep it mode 0600. Configuration rather than state because it records intent, not a result.</dd>
</dl> <h3>State</h3>
<dl> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/tokens.json</i></dt> 
<dd>Paired device session tokens (mode 0600).</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/cert.pem</i></dt> 
 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/key.pem</i></dt> 
<dd>Self-signed TLS keypair used by <b>start-direct</b>.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/trustmux.log</i></dt> 
<dd>Daemon log file, tailed by <b>trustmux log</b>.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/trustmux.sock</i></dt> 
<dd>Admin Unix socket (mode 0600) used by <b>pair</b>, <b>unpair</b> and by <b>stop</b> and <b>status</b> to ask the daemon which port it is on.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/http.sock</i></dt> 
<dd>HTTP listener in <b>start</b> mode (mode 0600), which <b>tailscale serve</b> proxies the tailnet name to; removed when the daemon exits.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/trustmux.pid</i></dt> 
<dd>PID file written at daemon startup, holding &quot;<i>pid</i> <i>port</i>&quot;. The port is recorded so that a daemon which has stopped replying on its admin socket can still be matched against the port <b>stop</b> was asked about.</dd>
</dl>
<p>The socket and pid file are deliberately kept here rather than under <i>$XDG_RUNTIME_DIR</i>, where the spec would put them: systemd-logind deletes <i>/run/user/$UID</i> when a user's last login session ends unless <b>loginctl enable-linger</b> is set, which would strand a still-running daemon with no socket to reach it by — and trustmux exists precisely to be started and then reached later. That directory also does not exist on macOS or in most containers. A socket or pid file left behind by a killed daemon is therefore detected rather than swept away: the socket refuses connections once its daemon is gone, and a recorded pid is only believed when it is confirmed to hold the port in question.</p> <h3>Migration</h3>
<p>Earlier versions kept everything directly in <i>~/.config/trustmux</i>. On first run, <i>tokens.json</i>, <i>cert.pem</i>, <i>key.pem</i> and <i>trustmux.log</i> are moved from there into the <b>default</b> instance's state directory, preserving their modes. Any stale <i>trustmux.pid</i> and <i>trustmux.sock</i> are deliberately left in place, since a daemon predating the upgrade may still be serving on that socket.</p> <h2>EXAMPLES</h2>
<p>Typical first-time setup:</p>
 <pre>trustmux setup
trustmux enable
trustmux pair</pre> <p>Daily use:</p>
 <pre>trustmux status
trustmux restart
trustmux log</pre> <p>Run on a different port; later commands find it without the flag:</p>
 <pre>trustmux start-direct --port 3389
trustmux status
trustmux pair
trustmux stop</pre> <p>A second daemon alongside the first, with its own tokens and log:</p>
 <pre>trustmux start-direct --name work --port 3389
trustmux pair --name work
trustmux list
trustmux stop --name work</pre> <p>A throwaway daemon that touches none of the above:</p>
 <pre>export TRUSTMUX_CONFIG_DIR=$(mktemp -d)
export TRUSTMUX_STATE_DIR=$TRUSTMUX_CONFIG_DIR/state
trustmux start-local --port 3389</pre> <p>On a cloud instance whose public address the host itself cannot see. Write a program that prints it — here a one-liner against the metadata service, which unlike a shell pipeline reports its own failure:</p>
 <pre>$ cat /usr/local/bin/external-ip
#!/bin/sh
exec curl --fail --silent -H Metadata-Flavor:Google \
  http://metadata.google.internal/computeMetadata/v1/instance/\
network-interfaces/0/access-configs/0/external-ip
$ trustmux start-direct --advertise cmd:/usr/local/bin/external-ip
$ trustmux pair</pre> <p>To keep it across reboots, put the source in the instance's configuration file (see <b>FILES</b>) rather than in the command line, and the address is looked up afresh each time:</p>
 <pre>mkdir -p ~/.config/trustmux/instances
echo '{&quot;advertise&quot;: [&quot;cmd:/usr/local/bin/external-ip&quot;]}' \
  &gt; ~/.config/trustmux/instances/default.json
chmod 600 ~/.config/trustmux/instances/default.json
trustmux start-direct</pre> <h2>SECURITY</h2> <h3>Pairing code</h3>
<p>The one-time pairing code is a 6-digit decimal value drawn from <b>secrets.randbelow</b>(1,000,000), giving 1,000,000 possible values. The code is valid for 60 seconds. After three incorrect guesses from one address, or nine in total, the code is invalidated and a new one must be generated with <b>trustmux pair</b>. Counting per address keeps one peer -- or one web page open in some browser on the tailnet -- from spending the real phone's guesses; the total still makes brute force infeasible, at under a 0.001% chance of success per pairing window, and each new window requires the machine owner to run <b>trustmux pair</b> again. An incorrect guess also incurs a 0.5-second artificial delay. The pairing endpoint refuses requests a browser labels as coming from another site, and accepts only JSON bodies, so a page on another origin cannot submit guesses through a visitor's browser.</p> <h3>Session tokens</h3>
<p>After a successful pairing the daemon issues a 256-bit URL-safe session token (<b>secrets.token_urlsafe</b>(32)) stored in this instance's <i>tokens.json</i> (mode 0600; see <b>FILES</b>) and delivered to the browser as an <b>httponly</b>, <b>SameSite=Strict</b> cookie. Tokens are validated with a constant-time comparison to prevent timing attacks. Sessions expire after 90 days of inactivity and can be revoked at any time with <b>trustmux unpair</b>.</p> <h3>Network exposure</h3>
<p>In the default <b>start</b> mode the daemon binds only to the Tailscale IP (100.x.x.x), so the pairing endpoint is unreachable from the public internet or from other local-network devices. Behind <b>tailscale serve</b>, the daemon listens on a Unix socket in its state directory (<i>http.sock</i>, mode 0600 inside a 0700 directory) and the serve mapping carries the tailnet name to it; no TCP port is bound, so there is nothing another local user could bind in its place while the daemon is down. When the installed tailscale cannot proxy to a Unix socket, the daemon falls back to plain HTTP on 127.0.0.1. On that fallback a mapping left in place while the daemon is not listening would forward the tailnet -- and the phone's session cookie -- to whichever local user binds the loopback port first, so <b>stop</b> removes the mapping it created (<b>--keep-serve</b> leaves it), and <b>status</b> warns while a mapping points at nothing. In <b>start-direct</b> mode the daemon binds on all interfaces; the pairing-code and session-token protections above remain in force, but the network attack surface is broader. <b>--advertise</b> does not itself widen this — it changes only what is published — but advertising a public address is normally paired with a firewall rule admitting the port, and that does: the daemon then faces the internet with the pairing code and session token as its only protection, rather than a local network. Prefer <b>start</b> or <b>start-local</b> where either will do. In <b>start-local</b> mode the daemon binds to 127.0.0.1 only and is accessible solely through an explicit SSH port-forward.</p> <h2>SEE ALSO</h2>
<p><b>trustmuxd</b>(1), <b>tailscale</b>(1), <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1), <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Dustin Kirkland &lt;kirkland@ubuntu.com&gt;</p>
