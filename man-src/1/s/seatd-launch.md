---
title: "seatd-launch(1)"
name: "seatd-launch"
section: "1"
letter: "s"
url: "/docs/linux/man/1-seatd-launch/"
description: "seatd-launch – Start a process with its own seatd instance"
---

<p>seatd-launch – Start a process with its own seatd instance</p> <h2>SYNOPSIS</h2>
<pre><code>seatd-launch [options] [--] command</code></pre><h2>OPTIONS</h2>
<p><b>-l &lt;loglevel&gt;</b></p>
<p>Log-level to pass to seatd. See <b>seatd</b>(1) for information about available log-levels.</p>
<p><b>-h</b></p>
<p>Show help message and quit.</p>
<p><b>-v</b></p>
<p>Show the version number and quit.</p> <h2>DESCRIPTION</h2>
<p>seatd-launch starts a seatd instance with a dedicated socket path, waits for it to be ready, and starts the specified command with SEATD_SOCK set appropriately. Once the specified command terminates, the seatd instance is also terminated.</p>
<p>seatd requires root privileges to perform its tasks. This can be achieved through SUID of seatd-launch or by running seatd-launch as root. seatd-launch will drop privileges from the effective user to the real user before running the specified command. If the real user is root, this is simply a noop. You should only run seatd-launch as root if you intend for the specified command to run as root as well.</p>
<p>seatd-launch serves a similar purpose to the libseat &quot;builtin&quot; backend, but is superior to it for two reasons:</p>
<dl> 
<dt>1.</dt> 
<dd>The specified command never runs as root</dd> 
<dt>2.</dt> 
<dd>The standard seatd executable and libseat backend is used</dd>
</dl> <h2>EXIT STATUS</h2>
<p>seatd-launch exits with the status of its child. When the child terminates on a signal <i>N</i>, seatd-launch exits with the status 128 + <i>N</i>.</p>
<p>If seatd-launch fails because of another error, it exits with a non-zero status.</p> <h2>SEE ALSO</h2>
<p>The libseat library, <b>&lt;libseat.h&gt;</b>, <b>seatd</b>(8)</p> <h2>AUTHORS</h2>
<p>Maintained by Kenny Levinsen &lt;contact@kl.wtf&gt;, who is assisted by other open-source contributors. For more information about seatd development, see https://sr.ht/~kennylevinsen/seatd.</p>
