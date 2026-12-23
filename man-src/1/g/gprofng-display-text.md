---
title: "gprofng-display-text(1)"
name: "gprofng-display-text"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gprofng-display-text/"
description: "gprofng-display-text – Display the performance data in plain text format"
---

<p>gprofng-display-text – Display the performance data in plain text format</p> <h2>SYNOPSIS</h2>
<pre><code>gprofng display text [option(s)] [commands]
    [-script script-file] experiment(s)</code></pre><h2>DESCRIPTION</h2>
<p>Print a plain text version of the various displays supported by gprofng.</p>
<p>The input consists of one or more experiment directories. Through commands, the user controls the output.</p>
<p>There is a rich set of commands to control the display of the data. The <b>NOTES</b> section lists the most common ones. The gprofng user guide lists all the commands supported.</p>
<p>Commands specified on the command line need to be prepended with the dash ('-') symbol.</p>
<p>In this example, a function overview will be shown, followed by the source code listing of function <b>my-func</b>, annotated with the performance metrics that have been recorded during the data collection and stored in experiment directory <b>my-exp.er</b>:</p>

<pre>        $ gprofng display text -functions -source my-func my-exp.er
</pre>
<p>Instead of, or in addition to, specifying these commands on the command line, commands may also be included in a file called the <i>script-file</i>.</p>
<p>Note that the commands are processed and interpreted from left to right, <i>so the order matters</i>.</p>
<p>If this tool is invoked without options, commands, or a script file, it starts in interpreter mode. The user can then issue the commands interactively. The session is terminated with the <b>exit</b> command in the interpreter.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--version</b></dt> 
<dd>Print the version number and exit.</dd> 
<dt><b>--help</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-script</b> <i>script-file</i></dt> 
<dd>Execute the commands stored in the script file. This feature may be combined with commands specified at the command line.</dd>
</dl> <h2>NOTES</h2>
<p>Many commands are supported. Below, the more common ones are listed in mostly alphabetical order, because sometimes it is more logical to swap the order of two entries.</p>
<p>There are many more commands. These are documented in the user guide.</p>
<dl> 
<dt>&quot;callers-callees&quot;</dt> 
<dd>In a callers-callees panel, it is shown which function(s) call the target function (the <i>callers</i>) and what functions it is calling (the <i>callees</i>). This command prints the callers-callees panel for each of the functions, in the order specified by the function sort metric.</dd> 
<dt>&quot;calltree&quot;</dt> 
<dd>Display the dynamic call graph from the experiment, showing the hierarchical metrics at each level.</dd> 
<dt>&quot;compare {on | off | delta | ratio}&quot;</dt> 
<dd>By default, the results for multiple experiments are aggregated. This command changes this to enable the comparison of experiments for certain views (e.g. the function view). The first experiment specified is defined to be the reference. The following options are supported:</dd>
</dl> <dl> 
<dt>&quot;on&quot;</dt> 
<dd>For each experiment specified on the command line, print the values for the metrics that have been activated for the experiment.</dd> 
<dt>&quot;off&quot;</dt> 
<dd>Disable the comparison of experiments. This is the default.</dd> 
<dt>&quot;delta&quot;</dt> 
<dd>Print the values for the reference experiment. The results for the other experiments are shown as a delta relative to the reference (current-reference).</dd> 
<dt>&quot;ratio&quot;</dt> 
<dd>Print the values for the reference experiment. The results for the other experiments are shown as a ratio relative to the reference (current/reference).</dd>
</dl> 
<dl> 
<dt>&quot;disasm <i>function-name</i>&quot;</dt> 
<dd>List the source code and instructions for the function specified. The instructions are annotated with the metrics used.</dd> 
<dt>&quot;fsingle <i>function-name</i> [<b>n</b>]&quot;</dt> 
<dd>Write a summary panel for the specified function. The optional parameter <i>n</i> is needed for those cases where several functions have the same name.</dd> 
<dt>&quot;fsummary&quot;</dt> 
<dd>Write a summary panel for each function in the function list.</dd> 
<dt>&quot;functions&quot;</dt> 
<dd>Display a list of all functions executed. For each function the used metrics (e.g. the CPU time) are shown.</dd> 
<dt>&quot;header&quot;</dt> 
<dd>Shows several operational characteristics of the experiment(s) specified on the command line.</dd> 
<dt>&quot;limit <i>n</i>&quot;</dt> 
<dd>Limit the output to <i>n</i> lines.</dd> 
<dt>&quot;lines&quot;</dt> 
<dd>Write a list of source lines and their metrics, ordered by the current sort metric.</dd> 
<dt>&quot;metric_list&quot;</dt> 
<dd>Display the currently selected metrics in the function view and a list of all the metrics available for the target experiment(s).</dd> 
<dt>&quot;metrics <i>metric-spec</i>&quot;</dt> 
<dd>Define the metrics to be displayed in the function and callers-callees overviews. <p>The <i>metric-spec</i> can either be the keyword <b>default</b> to restore the default metrics selection, or a colon separated list with metrics.</p> <p>A special metric is &quot;hwc&quot;. It automatically expands to the active set of hardware event counters used in the experiment(s).</p> <p>If both instructions and clock cycles have been measured, the &quot;CPI&quot; and &quot;IPC&quot; metrics can be used to see the Clockcycles Per Instruction and Instructions Per Clockcyle values, respectively.</p> <p>The gprofng user guide has more details how to define metrics.</p> </dd> 
<dt>&quot;name {short | long | mangled}[:{soname | nosoname}]&quot;</dt> 
<dd>Specify whether to use the short, long, or mangled form of function names. Optionally, the load object that the function is part of can be included in the output by adding the <i>soname</i> keyword. It can also be ommitted (<i>nosoname</i>), which is the default. <p>Whether there is an actual difference between these types of names depends on the language.</p> <p>Note that there should be no (white)space to the left and right of the colon (<b>:</b>).</p> <p>This option should not be confused with the keyword <b>name</b> in a metric definition, which is used to specify that the names of functions should be shown in the function overview.</p> </dd> 
<dt>&quot;overview&quot;</dt> 
<dd>Shows a summary of the recorded performance data for the experiment(s) specified on the command line.</dd> 
<dt>&quot;pcs&quot;</dt> 
<dd>Write a list of program counters (PCs) and their metrics, ordered by the current sort metric.</dd> 
<dt>&quot;sort <i>metric-spec</i>&quot;</dt> 
<dd>Sort the function list on the <i>metric-spec</i> given. <p>@IndexSubentry{Sort, Reverse order} The data can be sorted in reverse order by prepending the metric definition with a minus (<b>-</b>) sign.</p> <p>For example <b>sort -e.totalcpu</b>.</p> <p>@IndexSubentry{Sort, Reset to default} A default metric for the sort operation has been defined and since this is a persistent command, this default can be restored with &quot;default&quot; as the key (<b>sort default</b>).</p> </dd> 
<dt>&quot;source <i>function-name</i>&quot;</dt> 
<dd>List the source code for the function specified, annotated with the metrics used.</dd> 
<dt>&quot;viewmode {user | expert | machine}&quot;</dt> 
<dd>This command is only relevant for Java programs. For all other languages supported, the viewmode setting has no effect. <p>The following options are supported:</p> </dd>
</dl> <dl> 
<dt>&quot;user&quot;</dt> 
<dd>Show the Java call stacks for Java threads, but do not show housekeeping threads. The function view includes a function called <b>&lt;JVM-System&gt;</b>. This represents the aggregated time from non-Java threads. In case the JVM software does not report a Java call stack, time is reported against the function <b>&lt;no Java callstack recorded&gt;</b>.</dd> 
<dt>&quot;expert&quot;</dt> 
<dd>Show the Java call stacks for Java threads when the user Java code is executed, and machine call stacks when JVM code is executed, or when the JVM software does not report a Java call stack. Show the machine call stacks for housekeeping threads.</dd> 
<dt>&quot;machine&quot;</dt> 
<dd>Show the actual native call stacks for all threads. This is the view mode for C, C++, and Fortran.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gprofng/">gprofng</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-archive/">gprofng-archive</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-collect-app/">gprofng-collect-app</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-html/">gprofng-display-html</a></b>(1), <b><a href="/docs/linux/man/1-gprofng-display-src/">gprofng-display-src</a></b>(1)</p>
<p>The user guide for gprofng is maintained as a Texinfo manual. If the <b>info</b> and <b>gprofng</b> programs are correctly installed, the command <b>info gprofng</b> should give access to this document.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2022-2026 Free Software Foundation, Inc.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the section entitled &quot;GNU Free Documentation License&quot;.</p>
