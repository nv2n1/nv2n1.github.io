---
title: "bench_lang_spec(3)"
name: "bench_lang_spec"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bench_lang_spec/"
description: "bench_lang_spec – bench language specification"
---

<p>bench_lang_spec – bench language specification</p> <h2>SYNOPSIS</h2>
<p>bench_rm path...</p><p>bench_tmpfile</p><p>bench options...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This document specifies both names and syntax of all the commands which together are the bench language, version 1. As this document is intended to be a reference the commands are listed in alphabetical order, and the descriptions are relatively short. A beginner should read the more informally written <i>bench language introduction</i> first.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>bench_rm</b> <i>path</i>...</dt> 
<dd>This command silently removes the files specified as its arguments and then returns the empty string as its result. The command is <i>trusted</i>, there is no checking if the specified files are outside of whatever restricted area the benchmarks are run in.</dd> 
<dt><b>bench_tmpfile</b></dt> 
<dd>This command returns the path to a bench specific unique temporary file. The uniqueness means that multiple calls will return different paths. While the path may exist from previous runs, the command itself does <i>not</i> create aynthing. <p>The base location of the temporary files is platform dependent:</p> </dd>
</dl> <dl> 
<dt>Unix, and indeterminate platform</dt> 
<dd>&quot;<i>/tmp</i>&quot;</dd> 
<dt>Windows</dt> 
<dd><b>$TEMP</b></dd> 
<dt>Anything else</dt> 
<dd>The current working directory.</dd>
</dl> 
<dl> 
<dt><b>bench</b> <i>options</i>...</dt> 
<dd>This command declares a single benchmark. Its result is the empty string. All parts of the benchmark are declared via options, and their values. The options can occur in any order. The accepted options are:</dd>
</dl> <dl> 
<dt><b>-body</b> script</dt> 
<dd>The argument of this option declares the body of the benchmark, the Tcl script whose performance we wish to measure. This option, and <b>-desc</b>, are the two required parts of each benchmark.</dd> 
<dt><b>-desc</b> msg</dt> 
<dd>The argument of this option declares the name of the benchmark. It has to be unique, or timing data from different benchmarks will be mixed together. <p><i>Beware!</i> This requirement is not checked when benchmarks are executed, and the system will silently produce bogus data. This option, and <b>-body</b>, are the two required parts of each benchmark.</p> </dd> 
<dt><b>-ipost</b> script</dt> 
<dd>The argument of this option declares a script which is run immediately <i>after</i> each iteration of the body. Its responsibility is to release resources created by the body, or <b>-ipre</b>-bodym which we do not wish to live into the next iteration.</dd> 
<dt><b>-ipre</b> script</dt> 
<dd>The argument of this option declares a script which is run immediately <i>before</i> each iteration of the body. Its responsibility is to create the state of the system expected by the body so that we measure the right thing.</dd> 
<dt><b>-iterations</b> num</dt> 
<dd>The argument of this option declares the maximum number of times to run the <b>-body</b> of the benchmark. During execution this and the global maximum number of iterations are compared and the smaller of the two values is used. <p>This option should be used only for benchmarks which are expected or known to take a long time per run. I.e. reduce the number of times they are run to keep the overall time for the execution of the whole benchmark within manageable limits.</p> </dd> 
<dt><b>-post</b> script</dt> 
<dd>The argument of this option declares a script which is run <i>after</i> all iterations of the body have been run. Its responsibility is to release resources created by the body, or <b>-pre</b>-body.</dd> 
<dt><b>-pre</b> script</dt> 
<dd>The argument of this option declares a script which is run <i>before</i> any of the iterations of the body are run. Its responsibility is to create whatever resources are needed by the body to run without failing.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>bench</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>bench_intro, bench_lang_intro</p> <h2>KEYWORDS</h2>
<p>bench language, benchmark, performance, specification, testing</p> <h2>CATEGORY</h2>
<p>Benchmark tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
