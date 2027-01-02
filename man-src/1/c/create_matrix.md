---
title: "create_matrix(1)"
name: "create_matrix"
section: "1"
letter: "c"
url: "/docs/linux/man/1-create_matrix/"
description: "create_matrix – calculate the genome abundance similarity matrix"
---

<p>create_matrix – calculate the genome abundance similarity matrix</p> <h2>SYNOPSIS</h2>
<pre><code>create_matrix [options] NAMES</code></pre><h2>DESCRIPTION</h2>
<p>Calculate the similarity matrix.</p>
<p>First, a set of reads is simulated for every reference genome using a read simulator from core/tools.py specified via <b>-s</b>. Second, the simulated reads of each species are mapped against all reference genomes using the mapper specified with <b>-m</b>. Third, the resulting SAM-files are analyzed to calculate the similarity matrix. The similarity matrix is stored as a numpy file (<b>-o</b>).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>NAMES</b></dt> 
<dd>Filename of the names file; the plain text names file should contain one name per line. The name is used as identifier in the whole algorithm.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-s</b> SIMULATOR, <b>--simulator</b>=<i>SIMULATOR</i></dt> 
<dd>Identifier of read simulator defined in core/tools.py [default: none]</dd> 
<dt><b>-r</b> REF, <b>--reference</b>=<i>REF</i></dt> 
<dd>Reference sequence file pattern for the read simulator. Placeholder for the name is &quot;%s&quot;. [default: ./ref/%s.fasta]</dd> 
<dt><b>-m</b> MAPPER, <b>--mapper</b>=<i>MAPPER</i></dt> 
<dd>Identifier of mapper defined in core/tools.py [default: none]</dd> 
<dt><b>-i</b> INDEX, <b>--index</b>=<i>INDEX</i></dt> 
<dd>Reference index files for the read mapper. Placeholder for the name is &quot;%s&quot;. [default: ./ref/%s.fasta]</dd> 
<dt><b>-t</b> TEMP, <b>--temp</b>=<i>TEMP</i></dt> 
<dd>Directory to store temporary simulated datasets and SAM files. [default: ./temp]</dd> 
<dt><b>-o</b> OUT, <b>--output</b>=<i>OUT</i></dt> 
<dd>Output similarity matrix file. [default: ./similarity_matrix.npy]</dd>
</dl>
