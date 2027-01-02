---
title: "r2agent(1)"
name: "r2agent"
section: "1"
letter: "r"
url: "/docs/linux/man/1-r2agent/"
description: "r2agent – Radare2 Agent HTTP Server"
---

<p><code>r2agent</code> – Radare2 Agent HTTP Server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>r2agent</code></td> <td>[<code>-adhsuLjv</code>] [<code>-p</code> <var>port</var>] [<code>-t</code> <var>file</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>An HTTP server providing remote access to Radare2 instances via a RESTful API. It enables remote debugging and analysis of binaries using Radare2.</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Listen for everyone (localhost by default)</dd> 
<dt><code>-d</code></dt> 
<dd>Run in daemon mode (background)</dd> 
<dt><code>-h</code></dt> 
<dd>Show help message</dd> 
<dt><code>-s</code></dt> 
<dd>Run in sandbox mode</dd> 
<dt><code>-u</code></dt> 
<dd>Enable HTTP authorization access</dd> 
<dt><code>-t</code> <var>file</var></dt> 
<dd>User:password authentication file</dd> 
<dt><code>-p</code> <var>port</var></dt> 
<dd>Specify listening port (defaults to 8080)</dd> 
<dt><code>-v</code></dt> 
<dd>Show r2 version information and exit</dd> 
<dt><code>-L</code></dt> 
<dd>List currently loaded r2 sessions and exit</dd> 
<dt><code>-j</code></dt> 
<dd>Output JSON when used with -v or -L (modifier; no effect alone)</dd>
</dl> <h2>ENVIRONMENT</h2>
<p>r2agent does not use any environment variables.</p> <h2>EXAMPLES</h2>
<p>Start r2agent on default port (8080):</p>
<p> <br/> $ r2agent</p>
<p>Start r2agent on port 9090:</p>
<p> <br/> $ r2agent -p 9090</p>
<p>Run r2agent in daemon mode:</p>
<p> <br/> $ r2agent -d</p>
<p>Allow connections from any IP address:</p>
<p> <br/> $ r2agent -a</p>
<p>Run with authentication enabled:</p>
<p> <br/> $ r2agent -u -t auth.txt</p>
<p>Show version (text):</p>
<p> <br/> $ r2agent -v</p>
<p>Show version (JSON):</p>
<p> <br/> $ r2agent -v -j</p>
<p>List currently loaded sessions (text):</p>
<p> <br/> $ r2agent -L</p>
<p>List currently loaded sessions (JSON):</p>
<p> <br/> $ r2agent -L -j</p> <h2>SEE ALSO</h2>
<p>radare2(1)</p> <h2>AUTHORS</h2>
<p>Written by pancake &lt;pancake@nopcode.org&gt;.</p>
