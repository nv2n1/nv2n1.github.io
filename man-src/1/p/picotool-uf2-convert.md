---
title: "picotool-uf2-convert(1)"
name: "picotool-uf2-convert"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-uf2-convert/"
description: "picotool-uf2-convert – Convert ELF/BIN to UF2."
---

<p>picotool-uf2-convert – Convert ELF/BIN to UF2.</p> <h2>SYNOPSIS</h2>
<pre><code>picotool uf2 convert [--quiet] [--verbose] &lt;infile&gt; [-t &lt;type&gt;] &lt;outfile&gt; [-t &lt;type&gt;] [-o &lt;offset&gt;] [--family &lt;family_id&gt;] [--platform &lt;platform&gt;] [[--abs-block] [&lt;abs_block_loc&gt;]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Don’t print any output</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print verbose output</dd>
</dl>
<p>File to load from</p>
<dl> 
<dt>&lt;<i>infile</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
</dl>
<p>File to save UF2 to</p>
<dl> 
<dt>&lt;<i>outfile</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2) explicitly, ignoring file extension</dd>
</dl>
<p>Packaging Options</p>
<dl> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>Specify the load address</dd> 
<dt>&lt;<i>offset</i>&gt;</dt> 
<dd>Load offset (memory address; default 0x10000000 for BIN file)</dd>
</dl>
<p>UF2 Family options</p>
<dl> 
<dt>&lt;<i>family_id</i>&gt;</dt> 
<dd>family ID for UF2</dd>
</dl>
<p>Platform options</p>
<dl> 
<dt>&lt;<i>platform</i>&gt;</dt> 
<dd>optional platform for memory verification (eg rp2040, rp2350)</dd>
</dl>
<p>Errata RP2350-E10 Fix</p>
<dl> 
<dt><b>--abs-block</b></dt> 
<dd>Add an absolute block</dd> 
<dt>&lt;<i>abs_block_loc</i>&gt;</dt> 
<dd>absolute block location (default to 0x10ffff00)</dd>
</dl>
