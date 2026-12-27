---
title: "trustmuxd(1)"
name: "trustmuxd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trustmuxd/"
description: "trustmuxd – Trustmux daemon (mobile companion for tmux/Byobu sessions)"
---

<p>trustmuxd – Trustmux daemon (mobile companion for tmux/Byobu sessions)</p> <h2>SYNOPSIS</h2>
<pre><code>trustmuxd [--host ADDR] [--port PORT] [--name NAME] [--https] [--self-signed] [--advertise SOURCE] [--no-advertise] [--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>trustmuxd</b> is a lightweight daemon that serves a mobile-optimised web interface for monitoring and interacting with tmux and Byobu sessions over your Tailscale private network.</p>
<p>The daemon serves a Progressive Web App (PWA) over HTTPS. In the default mode it binds to the Tailscale interface and relies on <b>tailscale serve</b> for TLS termination. In direct mode (<b>--self-signed</b>) it generates a self-signed ECDSA certificate and binds directly on the network interface.</p>
<p>Authentication uses 6-digit one-time pairing codes (generated with <b>trustmux-pair</b>(1)) and permanent per-device session tokens stored per instance (see <b>FILES</b>).</p>
<p>In normal use, the daemon is managed via <b>trustmux</b>(1) rather than being invoked directly.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--host</b><i> ADDR</i></dt> 
<dd>Bind address (default: Tailscale IP, or 127.0.0.1 with <b>--https</b>).</dd> 
<dt><b>--port</b><i> PORT</i></dt> 
<dd>TCP port to listen on (default: 7432).</dd> 
<dt><b>--https</b></dt> 
<dd>HTTPS mode: trust proxy headers and set Secure cookie flag. Use with <b>tailscale serve</b>.</dd> 
<dt><b>--self-signed</b></dt> 
<dd>Generate a self-signed ECDSA P-256 TLS certificate for direct HTTPS access without Tailscale.</dd> 
<dt><b>--name</b><i> NAME</i></dt> 
<dd>Which instance's state and runtime files to use (default: <b>default</b>). Each instance has its own tokens, TLS keypair, log, admin socket and pid file, so several daemons can run side by side. <b>trustmux (1)</b> passes this through when it starts a daemon.</dd> 
<dt><b>--advertise</b><i> SOURCE</i></dt> 
<dd>Address to publish and to name in the TLS certificate, for when it is not the one this host can see. Repeatable. <i>SOURCE</i> is a literal <i>HOST</i>, <i>HOST:PORT</i>, a full URL, or <b>cmd:</b><i>PROGRAM</i> to run <i>PROGRAM</i> and read one address per line of its standard output.</dd>
<dd>Sources are resolved once, at startup, before the certificate is generated and before the admin socket is bound. Any failure to resolve one — a non-zero exit, no output, a blank line, a value that is not an address, or more than 5 seconds across all sources — stops the daemon, in the same way an unavailable TLS implementation does: an unreachable URL, or a certificate for the wrong host, is not something a warning would fix.</dd> 
 
<dd>The resolved addresses are reported over the admin socket, which is how <b>trustmux pair</b> and <b>trustmux status</b> come to print exactly what the certificate attests.</dd> 
 
<dd>When no <b>--advertise</b> or <b>--no-advertise</b> is given, the daemon reads <b>TRUSTMUX_ADVERTISE</b> and then the instance's configuration file itself. <b>trustmux (1)</b> always passes one or the other, so a daemon it starts uses only the sources <i>it</i> resolved. See <b>trustmux</b>(1) for the source syntax in full.</dd></dl>
<dl> 
<dt><b>--no-advertise</b></dt> 
<dd>Advertise nothing, ignoring <b>TRUSTMUX_ADVERTISE</b> and the instance's configuration file.</dd> 
<dt><b>--version</b></dt> 
<dd>Print version and exit.</dd>
</dl> <h2>FILES</h2>
<p>Paths follow the XDG base directories, one subdirectory per instance; <i>INSTANCE</i> below is the <b>--name</b> name. <b>trustmux (1)</b> documents the full layout, the fallbacks and the <b>TRUSTMUX_*_DIR</b> overrides.</p>
<dl> 
<dt><i>$XDG_CONFIG_HOME/trustmux/instances/INSTANCE.json</i></dt> 
<dd>Optional, hand-written: advertise sources for this instance, read when neither <b>--advertise</b> nor <b>--no-advertise</b> was given. Refused if writable by group or other, since a source can name a program to run.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/tokens.json</i></dt> 
<dd>Persistent session tokens (mode 0600).</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/cert.pem</i></dt> 
<dd>Self-signed TLS certificate (mode 0644), created on first <b>--self-signed</b> start.</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/key.pem</i></dt> 
<dd>TLS private key (mode 0600).</dd> 
<dt><i>$XDG_STATE_HOME/trustmux/instances/INSTANCE/trustmux.sock</i></dt> 
<dd>Admin Unix socket (mode 0600) used by <b>trustmux-pair</b>(1) and <b>trustmux-unpair</b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>trustmux</b>(1), <b>trustmux-pair</b>(1), <b>trustmux-unpair</b>(1), <b>trustmux-enable</b>(1), <b>trustmux-disable</b>(1), <b><a href="/docs/linux/man/1-byobu/">byobu</a></b>(1), <b><a href="/docs/linux/man/1-tmux/">tmux</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Dustin Kirkland &lt;kirkland@ubuntu.com&gt;</p>
