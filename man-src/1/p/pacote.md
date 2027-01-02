---
title: "pacote(1)"
name: "pacote"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pacote/"
description: "index.js – The JavaScript Package Handler"
---

<p>index.js – The JavaScript Package Handler</p> <h2>DESCRIPTION</h2>
<p>Pacote - The JavaScript Package Handler, v21.5.0</p>
<p>Usage:</p>
<dl> 
 
<dd>pacote resolve &lt;spec&gt;</dd> 
 
<dd>Resolve a specifier and output the fully resolved target Returns integrity and from if '--long' flag is set.</dd> 
 
<dd>pacote manifest &lt;spec&gt;</dd> 
 
<dd>Fetch a manifest and print to stdout</dd> 
 
<dd>pacote packument &lt;spec&gt;</dd> 
 
<dd>Fetch a full packument and print to stdout</dd> 
 
<dd>pacote tarball &lt;spec&gt; [&lt;filename&gt;]</dd> 
 
<dd>Fetch a package tarball and save to &lt;filename&gt; If &lt;filename&gt; is missing or '-', the tarball will be streamed to stdout.</dd> 
 
<dd>pacote extract &lt;spec&gt; &lt;folder&gt;</dd> 
 
<dd>Extract a package to the destination folder.</dd>
</dl>
<p>Configuration values all match the names of configs passed to npm, or options passed to Pacote. Additional flags for this executable:</p>
<dl> 
<dt><b>--long</b></dt> 
<dd>Print an object from 'resolve', including integrity and spec.</dd> 
<dt><b>--json</b></dt> 
<dd>Print result objects as JSON rather than node's default. (This is the default if stdout is not a TTY.)</dd> 
<dt><b>--help</b> <b>-h</b></dt> 
<dd>Print this helpful text.</dd>
</dl>
<p>For example '--cache=/path/to/folder' will use that folder as the cache.</p>
