---
title: "scriptisto-cache(1)"
name: "scriptisto-cache"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scriptisto-cache/"
description: "scriptisto-cache – Build cache operations"
---

<p>scriptisto-cache – Build cache operations</p> <h2>SYNOPSIS</h2>
<pre><code>scriptisto cache [-h|--help] &lt;subcommands&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Build cache operations</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print help information</dd>
</dl> <h2>SUBCOMMANDS</h2>
<dl> 
<dt>scriptisto-cache-info(1)</dt> 
<dd>Shows information about the cache directory for the script</dd> 
<dt>scriptisto-cache-clean(1)</dt> 
<dd>Clean the cache for a particular script. Removes the cache directory. Removes the Docker image/volume if they exist, but does not prune</dd> 
<dt>scriptisto-cache-get(1)</dt> 
<dd>Shows a particular item from &quot;info&quot; by name</dd> 
<dt>scriptisto-cache-help(1)</dt> 
<dd>Print this message or the help of the given subcommand(s)</dd>
</dl>
