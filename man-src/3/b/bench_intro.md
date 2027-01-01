---
title: "bench_intro(3)"
name: "bench_intro"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bench_intro/"
description: "bench_intro – bench introduction"
---

<p>bench_intro – bench introduction</p> <h2>DESCRIPTION</h2>
<p>The <i>bench</i> (short for <i>benchmark tools</i>), is a set of related, yet different, entities which are working together for the easy creation and execution of performance test suites, also known as benchmarks. These are</p>
<dl> 
<dt>[1]</dt> 
<dd>A tcl based language for the declaration of test cases. A test case is represented by a tcl command declaring the various parts needed to execute it, like setup, cleanup, the commands to test, etc.</dd> 
<dt>[2]</dt> 
<dd>A package providing the ability to execute test cases written in that language.</dd>
</dl>
<p>Which of the more detailed documents are relevant to the reader of this introduction depends on their role in the benchmarking process.</p>
<dl> 
<dt>[1]</dt> 
<dd>A <i>writer</i> of benchmarks has to understand the bench language itself. A beginner to bench should read the more informally written <i>bench language introduction</i> first. Having digested this the formal <i>bench language specification</i> should become understandable. A writer experienced with bench may only need this last document from time to time, to refresh her memory.</dd> 
<dt>[2]</dt> 
<dd>A <i>user</i> of benchmark suites written in the <i>bench</i> language has to know which tools are available for use. At the bottom level sits the package <b>bench</b>, providing the basic facilities to read and execute files containing benchmarks written in the bench language, and to manipulate benchmark results.</dd>
</dl> <h2>HISTORICAL NOTES</h2>
<p>This module and package have been derived from Jeff Hobbs' <b>tclbench</b> application for the benchmarking of the Tcl core and its ancestor &quot;<i>runbench.tcl</i>&quot;.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bench</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>bench, bench_lang_faq, bench_lang_intro, bench_lang_spec</p> <h2>KEYWORDS</h2>
<p>bench language, benchmark, performance, testing</p> <h2>CATEGORY</h2>
<p>Benchmark tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
