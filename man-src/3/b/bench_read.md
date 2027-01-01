---
title: "bench_read(3)"
name: "bench_read"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bench_read/"
description: "bench::in – bench::in – Reading benchmark results"
---

<p>bench::in – bench::in - Reading benchmark results</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require csv</p><p>package require bench::in ?0.2?</p><p>::bench::in::read file</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a command for reading benchmark results from files, sockets, etc.</p>
<p>A reader interested in the creation, processing or writing of such results should go and read <i>bench - Processing benchmark suites</i> instead.</p>
<p>If the bench language itself is the actual interest please start with the <i>bench language introduction</i> and then proceed from there to the formal <i>bench language specification</i>.</p> <h2>PUBLIC API</h2>
<dl> 
<dt><b>::bench::in::read</b> <i>file</i></dt> 
<dd>This command reads a benchmark result from the specified <i>file</i> and returns it as its result. The command understands the three formats created by the commands</dd>
</dl> <dl> 
<dt><b>bench::out::raw</b></dt> 
<dd>Provided by package <b>bench</b>.</dd> 
<dt><b>bench::out::csv</b></dt> 
<dd>Provided by package <b>bench::out::csv</b>.</dd> 
<dt><b>bench::out::text</b></dt> 
<dd>Provided by package <b>bench::out::text</b>.</dd>
</dl> <p>and automatically detects which format is used by the input file.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bench</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>bench, bench::out::csv, bench::out::text, bench_intro</p> <h2>KEYWORDS</h2>
<p>benchmark, csv, formatting, human readable, parsing, performance, reading, testing, text</p> <h2>CATEGORY</h2>
<p>Benchmark tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
