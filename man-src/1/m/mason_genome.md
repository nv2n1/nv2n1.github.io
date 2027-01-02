---
title: "mason_genome(1)"
name: "mason_genome"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mason_genome/"
description: "mason_genome – Random Genome Simulation"
---

<p>mason_genome – Random Genome Simulation</p> <h2>SYNOPSIS</h2>
<pre><code>mason_genome [OPTIONS] [-l LEN]+ -o OUT.fa</code></pre><h2>DESCRIPTION</h2>
<p>Simulate a random genome to the output file. For each <b>-l</b>/<b>--contig-length</b> entry, a contig with the given length will be simulated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Set verbosity to a minimum.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Enable very verbose output.</dd>
</dl> <h3>Simulation Configuration:</h3>
<dl> 
<dt><b>-l</b>, <b>--contig-length</b> List of <i>INT64</i>'s</dt> 
<dd>Length of the contig to simulate. Give one <b>-l</b> value for each contig to simulate. In range [1..inf].</dd> 
<dt><b>-s</b>, <b>--seed</b> <i>INTEGER</i></dt> 
<dd>The seed to use for the random number generator. Default: <i>42</i>.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--out-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Output file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>mason_genome</b> <b>-l</b> 1000 <b>-l</b> 4000 <b>-o</b> <i>genome.fa</i></dt> 
<dd>Simulate a genome with two contigs of lengths 1000 and 4000 and write it to genome.fa.</dd>
</dl>
