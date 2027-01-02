---
title: "tox-bootstrapd(1)"
name: "tox-bootstrapd"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tox-bootstrapd/"
description: "tox-bootstrapd – Highly configurable DHT bootstrap node daemon"
---

<p>tox-bootstrapd – Highly configurable DHT bootstrap node daemon</p>

 <h2>SYNOPSIS</h2>
<pre><code>tox-bootstrapd [OPTION]... --config=FILE_PATH</code></pre><h2>DESCRIPTION</h2>
<p><b>tox-bootstrapd</b> is a highly configurable DHT bootstrap node daemon (for systemd, SysVinit, Docker, etc).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--config=</b><i>FILE_PATH</i></dt> 
<dd>Specify path to the config file. <p>This is a required option.</p> <p>Set <i>FILE_PATH</i> to a path to an empty file in order to use default settings.</p>  </dd> 
<dt><b>--foreground</b></dt> 
<dd>Run the daemon in foreground. The daemon won't fork (detach from the terminal) and won't use the PID file.  </dd> 
<dt><b>--help</b></dt> 
<dd>Print this help message.  </dd> 
<dt><b>--log-backend=</b><i>BACKEND</i></dt> 
<dd>Specify which logging backend to use. <p>Valid <i>BACKEND</i> values (case sensetive):</p>  </dd>
</dl> <dl> 
<dt><b>syslog</b></dt> 
<dd>Writes log messages to syslog. <p>Default option when no <b>--log-backend</b> is specified.</p> </dd> 
<dt><b>stdout</b></dt> 
<dd>stdout Writes log messages to stdout/stderr.</dd>
</dl>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print version information.   </dd>
</dl> <h2>AUTHOR</h2>
<p><b>tox-bootstrapd</b> is written by <a href="https://tox.chat/">The Tox Project</a>.</p>
<p>This manual page was written by <a href="mailto:mmyangfl@gmail.com">Yangfl</a> for the Debian Project (and may be used by others).</p>
