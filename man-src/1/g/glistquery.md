---
title: "glistquery(1)"
name: "glistquery"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glistquery/"
description: "glistquery – print the frequencies of k-mers in a list file"
---

<p>glistquery – print the frequencies of k-mers in a list file</p> <h2>SYNOPSIS</h2>
<pre><code>glistquery &lt;INPUTLIST&gt; [OPTIONS]</code></pre><h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b> - print version information and exit</p>
<p><b>-h</b>, <b>--help</b> - print this usage screen and exit</p>
<p><b>-stat</b> - print statistics of the list file and exit</p>
<p><b>-median</b> - print min/max/median/average and exit</p>
<p><b>-q</b>, <b>--query</b> - single query word</p>
<p><b>-f</b>, <b>--queryfile</b> - list of query words in a file</p>
<p><b>-s</b>, <b>--seqfile</b> - FastA/FastQ file</p>
<p><b>-l</b>, <b>--listfile</b> - list file made by glistmaker</p>
<p><b>-mm</b>, <b>--mismatch</b> NUMBER - specify number of mismatches (default 0, can be used with <b>-d</b> and <b>-dd</b>)</p>
<p><b>-p</b>, <b>--perfectmatch</b> NUMBER - specify number of 3' perfect matches (default 0)</p>
<p><b>-min</b>, <b>--minfreq</b> NUMBER - minimum frequency of the printed words (default 0)</p>
<p><b>-max</b>, <b>--maxfreq</b> NUMBER - maximum frequency of the printed words (default MAX_UINT)</p>
<p><b>-all</b> - in case of mismatches prints all found words</p>
<p><b>-D</b> - increase debug level</p> <h2>EXAMPLES</h2><p> You could find some usage examples in /usr/share/doc/genometester/README.GenomeTester4.md</p> <h2>SEE ALSO</h2><p> <b>glistmaker</b>(1), <b>glistcompare</b>(1), <b>gmer_caller</b>(1), <b>gmer_counter</b>(1)</p>
