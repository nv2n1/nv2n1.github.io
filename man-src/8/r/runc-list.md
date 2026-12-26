---
title: "runc-list(8)"
name: "runc-list"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-list/"
description: "runc-list – lists containers"
---

<p><b>runc-list</b> - lists containers</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc list [option ...]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>list</b> commands lists containers. Note that a global <b>--root</b> option can be specified to change the default root. For the description of <b>--root</b>, see <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>--format</b>|<b>-f</b> <b>table</b>|<b>json</b></dt> 
<dd>Specify the format. Default is <b>table</b>. The <b>json</b> format provides more details.  </dd> 
<dt><b>--quiet</b>|<b>-q</b></dt> 
<dd>Only display container IDs.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>To list containers created with the default root:</p>

<pre># runc list
</pre>

<p>To list containers in a human-readable JSON (with the help of <b><a href="/docs/linux/man/1-jq/">jq</a></b>(1) utility):</p>

<pre># runc list -f json | jq
</pre>

<p>To list containers created with the root of <b>/tmp/myroot</b>:</p>

<pre># runc --root /tmp/myroot
</pre>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
