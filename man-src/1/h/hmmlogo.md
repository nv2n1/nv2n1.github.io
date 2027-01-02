---
title: "hmmlogo(1)"
name: "hmmlogo"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmmlogo/"
description: "hmmlogo – produce a conservation logo graphic from a profile"
---

<p>hmmlogo – produce a conservation logo graphic from a profile</p>

 <h2>SYNOPSIS</h2>
<pre><code>hmmlogo [options] hmmfile</code></pre><h2>DESCRIPTION</h2>
<p><b>hmmlogo</b> computes letter height and indel parameters that can be used to produce a profile HMM logo. This tool is essentially a command-line interface for much of the data underlying the Skylign logo server (skylign.org).</p>
<p>By default, <b>hmmlogo</b> prints out a table of per-position letter heights (dependent on the requested height method), then prints a table of per-position gap probabilities.</p>
<p>In a typical logo, the total height of a stack of letters for one position depends on the information content of the position, and that stack height is subdivided according to the emission probabilities of the letters of the alphabet.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Help; print a brief reminder of command line usage and all available options.   </dd> 
<dt><b>--height_relent_all</b></dt> 
<dd>Total height = relative entropy (aka information content); all letters are given a positive height. (default)  </dd> 
<dt><b>--height_relent_abovebg</b></dt> 
<dd>Total height = relative entropy (aka information content); only letters with above-background probability are given positive height.  </dd> 
<dt><b>--height_score</b></dt> 
<dd>Total height = sums of scores of positive-scoring letters; letter height depends on the score of that letter at that position. Only letters with above-background probability (positive score) are given positive height. (Note that only letter height is meaningful - stack height has no inherent meaning).  </dd> 
<dt><b>--no_indel</b></dt> 
<dd>Don't print out the indel probability table.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>See <b>hmmer</b>(1) for a master man page with a list of all the individual man pages for programs in the HMMER package.</p>

<p>For complete documentation, see the user guide that came with your HMMER distribution (Userguide.pdf); or see the HMMER web page (http://hmmer.org/).</p>

 <h2>COPYRIGHT</h2>
<pre>Copyright (C) 2023 Howard Hughes Medical Institute.
Freely distributed under the BSD open source license.</pre>
<p>For additional information on copyright and licensing, see the file called COPYRIGHT in your HMMER source distribution, or see the HMMER web page (http://hmmer.org/).</p>

 <h2>AUTHOR</h2>
<pre>http://eddylab.org</pre>
