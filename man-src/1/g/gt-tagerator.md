---
title: "gt-tagerator(1)"
name: "gt-tagerator"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gt-tagerator/"
description: "gt-tagerator – Map short sequence tags in given index."
---

<p>gt-tagerator – Map short sequence tags in given index.</p> <h2>SYNOPSIS</h2>
<pre><code>gt tagerator [options] -q tagfile [-esa|-pck] indexname</code></pre><h2>DESCRIPTION</h2>
<p><b>-q</b></p>
<p>Specify files containing the short sequence tags</p>
<p><b>-e</b> [<i>value</i>]</p>
<p>Specify the allowed number of differences (replacements/insertions/deletions)</p>
<p><b>-esa</b> [<i>string</i>]</p>
<p>Specify index (enhanced suffix array) (default: undefined)</p>
<p><b>-pck</b> [<i>string</i>]</p>
<p>Specify index (packed index) (default: undefined)</p>
<p><b>-nod</b> [<i>yes|no</i>]</p>
<p>Do not compute direct matches (default: no)</p>
<p><b>-nop</b> [<i>yes|no</i>]</p>
<p>Do not compute palindromic matches (i.e. no reverse complemented matches.) (default: no)</p>
<p><b>-best</b> [<i>yes|no</i>]</p>
<p>Compute only best matches, i.e. only for smallest edit distance with matches (default: no)</p>
<p><b>-maxocc</b> [<i>value</i>]</p>
<p>specify max number of match-occurrences (default: 0)</p>
<p><b>-skpp</b> [<i>yes|no</i>]</p>
<p>Skip prefix of pattern (only in pdiff mode) (default: no)</p>
<p><b>-withwildcards</b> [<i>yes|no</i>]</p>
<p>output matches containing wildcard characters (e.g. N); only relevant for approximate matching (default: yes)</p>
<p><b>-output</b></p>
<p>use combination of the following keywords to specify output tagnum show ordinal number of tag tagseq show tag sequence dblength show length of match in database dbstartpos show start position of match in database abspos show absolute value of dbstartpos dbsequence show sequence of match strand show strand edist show edit distance tagstartpos show start position of match in tag (only for -maxocc) taglength show length of match in tag (only for -maxocc) tagsuffixseq show suffix tag involved in match (only for -maxocc)</p>
<p><b>-v</b> [<i>yes|no</i>]</p>
<p>be verbose (default: no)</p>
<p><b>-help</b></p>
<p>display help and exit</p>
<p><b>-version</b></p>
<p>display version information and exit</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;kurtz@zbh.uni-hamburg.de&gt;.</p>
