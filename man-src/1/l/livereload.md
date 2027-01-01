---
title: "livereload(1)"
name: "livereload"
section: "1"
letter: "l"
url: "/docs/linux/man/1-livereload/"
description: "livereload – Automatic browser refresher"
---

<p>livereload – Automatic browser refresher</p> <h2>DESCRIPTION</h2>
<p>usage: livereload [-h] [--host HOST] [-p PORT] [-t TARGET] [-w WAIT]</p>
<dl> 
 
<dd>[-o OPEN_URL_DELAY] [-d] [directory]</dd>
</dl>
<p>Start a `livereload` server</p> <h3>positional arguments:</h3>
<dl> 
<dt>directory</dt> 
<dd>Directory to serve files from</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--host</b> HOST</dt> 
<dd>Hostname to run `livereload` server on</dd> 
<dt><b>-p</b>, <b>--port</b> PORT</dt> 
<dd>Port to run `livereload` server on</dd> 
<dt><b>-t</b>, <b>--target</b> TARGET</dt> 
<dd>File or directory to watch for changes</dd> 
<dt><b>-w</b>, <b>--wait</b> WAIT</dt> 
<dd>Time delay in seconds before reloading</dd> 
<dt><b>-o</b>, <b>--open-url-delay</b> OPEN_URL_DELAY</dt> 
<dd>If set, triggers browser opening &lt;D&gt; seconds after starting</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Enable Tornado pretty logging</dd>
</dl>
