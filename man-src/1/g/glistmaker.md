---
title: "glistmaker(1)"
name: "glistmaker"
section: "1"
letter: "g"
url: "/docs/linux/man/1-glistmaker/"
description: "glistmaker – generate a list of all unique k-mers in input file with their frequencies"
---

<p>glistmaker – generate a list of all unique k-mers in input file with their frequencies</p> <h2>SYNOPSIS</h2>
<pre><code>glistmaker &lt;INPUTFILES&gt; [OPTIONS]</code></pre><h2>OPTIONS</h2>
<p><b>-v</b>, <b>--version</b> - print version information and exit</p>
<p><b>-h</b>, <b>--help</b> - print this usage screen and exit</p>
<p><b>-w</b>, <b>--wordlength</b> NUMBER - specify index wordsize (1-32) (default 16)</p>
<p><b>-c</b>, <b>--cutoff</b> NUMBER - specify frequency cut-off (default 1)</p>
<p><b>-o</b>, <b>--outputname</b> STRING - specify output name (default &quot;out&quot;)</p>
<p><b>--num_threads</b> - number of threads the program is run on (default MIN(8, num_input_files))</p>
<p><b>--max_tables</b> - maximum number of temporary tables (default MAX(num_threads, 2))</p>
<p><b>--table_size</b> - maximum size of the temporary table (default 500000000)</p>
<p><b>-D</b> - increase debug level</p> <h2>EXAMPLES</h2><p> You could find some usage examples in /usr/share/doc/genometester/README.GenomeTester4.md</p> <h2>SEE ALSO</h2><p> <b>glistquery</b>(1), <b>glistcompare</b>(1), <b>gmer_caller</b>(1), <b>gmer_counter</b>(1)</p>
