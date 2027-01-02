---
title: "hilive-build(1)"
name: "hilive-build"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hilive-build/"
description: "hilive-build – Index creation tool for HiLive - Realtime Alignment of Illumina Reads"
---

<p>hilive-build – Index creation tool for HiLive - Realtime Alignment of Illumina Reads</p> <h2>SYNOPSIS</h2>
<pre><code>hilive-build [options]</code></pre><h2>OPTIONS</h2> <h3>GENERAL OPTIONS:</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>Print this help message and exit</dd> 
<dt><b>-l</b> [ <b>--license</b> ]</dt> 
<dd>Print licensing information and exit</dd>
</dl> <h3>REQUIRED OPTIONS:</h3>
<dl> 
<dt><b>-i</b> [ <b>--input</b> ] arg</dt> 
<dd>Reference genome(s) in (multi-)FASTA format. [REQUIRED]</dd> 
<dt><b>-o</b> [ <b>--out-prefix</b> ] arg</dt> 
<dd>Output file prefix. Several files with the same prefix will be created. [REQUIRED]</dd>
</dl> <h3>OTHER OPTIONS:</h3>
<dl> 
<dt><b>--do-not-convert-spaces</b></dt> 
<dd>Do not convert all spaces in reference ids to underscores [Default: converting is on]</dd> 
<dt><b>--trim-after-space</b></dt> 
<dd>Trim all reference ids after first space [Default: false]</dd>
</dl> <h2>EXAMPLE</h2>
<p>hilive-build <b>--input</b> hg19.fa <b>--out-prefix</b> ./index/hg19</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
