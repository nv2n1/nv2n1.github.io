---
title: "run_mappers(1)"
name: "run_mappers"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_mappers/"
description: "run_mappers – run a read mapper to map reads to reference genomes"
---

<p>run_mappers – run a read mapper to map reads to reference genomes</p> <h2>SYNOPSIS</h2>
<pre><code>run_mappers NAMES READS -i REF -o OUT -m MAPPER</code></pre><h2>DESCRIPTION</h2>
<p>Run a read mapper to map reads to reference genomes.</p>
<p>The names in the NAMES file will be inserted in the provided string patterns. Each pattern must contain exactly one &quot;%s&quot; placeholder (python string formatting).</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>NAMES</i></dt> 
<dd>Filename of the names file; the plain text names file should contain one name per line. The name is used as identifier in the whole algorithm.</dd> 
<dt><i>READS</i></dt> 
<dd>File containing the reads to be mapped.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-m</b> MAPPER, <b>--mapper</b>=<i>MAPPER</i></dt> 
<dd>Identifier of mapper defined in core/tools.py [default: none]</dd> 
<dt><b>-i</b> REF, <b>--index</b>=<i>REF</i></dt> 
<dd>Pattern, that points to the reference sequences/indices when used with a name. Placeholder for the name is &quot;%s&quot;. [default: ./ref/%s.fasta]</dd> 
<dt><b>-o</b> OUT, <b>--output</b>=<i>OUT</i></dt> 
<dd>Pattern, that points to the output SAM file, when used with a name. Placeholder for the name is &quot;%s&quot;. [default: ./SAM/%s.sam]</dd>
</dl>
