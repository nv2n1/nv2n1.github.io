---
title: "run_mapsembler2_pipeline(1)"
name: "run_mapsembler2_pipeline"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_mapsembler2_pipeline/"
description: "run_mapsembler2_pipeline – pipelines the mapsembler2 tools"
---

<p>run_mapsembler2_pipeline – pipelines the mapsembler2 tools</p> <h2>SYNOPSIS</h2>
<pre><code>run_mapsembler_and_phaser.sh -s &lt;starter.fasta&gt; -r &lt;reads.faste&gt; -t [1/2/3/4]&lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>run_mapsembler_pipeline.sh, a pipelining mapsembler2_extremities, mapsembler2_extend and kissread_g</p> <h2>OPTIONS</h2>
<p><b>-s</b>: file containing starters (fasta)</p>
<p><b>-r</b> list of reads separated by space, surrounded by the '&quot;' character. Note that reads may be in fasta or fastq format, gzipped or not. Example: <b>-r</b> &quot;data_sample/reads_sequence1.fasta data_sample/reads_sequence2.fasta.gz&quot;.</p>
<p><b>-t</b>: kind of assembly: 1=unitig (fasta), 2=contig (fasta), 3=unitig (graph), 4=contig(graph)</p> <h3>OPTIONAL</h3>
<p><b>-p</b> prefix. All out files will start with this prefix. Example: <b>-p</b> my_prefix</p>
<p><b>-k</b> value. Set the length of used kmers. Must fit the compiled value. Default=31. Example <b>-k</b> 31</p>
<p><b>-c</b> value. Set the minimal coverage. Default=5. Example <b>-c</b> 5</p>
<p><b>-d</b> value. Set the number of authorized substitutions used while mapping reads on found SNPs. Default=1. Example: <b>-d</b> 1</p>
<p><b>-g</b> value. Estimated genome size. Used only to control memory usage. e.g. 3 billion (3000000000) uses 4Gb of RAM. Default=10 million. Example: <b>-d</b> 10000000</p>
<p><b>-f</b> value. Set the process of search in the graph (1=Breadth and 2=Depth). Default=1. Example: <b>-f</b> 1</p>
<p><b>-x</b> value. Set the maximal nodes length . Default=40. Example: <b>-x</b> 40</p>
<p><b>-y</b> value. Set the maximal graph depth . Default=10000. Example: <b>-y</b> 10000</p>
<p><b>-h</b> Prints this message and exist</p> <h2>SEE ALSO</h2>
<p>Any further question: read the readme file or contact us: pierre.peterlongo@inria.fr</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
