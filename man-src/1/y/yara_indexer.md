---
title: "yara_indexer(1)"
name: "yara_indexer"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yara_indexer/"
description: "yara_indexer – Yara Indexer"
---

<p>yara_indexer – Yara Indexer</p> <h2>SYNOPSIS</h2>
<pre><code>yara_indexer [OPTIONS] &lt;REFERENCE FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Yara - Yet Another Read Aligner.</p>
<p>See <i>https://www.seqan.de/apps/yara</i> for more information.</p>
<p>(c) Copyright 2011-2026 by Enrico Siragusa.</p>
<p>(c) Copyright 2013 by NVIDIA Corporation.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>REFERENCE_FILE</b> <i>INPUT_FILE</i></dt> 
<dd>A reference genome file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Displays verbose output.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-prefix</b> <i>OUTPUT_PREFIX</i></dt> 
<dd>Specify a filename prefix for the reference genome index. Default: use the filename prefix of the reference genome.</dd> 
<dt><b>-td</b>, <b>--tmp-dir</b> <i>STRING</i></dt> 
<dd>Specify a temporary directory where to construct the index. Default: use the output directory.</dd>
</dl>
