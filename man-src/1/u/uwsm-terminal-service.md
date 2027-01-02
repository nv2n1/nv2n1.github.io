---
title: "uwsm-terminal-service(1)"
name: "uwsm-terminal-service"
section: "1"
letter: "u"
url: "/docs/linux/man/1-uwsm-terminal-service/"
description: "uwsm-terminal, uwsm-terminal-service, uwsm-terminal-scope – wrapper entrypoints for uwsm-app using terminal/unit options"
---

<p>uwsm-terminal, uwsm-terminal-service, uwsm-terminal-scope – wrapper entrypoints for uwsm-app using terminal/unit options</p> <h2>SYNOPSIS</h2>
<pre><code>uwsm-terminal [app options...]
uwsm-terminal-service [app options...]
uwsm-terminal-scope [app options...]</code></pre><h2>DESCRIPTION</h2>
<p>These commands are all symbolic links to <b>uwsm-app</b>(1), which interacts with the UWSM app daemon to launch applications under systemd user units.</p>
<p>Each variant sets specific default options:</p>

<dl> 
<dt><b>uwsm-terminal</b></dt> 
<dd>Preconfigures <b>-T --</b>, to request launching the application in a terminal.  </dd> 
<dt><b>uwsm-terminal-service</b></dt> 
<dd>Same as above, and also adds <b>-t service</b>, to request running the application as a systemd user service.  </dd> 
<dt><b>uwsm-terminal-scope</b></dt> 
<dd>Same as above, but uses <b>-t scope</b>, to run the application in a transient user scope instead of a persistent service.  </dd>
</dl> <h2>USAGE</h2>
<p>These entrypoints allow launching applications (e.g., GUI or TUI apps) in a structured way with systemd unit isolation and terminal control.</p>
 <h2>SEE ALSO</h2>
<p><b>uwsm-app</b>(1), <b>uwsm</b>(1), <b><a href="/docs/linux/man/1-systemd-run/">systemd-run</a></b>(1)</p>
