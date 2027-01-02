---
title: "parseAlignment(1)"
name: "parsealignment"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parsealignment/"
description: "parseAlignment – pre-compute probabilities of (observed) reads alignments"
---

<p>parseAlignment – pre-compute probabilities of (observed) reads alignments</p> <h2>SYNOPSIS</h2>
<pre><code>parseAlignment -o &lt;outFileName&gt; -s &lt;trSeqFileName&gt; [OPTIONS] [alignment file]</code></pre><h2>DESCRIPTION</h2>
<p>Pre-computes probabilities of (observed) reads' alignments.</p>
<dl> 
 
<dd>[alignment file] should be in either SAM or BAM format.</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--help</b></p>
<dl> 
 
<dd>Show this help information.</dd>
</dl>
<p><b>--distributionFile=</b>&lt;distributionFileName&gt;</p>
<dl> 
 
<dd>Name of file to which read-distribution should be saved.</dd>
</dl>
<p><b>--excludeSingletons</b></p>
<dl> 
 
<dd>Exclude single mate alignments for paired-end reads. (default: Off)</dd>
</dl>
<p><b>-e</b> &lt;expFileName&gt; , <b>--expressionFile=</b>&lt;expFileName&gt;</p>
<dl> 
 
<dd>Transcript relative expression estimates <b>---</b> for better non-uniform read distribution estimation.</dd>
</dl>
<p><b>--failed=</b>&lt;failed&gt;</p>
<dl> 
 
<dd>File name where to save names of reads that failed to align.</dd>
</dl>
<p><b>-f</b> &lt;format&gt; , <b>--format=</b>&lt;format&gt;</p>
<dl> 
 
<dd>Input format: either SAM, BAM.</dd>
</dl>
<p><b>--lenMu=</b>&lt;lenMu&gt;</p>
<dl> 
 
<dd>Set mean of log fragment length distribution. (l_frag ~ LogNormal(mu,sigma^2))</dd>
</dl>
<p><b>--lenSigma=</b>&lt;lenSigma&gt;</p>
<dl> 
 
<dd>Set sigma^2 (or variance) of log fragment length distribution. (l_frag ~ LogNormal(mu,sigma^2))</dd>
</dl>
<p><b>--mateNamesDiffer</b></p>
<dl> 
 
<dd>Mates from paired-end reads have different names. (default: Off)</dd>
</dl>
<p><b>-l</b> &lt;maxAlignments&gt; , <b>--limitA=</b>&lt;maxAlignments&gt;</p>
<dl> 
 
<dd>Limit maximum number of alignments per read. (Reads with more alignments are skipped.)</dd>
</dl>
<p><b>--noiseMismatches=</b>&lt;numNoiseMismatches&gt;</p>
<dl> 
 
<dd>Number of mismatches to be considered as noise. (default: 6)</dd>
</dl>
<p><b>-o</b> &lt;outFileName&gt; , <b>--outFile=</b>&lt;outFileName&gt;</p>
<dl> 
 
<dd>Name of the output file.</dd>
</dl>
<p><b>-P</b> &lt;procN&gt; , <b>--procN=</b>&lt;procN&gt;</p>
<dl> 
 
<dd>Maximum number of threads to be used. This provides speedup mostly when using non-uniform read distribution model (i.e. no <b>--uniform</b> flag). (default: 4)</dd>
</dl>
<p><b>-N</b> &lt;readsN&gt; , <b>--readsN=</b>&lt;readsN&gt;</p>
<dl> 
 
<dd>Total number of reads. This is not necessary if [SB]AM contains also reads with no valid alignments.</dd>
</dl>
<p><b>--show1warning</b></p>
<dl> 
 
<dd>Show first alignments that are considered wrong (TID unknown, TID mismatch, wrong strand). (default: Off)</dd>
</dl>
<p><b>-t</b> &lt;trInfoFileName&gt; , <b>--trInfoFile=</b>&lt;trInfoFileName&gt;</p>
<dl> 
 
<dd>File to save transcript information extracted from [BS]AM file and reference.</dd>
</dl>
<p><b>-s</b> &lt;trSeqFileName&gt; , <b>--trSeqFile=</b>&lt;trSeqFileName&gt;</p>
<dl> 
 
<dd>Transcript sequence in FASTA format <b>---</b> for non-uniform read distribution estimation.</dd>
</dl>
<p><b>--trSeqHeader=</b>&lt;trSeqHeader&gt;</p>
<dl> 
 
<dd>Transcript sequence header format enables gene name extraction (standard/gencode). (default: standard)</dd>
</dl>
<p><b>--uniform</b></p>
<dl> 
 
<dd>Use uniform read distribution. (default: Off)</dd>
</dl>
<p><b>--unstranded</b></p>
<dl> 
 
<dd>Paired read are not strand specific. (default: Off)</dd>
</dl>
<p><b>-v</b> , <b>--verbose</b></p>
<dl> 
 
<dd>Verbose output. (default: Off)</dd>
</dl>
<p><b>-V</b> , <b>--veryVerbose</b></p>
<dl> 
 
<dd>Very verbose output. (default: Off)</dd>
</dl>
