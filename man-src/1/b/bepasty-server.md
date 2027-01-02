---
title: "bepasty-server(1)"
name: "bepasty-server"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bepasty-server/"
description: "bepasty-server – Run a bepasty server through the builtin WSGI server"
---

<p>bepasty-server - Run a bepasty server through the builtin WSGI server</p> <h2>SYNOPSIS</h2>
<pre><code>bepasty-server [-h] [--host HOST] [--port PORT] [--debug]</code></pre><h2>DESCRIPTION</h2>
<p>bepasty-server runs bepasty through the builtin WSFI server from flask.</p>
<p>Note that this is not suitable for production, where a WSGI server such as gunicorn, apache+mod-wsgi, nginx+uwsgi, etc. is recommended.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h,<b> --help</b></b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--host</b><i> HOST</i></dt> 
<dd>Host to listen on</dd> 
<dt><b>--port</b><i> PORT</i></dt> 
<dd>Port to listen on</dd> 
<dt><b>--debug</b></dt> 
<dd>Activate debug mode</dd>
</dl><h2>ENVIRONMENT</h2> <dl> 
<dt><b>BEPASTY_CONFIG</b></dt> 
<dd>Absolute path to a bepasty configuration file</dd>
</dl><h2>SEE ALSO</h2> <dl> 
<dt>•</dt> 
<dd>Bepasty documentation &lt;https://bepasty-server.readthedocs.io/en/latest/&gt;</dd>
</dl>
