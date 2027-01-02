---
title: "f3brew(1)"
name: "f3brew"
section: "1"
letter: "f"
url: "/docs/linux/man/1-f3brew/"
description: "f3brew – help developers to infer how fake drives work"
---

<p><b>f3brew </b>- help developers to infer how fake drives work</p> <h2>SYNOPSIS</h2>
<pre><code> f3brew [OPTION] &lt;DISK_DEV&gt;</code></pre><h2>DESCRIPTION</h2>
<p>F3 stands for Fight Flash Fraud, or Fight Fake Flash.</p>
<p><b>f3brew</b> is useful to help developers to infer how fake drives work.</p>
<p>Warning: THIS COMMAND IS EXPERIMENTAL.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-e</b>, <b>--end-at</b>=BLOCK</b></dt> 
<dd>Where test ends. The default is the very last block.</dd> 
<dt><b><b>-h</b>, <b>--start-at</b>=BLOCK</b></dt> 
<dd>Where test begins. The default is block zero.</dd> 
<dt><b><b>-R</b>, <b>--do-not-read</b></b></dt> 
<dd>Do not read blocks.</dd> 
<dt><b><b>-s</b>, <b>--reset-type</b>=TYPE</b></dt> 
<dd>Reset method to use during the probe.</dd> 
<dt><b><b>-W</b>, <b>--do-not-write</b></b></dt> 
<dd>Do not write blocks.</dd> 
<dt><b>-?, <b>--help</b></b></dt> 
<dd>Give this help list.</dd> 
<dt><b><b>--usage</b></b></dt> 
<dd>Give a short usage message.</dd> 
<dt><b><b>-V</b>, <b>--version</b></b></dt> 
<dd>Print program version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>f3fix</b>(1), <b>f3probe</b>(1), <b>f3read</b>(1), <b>f3write</b>(1)</p> <h2>AUTHOR</h2>
<p>The F3 was written by Michel Machado &lt;michel@digirati.com.br&gt;.</p>
<p>This manual page was written by Joao Eriberto Mota Filho &lt;eriberto@debian.org&gt; for the Debian project (but may be used by others).</p>
