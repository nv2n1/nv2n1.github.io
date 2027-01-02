---
title: "picotool-link(1)"
name: "picotool-link"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-link/"
description: "picotool-link – Link multiple binaries into one block loop."
---

<p>picotool-link – Link multiple binaries into one block loop.</p> <h2>SYNOPSIS</h2>
<pre><code>picotool link [--quiet] [--verbose] &lt;outfile&gt; [-t &lt;type&gt;] &lt;infile1&gt; [-t &lt;type&gt;] &lt;infile2&gt; [-t &lt;type&gt;] [&lt;infile3&gt;] [-t &lt;type&gt;] [-p &lt;pad&gt;]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Don’t print any output</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print verbose output</dd> 
<dt><b>-p</b> &lt;<i>pad</i>&gt;</dt> 
<dd>Specify alignment to pad to, defaults to 0x1000</dd>
</dl>
<p>File to write to</p>
<dl> 
<dt>&lt;<i>outfile</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | bin) explicitly, ignoring file extension</dd>
</dl>
<p>Files to link</p>
<dl> 
<dt>&lt;<i>infile1</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd> 
<dt>&lt;<i>infile2</i>&gt;</dt> 
<dd>The file name</dd> 
<dt>&lt;<i>infile3</i>&gt;</dt> 
<dd>The file name</dd>
</dl>
