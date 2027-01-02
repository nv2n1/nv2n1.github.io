---
title: "surankco-feature(1)"
name: "surankco-feature"
section: "1"
letter: "s"
url: "/docs/linux/man/1-surankco-feature/"
description: "surankco-feature – feature generation from contigs and corresponding reads"
---

<p>surankco-feature – feature generation from contigs and corresponding reads</p> <h2>SYNOPSIS</h2>
<pre><code>surankco-feature [options]</code></pre><h2>DESCRIPTION</h2>
<p>Feature generation from contigs (ACE format) and corresponding reads (QUAL or FASTQ format).</p> <h2>OPTIONS</h2>
<p><b>-a</b> ASSEMBLIES, <b>--assemblies</b>=<i>ASSEMBLIES</i></p>
<dl> 
 
<dd>Indicate a list of assembly files (comma separated), correct suffixes are mandatory (e.g. &quot;.ace&quot;)</dd>
</dl>
<p><b>-d</b> DIRECTORY, <b>--directory</b>=<i>DIRECTORY</i></p>
<dl> 
 
<dd>Indicate a directory containing assembly files with indicated format (default: ace, see parameter <b>-f</b>)</dd>
</dl>
<p><b>-f</b> ASSEMBLY.FORMAT, <b>--assembly</b>.format=ASSEMBLY.FORMAT</p>
<dl> 
 
<dd>Indicate assembly/contig format (resp. suffix), either &quot;ace&quot; (default) or &quot;contigs.fasta&quot;</dd>
</dl>
<p><b>-r</b> READ.QUALITY.FORMAT, <b>--read</b>.quality.format=READ.QUALITY.FORMAT</p>
<dl> 
 
<dd>Indicate the read quality format: qual, qua or fastq for ACE (default=&quot;qual&quot;) resp. sam or bam for contigs.fasta (default=&quot;sam&quot;)</dd>
</dl>
<p><b>-q</b> FASTQ.VERSION, <b>--fastq</b>.version=FASTQ.VERSION</p>
<dl> 
 
<dd>Indicate the fastq version: auto, sanger, solexa, illumina13, illumina15, illumina18 (default). Only needed for ACE assemblies.</dd>
</dl>
<p><b>-s</b> SPLIT.REGEX, <b>--split</b>.regex=SPLIT.REGEX</p>
<dl> 
 
<dd>Indicate a regular expression to cutoff read names (e.g. if modified by the assembler). Only needed for ACE assemblies. Note, if a backslash &quot;\&quot; is needed use &quot;\\\\&quot;!</dd>
</dl>
<p><b>-t</b> THREADS, <b>--threads</b>=<i>THREADS</i></p>
<dl> 
 
<dd>Indicate a number of cores or threads to use. Might speed up some parallelized operations (default: 1)</dd>
</dl>
<p><b>-m</b> MEMORY, <b>--memory</b>=<i>MEMORY</i></p>
<dl> 
 
<dd>Indicate the maximum memory usage (in Gb) of Javas virtual machine (default: 32). Try to increase if big data sets report heap space problems.</dd>
</dl>
<p><b>-k</b>, <b>--kmer</b>.features</p>
<dl> 
 
<dd>Indicates whether k-mer features should be computed (experimental, very long runtime) or not (default)</dd>
</dl>
<p><b>-g</b> EXPECTED.GENOME.SIZE, <b>--expected</b>.genome.size=EXPECTED.GENOME.SIZE</p>
<dl> 
 
<dd>Indicate a list of expected genome sizes (comma separated) or one value for all assemblies. Default is 0, which will estimate the genome sizes as sum of contig lengths.</dd>
</dl>
<p><b>-c</b> CONTIG.SIZE.FILTER, <b>--contig</b>.size.filter=CONTIG.SIZE.FILTER</p>
<dl> 
 
<dd>Indicate a minimum contig size. Default: 0</dd>
</dl>
<p><b>-h</b>, <b>--help</b></p>
<dl> 
 
<dd>Show this help message and exit</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
