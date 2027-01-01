---
title: "scan-view(1)"
name: "scan-view"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan-view/"
description: "scan-view – manual page for scan-view 22"
---

<p>scan-view – manual page for scan-view 22</p> <h2>DESCRIPTION</h2>
<p>usage: scan-view [-h] [--host HOST] [--port PORT] [--debug] [--auto-reload]</p>
<dl> 
 
<dd>[--no-browser] [--allow-all-hosts] &lt;results directory&gt;</dd>
</dl>
<p>The clang static analyzer results viewer.</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>&lt;results directory&gt;</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--host</b> HOST</dt> 
<dd>Host interface to listen on. (default=127.0.0.1)</dd> 
<dt><b>--port</b> PORT</dt> 
<dd>Port to listen on. (default=8181)</dd> 
<dt><b>--debug</b></dt> 
<dd>Print additional debugging information.</dd> 
<dt><b>--auto-reload</b></dt> 
<dd>Automatically update module for each request.</dd> 
<dt><b>--no-browser</b></dt> 
<dd>Don't open a webbrowser on startup.</dd> 
<dt><b>--allow-all-hosts</b></dt> 
<dd>Allow connections from any host (access restricted to &quot;127.0.0.1&quot; by default)</dd>
</dl>
