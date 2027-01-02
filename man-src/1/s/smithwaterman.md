---
title: "smithwaterman(1)"
name: "smithwaterman"
section: "1"
letter: "s"
url: "/docs/linux/man/1-smithwaterman/"
description: "smithwaterman – determine similar regions between two strings or nucleotide or protein sequences"
---

<p>smithwaterman – determine similar regions between two strings or nucleotide or protein sequences</p> <h2>SYNOPSIS</h2>
<pre><code>smithwaterman [options] &lt;reference sequence&gt; &lt;query sequence&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The Smith–Waterman algorithm performs local sequence alignment; that is, for determining similar regions between two strings or nucleotide or protein sequences. Instead of looking at the total sequence, the Smith–Waterman algorithm compares segments of all possible lengths and optimizes the similarity measure.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-m</b>, <b>--match-score</b></dt> 
<dd>the match score (default 10.0)</dd> 
<dt><b>-n</b>, <b>--mismatch-score</b></dt> 
<dd>the mismatch score (default <b>-9</b>.0)</dd> 
<dt><b>-g</b>, <b>--gap-open-penalty</b></dt> 
<dd>the gap open penalty (default 15.0)</dd> 
<dt><b>-z</b>, <b>--entropy-gap-open-penalty</b></dt> 
<dd>enable entropy scaling of the gap open penalty</dd> 
<dt><b>-e</b>, <b>--gap-extend-penalty</b></dt> 
<dd>the gap extend penalty (default 6.66)</dd> 
<dt><b>-r</b>, <b>--repeat-gap-extend-penalty</b></dt> 
<dd>use repeat information when generating gap extension penalties</dd> 
<dt><b>-b</b>, <b>--bandwidth</b></dt> 
<dd>bandwidth to use (default 0, or non-banded algorithm)</dd> 
<dt><b>-p</b>, <b>--print-alignment</b></dt> 
<dd>print out the alignment</dd> 
<dt><b>-R</b>, <b>--reverse-complement</b></dt> 
<dd>report the reverse-complement alignment if it scores better</dd>
</dl>
<p>When called with literal reference and query sequences, smithwaterman prints the cigar match positional string and the match position for the query sequence against the reference sequence.</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
