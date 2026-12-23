---
title: "gprofng-display-gmon(1)"
name: "gprofng-display-gmon"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng-display-gmon/"
description: "gprofng-display-gmon – Convert a gmon profile data to a gprofng experiment"
---

<p>gprofng-display-gmon – Convert a gmon profile data to a gprofng experiment</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng display gmon [option(s)] [target
    [gmon-file]]</code></pre><h2>DESCRIPTION</h2>
<p>Reads the <i>gmon.out</i> file and the profiled executable. With the executable, we can reconstruct information about the profiled symbols and the memory map layout. The <i>gmon.out</i> file provides details about the execution duration for each symbol, as well as data used to build the call graph. The profile data is taken from the call graph profile file (<i>gmon.out</i> default) which is created by programs that are compiled with profile arches (i.e., the <b>-pg</b> option of &quot;cc&quot;).</p>
<p>For example, this command converts the profile data (<i>gmon.out</i>) for an executable called <b>a.out</b> and stores the data collected in an experiment directory with the name <b>example.er</b>.</p>

<pre>        $ gprofng display gmon -o example.er ./a.out gmon.out
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-o</b> <i>&lt;exp_name&gt;</i></dt> 
<dd>Specify the name for the experiment directory. The name has to end with <b>.er</b> and may contain an absolute path (e.g. <i>/tmp/experiment.er</i>). An existing experiment with the same name will not be overwritten.</dd> 
<dt><b>-O</b> <i>&lt;exp_name&gt;</i></dt> 
<dd>This is the same as the <b>-o</b> option, but unlike this option, silently overwrites an existing experiment directory with the same name.</dd>
</dl> <h2>NOTES</h2>
<p>Any executable in the ELF (Executable and Linkable Format) object format can be used for profiling with gprofng. If <i>target</i> is missing, the default executable name is <i>a.out</i>. If <i>gmon-file</i> is missing, the default profile data file name is <i>gmon.out</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng/">gprofng</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-archive/">gprofng-archive</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-html/">gprofng-display-html</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-src/">gprofng-display-src</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-text/">gprofng-display-text</a></b>(1)</p>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2025-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
