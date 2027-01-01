---
title: "bench_wtext(3)"
name: "bench_wtext"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bench_wtext/"
description: "bench::out::text – bench::out::text – Formatting benchmark results as human readable text"
---

<p>bench::out::text – bench::out::text - Formatting benchmark results as human readable text</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require bench::out::text ?0.1.3?</p><p>::bench::out::text bench_result</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides commands for fomatting of benchmark results into human readable text.</p>
<p>A reader interested in the generation or processing of such results should go and read <i>bench - Processing benchmark suites</i> instead.</p>
<p>If the bench language itself is the actual interest please start with the <i>bench language introduction</i> and then proceed from there to the formal <i>bench language specification</i>.</p> <h2>PUBLIC API</h2>
<dl> 
<dt><b>::bench::out::text</b> <i>bench_result</i></dt> 
<dd>This command formats the specified benchmark result for output to a file, socket, etc. This specific command generates human readable text. <p>For other formatting styles see the packages <b>bench</b> and <b>bench::out::csv</b> which provide commands to format benchmark results in raw form, or as importable CSV data, respectively.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bench</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>bench, bench::out::csv</p> <h2>KEYWORDS</h2>
<p>benchmark, formatting, human readable, performance, testing, text</p> <h2>CATEGORY</h2>
<p>Benchmark tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
