---
title: "glistcompare(1)"
name: "glistcompare"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glistcompare/"
description: "glistcompare – generate union, intersection or difference of k-mers from two list files"
---

<p>glistcompare – generate union, intersection or difference of k-mers from two list files</p> <h2>SYNOPSIS</h2>
<pre><code>glistcompare &lt;INPUTLIST1&gt; &lt;INPUTLIST2&gt; [OPTIONS]</code></pre><h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b> - print version information and exit</p>
<p><b>-h</b>, <b>--help</b> - print this usage screen and exit</p>
<p><b>-u</b>, <b>--union</b> - union of input lists</p>
<p><b>-i</b>, <b>--intersection</b> - intersection of input lists</p>
<p><b>-d</b>, <b>--difference</b> - difference of input lists</p>
<p><b>-dd</b>, <b>--double_difference</b> - double difference of input lists</p>
<p><b>-du</b>, <b>--diff_union</b> - subtract first list from the second and finds difference</p>
<dl> 
<dt><b>-mm</b>, <b>--mismatch</b></dt> 
<dd>NUMBER - specify number of mismatches (default 0, can be used with <b>-diff</b> and <b>-ddiff</b>)</dd>
</dl>
<p><b>-c</b>, <b>--cutoff</b> NUMBER - specify frequency cut-off (default 1)</p>
<p><b>-o</b>, <b>--outputname</b> STRING - specify output name (default &quot;out&quot;)</p>
<dl> 
<dt><b>-r</b>, <b>--rule</b> STRING - specify rule how final frequencies are calculated (default, add, subtract, min, max, first, second, 1, 2)</dt> 
<dd>NOTE: rules min, subtract, first and second can only be used with finding the intersection.</dd>
</dl>
<p><b>-ss</b> <b>--subset</b> METHOD SIZE - make subset with given method (rand_unique)</p>
<p><b>--count_only</b> - output count of k-mers instead of k-mers themself</p>
<p><b>--disable_scouts</b> - disable list read-ahead in background thread</p>
<p><b>-D</b> - increase debug level</p> <h2>EXAMPLES</h2><p> You could find some usage examples in /usr/share/doc/genometester/README.GenomeTester4.md</p> <h2>SEE ALSO</h2><p> <b>glistquery</b>(1), <b>glistmaker</b>(1), <b>gmer_caller</b>(1), <b>gmer_counter</b>(1)</p>
