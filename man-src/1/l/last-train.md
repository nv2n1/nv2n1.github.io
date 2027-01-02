---
title: "last-train(1)"
name: "last-train"
section: "1"
letter: "l"
url: "/docs/linux/man/1-last-train/"
description: "last-train – Try to find suitable score parameters for aligning the given sequences"
---

<p>last-train – Try to find suitable score parameters for aligning the given sequences</p> <h2>SYNOPSIS</h2>
<pre><code>last-train [options] lastdb-name sequence-file(s)</code></pre><h2>DESCRIPTION</h2>
<p>Try to find suitable score parameters for aligning the given sequences.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>show more details of intermediate steps</dd>
<dd>Training options:</dd></dl>
<dl> 
<dt><b>--revsym</b></dt> 
<dd>force reverse-complement symmetry</dd> 
<dt><b>--matsym</b></dt> 
<dd>force symmetric substitution matrix</dd> 
<dt><b>--gapsym</b></dt> 
<dd>force insertion/deletion symmetry</dd> 
<dt><b>--fixmat</b>=<i>NAME</i></dt> 
<dd>fix the substitution probabilities to e.g. BLOSUM62</dd> 
<dt><b>--pid</b>=<i>PID</i></dt> 
<dd>skip alignments with &gt; PID% identity (default: 100)</dd> 
<dt><b>--postmask</b>=<i>NUMBER</i></dt> 
<dd>skip mostly-lowercase alignments (default=1)</dd> 
<dt><b>--sample-number</b>=<i>N</i></dt> 
<dd>number of random sequence samples (default: 20000 if <b>--codon</b> else 500)</dd> 
<dt><b>--sample-length</b>=<i>L</i></dt> 
<dd>length of each sample (default: 2000)</dd> 
<dt><b>--scale</b>=<i>S</i></dt> 
<dd>output scores in units of 1/S bits</dd> 
<dt><b>--codon</b></dt> 
<dd>DNA queries &amp; protein reference, with frameshifts</dd>
<dd>Initial parameter options:</dd></dl>
<dl> 
<dt><b>-r</b> SCORE</dt> 
<dd>match score</dd> 
<dt><b>-q</b> COST</dt> 
<dd>mismatch cost</dd> 
<dt><b>-p</b> NAME</dt> 
<dd>match/mismatch score matrix</dd> 
<dt><b>-a</b> COST</dt> 
<dd>gap existence cost</dd> 
<dt><b>-b</b> COST</dt> 
<dd>gap extension cost</dd> 
<dt><b>-A</b> COST</dt> 
<dd>insertion existence cost</dd> 
<dt><b>-B</b> COST</dt> 
<dd>insertion extension cost</dd> 
<dt><b>-F</b> LIST</dt> 
<dd>frameshift probabilities: del-1,del-2,ins+1,ins+2 (default: 1-b,1-b,1-B,1-B)</dd>
<dd>Alignment options:</dd></dl>
<dl> 
<dt><b>-D</b> LENGTH</dt> 
<dd>query letters per random alignment (default: total sample length)</dd> 
<dt><b>-E</b> EG2</dt> 
<dd>maximum expected alignments per square giga</dd> 
<dt><b>-s</b> STRAND</dt> 
<dd>0=reverse, 1=forward, 2=both (default: 2 if DNA and not lastdb <b>-S2</b>, else 1)</dd> 
<dt><b>-S</b> NUMBER</dt> 
<dd>use score matrix: 0=as-is, 1=on query forward strands (default: 1)</dd> 
<dt><b>-C</b> COUNT</dt> 
<dd>omit gapless alignments in COUNT others with &gt; scoreper-length</dd> 
<dt><b>-T</b> NUMBER</dt> 
<dd>type of alignment: 0=local, 1=overlap (default: 0)</dd> 
<dt><b>-R</b> DIGITS</dt> 
<dd>lowercase &amp; simple-sequence options</dd> 
<dt><b>-m</b> COUNT</dt> 
<dd>maximum initial matches per query position (default: 10)</dd> 
<dt><b>-k</b> STEP</dt> 
<dd>use initial matches starting at every STEP-th position in each query (default: 1)</dd> 
<dt><b>-P</b> THREADS</dt> 
<dd>number of parallel threads</dd> 
<dt><b>-X</b> NUMBER</dt> 
<dd>N/X is ambiguous in: 0=neither sequence, 1=reference, 2=query, 3=both (default=0)</dd> 
<dt><b>-Q</b> NAME</dt> 
<dd>input format: fastx, sanger (default=fasta)</dd>
</dl>
