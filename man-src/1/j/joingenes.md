---
title: "joingenes(1)"
name: "joingenes"
section: "1"
letter: "j"
url: "/docs/linux/man/1-joingenes/"
description: "joingenes – merge several gene sets into one"
---

<p>joingenes – merge several gene sets into one</p> <h2>SYNOPSIS</h2>
<pre><code>joingenes [parameters] --genesets=file1,file2,... --output=ofile</code></pre><h2>DESCRIPTION</h2>
<p>This program works in several steps:</p>

<p>1.divide the set of all transcripts into smaller sets, in which all transcripts are on the same sequence and are overlapping at least with one other transcript in this set (set is called &quot;overlap&quot;)</p>

<p>2.delete all duplications of transcripts and save the variant with the highest &quot;score&quot;</p>

<p>3.if sequence ranges are set for some transcripts, the program detects, whether the distance to that range is dangerously close</p>

<p>4.join:</p>
<p>•if there is a transcript dangerously close to one/both end(s) of a sequence range, the program creates a copy without the corresponding terminal exon</p>

<p>•if there is a transcript with start or stop codon in a set and a second one without this codon and they are &quot;joinable&quot;, than this step joins the corresponding terminal exons</p> 
<p>5.selection: selects the &quot;best&quot; gene structure out of all possible &quot;maximum&quot; gene structures</p>
<p>•&quot;maximum&quot; gene structure is a set of transcripts from an overlap so that there is no other transcript in the overlap, which can be added to the set without producing a &quot;contradiction&quot;</p>

<p>•a gene structure is &quot;better&quot; than another one, if it has the transcript with the highest &quot;score&quot;, which is not present in the other gene structure.</p> <h2>OPTIONS</h2> <h3>Mandatory parameters:</h3>
<p><b>--genesets=file1,file2,...</b>/<b>-g file1,file2,...</b></p>
<p>where &quot;file1,file2,...,filen&quot; have to be data files with genesets in GTF format</p>
<p><b>--output=ofile</b>/<b>-o ofile</b></p>
<p>where &quot;ofile&quot; is the name for an output file (GTF)</p> <h3>Optional parameters:</h3>
<p><b>--priorities=pr1,pr2,...</b>/<b>-p pr1,pr2,...</b></p>
<p>where &quot;pr1,pr2,...,prn&quot; have to be positiv integers (different from 0). Have to be as many as filenames are added. Bigger numbers means a higher priority. If no priorities are added, the program will set all priorties to 1. This option is only useful if there is more than one geneset. If there is a conflict between two transcripts, so that they can not be picked in the same genestructure, joingenes decides for the one with the highest priority.</p>
<p><b>--errordistance=x</b>/<b>-e x</b></p>
<p>where &quot;x&quot; is a non-negative integer. If a prediction is ⇐x bases next to a prediction range border, the program supposes, that there could be a mistake. Default is 1000. To disable the function, set errordistance to a negative number (e.g. -1).</p>
<p><b>--genemodel=x</b>/<b>-m x</b></p>
<p>where &quot;x&quot; is a genemodel from the set {eukaryote, bacterium}. Default is eukaryotic.</p>
<p><b>--alternatives</b>/<b>-a</b></p>
<p>If this flag is set, the program joins different genes if the transcripts of the genes are alternative variants.</p>
<p><b>--suppress=pr1,pr2,..</b>/<b>-s pr1,pr2,...</b></p>
<p>where &quot;pr1,pr2,...,prm&quot; have to be positive integers (different from 0). Default is none. If the core of a joined/non-joined transcript has one of these priorities it will not occur in the output file.</p>
<p><b>--stopincoding</b>/<b>-i</b></p>
<p>If this flag is set, the program joins the stop_codons to the CDS.</p>
<p><b>--nojoin</b>/<b>-j</b></p>
<p>If this flag is set, the program will not join/merge/shuffle; it will only decide between the unchanged input transcripts and output them.</p>
<p><b>--noselection</b>/<b>-l</b></p>
<p>If this flag is set, the program will NOT select at the end between &quot;contradictory&quot; transcripts. &quot;contradictory&quot; is self defined with respect to known biological terms. The selection works with a self defined scoring function.</p>
<p><b>--onlycompare</b>/<b>-c</b></p>
<p>If this flag is set, it disables the normal function of the program and activates a compare and separate mode to separate equal transcripts from non equal ones.</p> <h2>AUTHORS</h2>
<p>AUGUSTUS was written by M. Stanke, O. Keller, S. König, L. Gerischer and L. Romoth.</p> <h2>ADDITIONAL DOCUMENTATION</h2>
<p>An exhaustive documentation can be found in the file /usr/share/doc/augustus/README.md.gz.</p>
