---
title: "pxcat(1)"
name: "pxcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxcat/"
description: "pxcat – sequence file concatenation"
---

<p>pxcat – sequence file concatenation</p> <h2>SYNOPSIS</h2>
<pre><code>pxcat [OPTIONS]... FILES</code></pre><h2>DESCRIPTION</h2>
<p>Sequence file concatenation. Can use wildcards e.g.:</p>
<dl> 
 
<dd>pxcat <b>-s</b> *.phy <b>-o</b> my_cat_file.fa</dd>
</dl> <h3>However, if the argument list is too long (shell limit), put filenames in a file:</h3>
<dl> 
 
<dd>for x in *.phy</dd> 
 
<dd>do echo $x &gt;&gt; flist.txt</dd> 
 
<dd>done</dd>
</dl> <h3>and call using the -f option:</h3>
<dl> 
 
<dd>pxcat <b>-f</b> flist.txt <b>-o</b> my_cat_file.fa</dd>
</dl>
<p>This will take fasta, fastq, phylip, and nexus sequence formats. Individual files may be of different formats.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--seqf</b>=<i>FILE</i></dt> 
<dd>list of input sequence files (space delimited)</dd> 
<dt><b>-f</b>, <b>--flist</b>=<i>FILE</i></dt> 
<dd>file listing input files (one per line)</dd> 
<dt><b>-p</b>, <b>--partf</b>=<i>FILE</i></dt> 
<dd>output partition file, none otherwise</dd> 
<dt><b>-u</b>, <b>--uppercase</b></dt> 
<dd>export characters in uppercase</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output sequence file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph F. Walker, Joseph W. Brown, Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2024 FePhyFoFum License GPLv3</p>
