---
title: "picotool-partition-create(1)"
name: "picotool-partition-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-picotool-partition-create/"
description: "picotool-partition-create – Create a partition table from json"
---

<p>picotool-partition-create – Create a partition table from json</p> <h2>SYNOPSIS</h2>
<pre><code>picotool partition create [--quiet] [--verbose] &lt;infile&gt; &lt;outfile&gt; [-t &lt;type&gt;] [[-o &lt;offset&gt;] [--family &lt;family_id&gt;]] [&lt;bootloader&gt;] [-t &lt;type&gt;] [--singleton] [[--abs-block] [&lt;abs_block_loc&gt;]]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>Don’t print any output</dd> 
<dt><b>--verbose</b></dt> 
<dd>Print verbose output</dd> 
<dt>&lt;<i>infile</i>&gt;</dt> 
<dd>partition table JSON</dd> 
<dt><b>--singleton</b></dt> 
<dd>Partition Table Options</dd>
</dl>
<p>output file</p>
<dl> 
<dt>&lt;<i>outfile</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (uf2 | elf | bin) explicitly, ignoring fileextension</dd>
</dl>
<p>UF2 output options</p>
<dl> 
<dt><b>-o</b>, <b>--offset</b></dt> 
<dd>Specify the load address for UF2 file output</dd> 
<dt>&lt;<i>offset</i>&gt;</dt> 
<dd>Load offset (memory address; default 0x10000000)</dd> 
<dt><b>--family</b></dt> 
<dd>Specify the family if for UF2 file output</dd> 
<dt>&lt;<i>family_id</i>&gt;</dt> 
<dd>family ID for UF2 (default absolute)</dd>
</dl>
<p>embed partition table into bootloader ELF</p>
<dl> 
<dt>&lt;<i>bootloader</i>&gt;</dt> 
<dd>The file name</dd> 
<dt><b>-t</b> &lt;<i>type</i>&gt;</dt> 
<dd>Specify file type (elf) explicitly, ignoring file extension</dd>
</dl>
<p>Errata RP2350-E10 Fix</p>
<dl> 
<dt><b>--abs-block</b></dt> 
<dd>Enforce support for an absolute block</dd> 
<dt>&lt;<i>abs_block_loc</i>&gt;</dt> 
<dd>absolute block location (default to 0x10ffff00)</dd>
</dl>
