---
title: "samblaster(1)"
name: "samblaster"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samblaster/"
description: "samblaster: – post processing on an aligner (eg. bwa mem):"
---

<p>samblaster: – post processing on an aligner (eg. bwa mem):</p> <h2>SYNOPSIS</h2>
<pre><code>bwa mem &lt;idxbase&gt; samp.r1.fq samp.r2.fq | samblaster [-e] [-d samp.disc.sam] [-s samp.split.sam] | samtools view -Sb - &gt; samp.out.bam bwa mem -M &lt;idxbase&gt; samp.r1.fq samp.r2.fq | samblaster -M [-e] [-d samp.disc.sam] [-s samp.split.sam] | samtools view -Sb - &gt; samp.out.bam</code></pre><h2>DESCRIPTION</h2>
<p>Tool to mark duplicates and optionally output split reads and/or discordant pairs. Input sam file must contain paired end data, contain sequence header and be sorted by read ids. Output will be all alignments in the same order as input, with duplicates marked with FLAG 0x400.</p> <h3>For use with a pre-existing bam file to pull split, discordant and/or unmapped reads:</h3>
<dl> 
 
<dd>samtools view <b>-h</b> samp.bam | samblaster [-a] [-e] [-d samp.disc.sam] [-s samp.split.sam] [-u samp.umc.fasta] <b>-o</b> <i>/dev/null</i></dd>
</dl> <h2>OPTIONS</h2>
<p>Input/Output Options: <b>-i</b> <b>--input</b> FILE Input sam file [stdin]. <b>-o</b> <b>--output</b> FILE Output sam file for all input alignments [stdout]. <b>-d</b> <b>--discordantFile</b> FILE Output discordant read pairs to this file. [no discordant file output] <b>-s</b> <b>--splitterFile</b> FILE Output split reads to this file abiding by parameters below. [no splitter file output] <b>-u</b> <b>--unmappedFile</b> FILE Output unmapped/clipped reads as FASTQ to this file abiding by parameters below. [no unmapped file output].</p>
<dl> 
<dt>Requires soft clipping in input file.</dt> 
<dd>Will output FASTQ if QUAL information available, otherwise FASTA.</dd>
</dl>
<p>Other Options: <b>-a</b> <b>--acceptDupMarks</b> Accept duplicate marks already in input file instead of looking for duplicates in the input. <b>-e</b> <b>--excludeDups</b> Exclude reads marked as duplicates from discordant, splitter, and/or unmapped file. <b>-r</b> <b>--removeDups</b> Remove duplicates reads from all output files. (Implies <b>--excludeDups</b>).</p>
<dl> 
<dt><b>--addMateTags</b></dt> 
<dd>Add MC and MQ tags to all output paired-end SAM lines.</dd> 
<dt><b>--ignoreUnmated</b></dt> 
<dd>Suppress abort on unmated alignments. Use only when sure input is read-id grouped and alignments have been filtered.</dd>
</dl>
<p><b>-M</b> Run in compatibility mode; both 0x100 and 0x800 are considered chimeric. Similar to BWA MEM <b>-M</b> option.</p>
<dl> 
<dt><b>--maxSplitCount</b></dt> 
<dd>INT Maximum number of split alignments for a read to be included in splitter file. [2]</dd>
</dl>
<p><b>--maxUnmappedBases</b> INT Maximum number of un-aligned bases between two alignments to be included in splitter file. [50]</p>
<dl> 
<dt><b>--minIndelSize</b></dt> 
<dd>INT Minimum structural variant feature size for split alignments to be included in splitter file. [50]</dd> 
<dt><b>--minNonOverlap</b></dt> 
<dd>INT Minimum non-overlaping base pairs between two alignments for a read to be included in splitter file. [20]</dd> 
<dt><b>--minClipSize</b></dt> 
<dd>INT Minimum number of bases a mapped read must be clipped to be included in unmapped file. [20]</dd>
</dl>
<p><b>-q</b> <b>--quiet</b> Output fewer statistics.</p> <h2>VERSION</h2>
<p>0.1.24</p> <h2>AUTHOR</h2>
<p>Greg Faust (gf4ea@virginia.edu)</p>
