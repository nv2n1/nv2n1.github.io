---
title: "reapr-smaltmap(1)"
name: "reapr-smaltmap"
section: "1"
letter: "r"
url: "/docs/linux/man/1-reapr-smaltmap/"
description: "reapr-smaltmap – map read pairs using SMALT"
---

<p>reapr-smaltmap – map read pairs using SMALT</p> <h2>SYNOPSIS</h2>
<pre><code>reapr smaltmap [options] &lt;assembly.fa&gt; &lt;reads_1.fastq&gt; &lt;reads_2.fastq&gt; &lt;out.bam&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Maps read pairs to an assembly with SMALT, making a final BAM file that is sorted, indexed and has duplicates removed.</p>
<p>The n-th read in &lt;reads_1.fastq&gt; should be the mate of the n-th read in &lt;reads_2.fastq&gt;.</p>
<p>It is assumed that reads are 'innies', i.e. the correct orientation is reads in a pair pointing towards each other (--→ ←--).</p> <h2>OPTIONS</h2>
<p><b>-k</b> &lt;int&gt;</p>
<p>The -k option (kmer hash length) when indexing the genome with 'smalt index' [13]</p>
<p><b>-s</b> &lt;int&gt;</p>
<p>The -s option (step length) when indexing the genome with 'smalt index' [2]</p>
<p><b>-m</b> &lt;int&gt;</p>
<p>The -m option when mapping reads with 'smalt map' [not used by default]</p>
<p><b>-n</b> &lt;int&gt;</p>
<p>The number of threads used when running 'smalt map' [1]</p>
<p><b>-y</b> &lt;float&gt;</p>
<p><br/> The -y option when mapping reads with 'smalt map'. The default of 0.5 means that at least 50% of each read must map perfectly. Depending on the quality of your reads, you may want to increase this to be more stringent (or consider using -m) [0.5]</p>
<p><b>-x</b></p>
<p><br/> Use this to just print the commands that will be run, instead of actually running them</p>
<p><b>-u</b> &lt;int&gt;</p>
<p><br/> The -u option of 'smalt sample'. This is used to estimate the insert size from a sample of the reads, by mapping every n^th read pair [1000]</p> <h2>SEE ALSO</h2>
<p>reapr(1)</p>
