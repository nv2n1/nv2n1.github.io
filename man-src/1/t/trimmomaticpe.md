---
title: "TrimmomaticPE(1)"
name: "trimmomaticpe"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trimmomaticpe/"
description: "TrimmomaticPE – flexible read trimming tool for Illumina NGS data"
---

<p>TrimmomaticPE – flexible read trimming tool for Illumina NGS data</p> <h2>SYNOPSIS</h2>
<p>Paired End Mode:</p><p>TrimmomaticPE [-threads threads] [-phred33 | -phred64] [-trimlog logFile] paired output 1 unpaired output 1 paired output 2 unpaired output 2 step 1 ...</p><p>Single End Mode:</p><p>TrimmomaticSE [-threads threads] [-phred33 | -phred64] [-trimlog logFile] output step 1 ...</p><h2>DESCRIPTION</h2>
<p>Trimmomatic performs a variety of useful trimming tasks for illumina paired-end and single ended data.The selection of trimming steps and their associated parameters are supplied on the command line.</p>
 <h2>OPTIONS</h2>
<p><b>-phred</b></p>
<p>If no quality score is specified, phred-64 is the default.</p>
<p><b>-trimlog</b></p>
<p>Specifying a trimlog file creates a log of all read trimmings, indicating the following details:</p><ul> <li>the read name</li> <li>the surviving sequence length</li> <li>the location of the first surviving base, aka. the amount trimmed from the start</li> <li>the location of the last surviving base in the original read</li> <li>the amount trimmed from the end</li>
</ul>
<dl> 
 
<dd>Multiple steps can be specified as required, by using additional arguments at the end.</dd>
</dl>
<p>Most steps take one or more settings, delimited by ´:´ (a colon)</p>
<p>Step options:</p>
<dl> 
 
<dd> <pre>ILLUMINACLIP:&lt;fastaWithAdaptersEtc&gt;:&lt;seed mismatches&gt;:&lt;palindrome clip threshold&gt;:&lt;simple clip threshold&gt;
    fastaWithAdaptersEtc: specifies the path to a fasta file containing all the adapters, PCR sequences etc.
    The naming of the various sequences within this file determines how they are used. See below.
    seedMismatches: specifies the maximum mismatch count which will still allow a full match to be performed
    palindromeClipThreshold: specifies how accurate the match between the two ´adapter ligated´ reads must be for PE palindrome read alignment.
    simpleClipThreshold: specifies how accurate the match between any adapter etc. sequence must be against a read.
    .
    The adapters are installed on the Debian system at /usr/share/trimmomatic/.
SLIDINGWINDOW:&lt;windowSize&gt;:&lt;requiredQuality&gt;
    windowSize: specifies the number of bases to average across
    requiredQuality: specifies the average quality required.
LEADING:&lt;quality&gt;
    quality: Specifies the minimum quality required to keep a base.
TRAILING:&lt;quality&gt;
    quality: Specifies the minimum quality required to keep a base.
CROP:&lt;length&gt;
    length: The number of bases to keep, from the start of the read.
HEADCROP:&lt;length&gt;
    length: The number of bases to remove from the start of the read.
MINLENGTH:&lt;length&gt;
    length: Specifies the minimum length of reads to be kept.</pre> </dd> 
 

</dl>
<p>Trimming Order</p>
<p>Trimming occurs in the order which the steps are specified on the command line. It is recommended in most cases that adapter clipping, if required, is done as early as possible.</p> <h2>EXAMPLES</h2>
<p>Paired End:</p>
<p><b>TrimmomaticPE</b> s_1_1_sequence.txt.gz s_1_2_sequence.txt.gz lane1_forward_paired.fq.gz lane1_forward_unpaired.fq.gz lane1_reverse_paired.fq.gz lane1_reverse_unpaired.fq.gz ILLUMINACLIP:/usr/share/trimmomatic/illuminaClipping.fa:2:40:15 LEADING:3 TRAILING:3 SLIDINGWINDOW:4:15 MINLEN:36</p>
<p>This will perform the following:</p>
<dl> 
 
<dd> <pre>Remove adapters
Remove leading low quality or N bases (below quality 3)
Remove trailing low quality or N bases (below quality 3)
Scan the read with a 4-base wide sliding window, cutting when the average quality per base drops below 15
Drop reads below the 36 bases long</pre> </dd> 
 

</dl>
<p>The equivalent for single-ended reads is:</p>
<p><b>TrimmomaticSE</b> s_1_1_sequence.txt.gz lane1_forward.fq.gz ILLUMINACLIP:/usr/share/trimmomatic/illuminaClipping.fa:2:40:15 LEADING:3 TRAILING:3 SLIDINGWINDOW:4:15 MINLEN:36</p>
