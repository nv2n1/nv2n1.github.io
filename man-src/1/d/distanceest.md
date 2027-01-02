---
title: "DistanceEst(1)"
name: "distanceest"
section: "1"
letter: "d"
url: "/docs/linux/man/1-distanceest/"
description: "DistanceEst – Estimate distances between contigs using paired-end alignments."
---

<p>DistanceEst – Estimate distances between contigs using paired-end alignments.</p> <h2>SYNOPSIS</h2>
<pre><code>DistanceEst -k&lt;kmer&gt; -s&lt;seed-length&gt; -n&lt;npairs&gt; [OPTION]... HIST [PAIR]</code></pre><h2>DESCRIPTION</h2>
<p>Estimate distances between contigs using paired-end alignments.</p>
<dl> 
 
<dd>Arguments:</dd>
</dl>
<dl> 
<dt>HIST</dt> 
<dd>distribution of fragments size</dd> 
<dt>PAIR</dt> 
<dd>alignments between contigs</dd>
<dd>Options:</dd></dl>
<dl> 
<dt><b>--mind</b>=<i>N</i></dt> 
<dd>minimum distance between contigs [-(k-1)]</dd> 
<dt><b>--maxd</b>=<i>N</i></dt> 
<dd>maximum distance between contigs</dd> 
<dt><b>--fr</b></dt> 
<dd>force the orientation to forward-reverse</dd> 
<dt><b>--rf</b></dt> 
<dd>force the orientation to reverse-forward</dd> 
<dt><b>-k</b>, <b>--kmer</b>=<i>N</i></dt> 
<dd>set <b>--mind</b> to -(k-1) bp</dd> 
<dt><b>-l</b>, <b>--min-align</b>=<i>N</i></dt> 
<dd>the minimal alignment size [1]</dd> 
<dt><b>-n</b>, <b>--npairs</b>=<i>NPAIRS</i></dt> 
<dd>minimum number of pairs</dd> 
<dt><b>-s</b>, <b>--seed-length</b>=<i>L</i></dt> 
<dd>minimum length of the seed contigs</dd> 
<dt><b>-q</b>, <b>--min-mapq</b>=<i>N</i></dt> 
<dd>ignore alignments with mapping quality less than this threshold [10]</dd> 
<dt><b>-o</b>, <b>--out</b>=<i>FILE</i></dt> 
<dd>write result to FILE</dd> 
<dt><b>--mle</b></dt> 
<dd>use the MLE [default] (maximum likelihood estimator)</dd> 
<dt><b>--median</b></dt> 
<dd>use the difference of the population median and the sample median</dd> 
<dt><b>--mean</b></dt> 
<dd>use the difference of the population mean and the sample mean</dd> 
<dt><b>--dist</b></dt> 
<dd>output the graph in dist format [default]</dd> 
<dt><b>--dot</b></dt> 
<dd>output the graph in GraphViz format</dd> 
<dt><b>--gv</b></dt> 
<dd>output the graph in GraphViz format</dd> 
<dt><b>--gfa</b></dt> 
<dd>output the graph in GFA2 format</dd> 
<dt><b>--gfa2</b></dt> 
<dd>output the graph in GFA2 format</dd> 
<dt><b>-j</b>, <b>--threads</b>=<i>N</i></dt> 
<dd>use N parallel threads [1]</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>display verbose output</dd> 
<dt><b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>--version</b></dt> 
<dd>output version information and exit</dd> 
<dt><b>--db</b>=<i>FILE</i></dt> 
<dd>specify path of database repository in FILE</dd> 
<dt><b>--library</b>=<i>NAME</i></dt> 
<dd>specify library NAME for sqlite</dd> 
<dt><b>--strain</b>=<i>NAME</i></dt> 
<dd>specify strain NAME for sqlite</dd> 
<dt><b>--species</b>=<i>NAME</i></dt> 
<dd>specify species NAME for sqlite</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Jared Simpson and Shaun Jackman.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;abyss-users@bcgsc.ca&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2014 Canada's Michael Smith Genome Sciences Centre</p>
