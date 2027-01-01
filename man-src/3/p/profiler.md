---
title: "profiler(3)"
name: "profiler"
section: "3"
letter: "p"
url: "/docs/linux/man/3-profiler/"
description: "profiler – Tcl source code profiler"
---

<p>profiler – Tcl source code profiler</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require profiler ?0.7?</p><p>::profiler::init</p><p>::profiler::dump pattern</p><p>::profiler::print ?pattern?</p><p>::profiler::reset ?pattern?</p><p>::profiler::suspend ?pattern?</p><p>::profiler::resume ?pattern?</p><p>::profiler::new-disabled</p><p>::profiler::new-enabled</p><p>::profiler::sortFunctions key</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>profiler</b> package provides a simple Tcl source code profiler. It is a function-level profiler; that is, it collects only function-level information, not the more detailed line-level information. It operates by redefining the Tcl <b>proc</b> command. Profiling is initiated via the <b>::profiler::init</b> command.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::profiler::init</b></dt> 
<dd>Initiate profiling. All procedures created after this command is called will be profiled. To profile an entire application, this command must be called before any other commands.</dd> 
<dt><b>::profiler::dump</b> <i>pattern</i></dt> 
<dd>Dump profiling information for the all functions matching <i>pattern</i>. If no pattern is specified, information for all functions will be returned. The result is a list of key/value pairs that maps function names to information about that function. The information about each function is in turn a list of key/value pairs. The keys used and their values are:</dd>
</dl> <dl> 
<dt><b>totalCalls</b></dt> 
<dd>The total number of times <i>functionName</i> was called.</dd> 
<dt><b>callerDist</b></dt> 
<dd>A list of key/value pairs mapping each calling function that called <i>functionName</i> to the number of times it called <i>functionName</i>.</dd> 
<dt><b>compileTime</b></dt> 
<dd>The runtime, in clock clicks, of <i>functionName</i> the first time that it was called.</dd> 
<dt><b>totalRuntime</b></dt> 
<dd>The sum of the runtimes of all calls of <i>functionName</i>.</dd> 
<dt><b>averageRuntime</b></dt> 
<dd>Average runtime of <i>functionName</i>.</dd> 
<dt><b>descendantTime</b></dt> 
<dd>Sum of the time spent in descendants of <i>functionName</i>.</dd> 
<dt><b>averageDescendantTime</b></dt> 
<dd>Average time spent in descendants of <i>functionName</i>.</dd>
</dl> <dl> 
<dt><b>::profiler::print</b> ?<i>pattern</i>?</dt> 
<dd>Print profiling information for all functions matching <i>pattern</i>. If no pattern is specified, information about all functions will be displayed. The return result is a human readable display of the profiling information.</dd> 
<dt><b>::profiler::reset</b> ?<i>pattern</i>?</dt> 
<dd>Reset profiling information for all functions matching <i>pattern</i>. If no pattern is specified, information will be reset for all functions.</dd> 
<dt><b>::profiler::suspend</b> ?<i>pattern</i>?</dt> 
<dd>Suspend profiling for all functions matching <i>pattern</i>. If no pattern is specified, profiling will be suspended for all functions. It stops gathering profiling information after this command is issued. However, it does not erase any profiling information that has been gathered previously. Use resume command to re-enable profiling.</dd> 
<dt><b>::profiler::resume</b> ?<i>pattern</i>?</dt> 
<dd>Resume profiling for all functions matching <i>pattern</i>. If no pattern is specified, profiling will be resumed for all functions. This command should be invoked after suspending the profiler in the code.</dd> 
<dt><b>::profiler::new-disabled</b></dt> 
<dd>Change the initial profiling state for new procedures. Invoking this command disables profiling for all procedures created after this command until <b>new-enabled</b> is invoked. Activate profiling of specific procedures via <b>resume</b>.</dd> 
<dt><b>::profiler::new-enabled</b></dt> 
<dd>Change the initial profiling state for new procedures. Invoking this command enables profiling for all procedures created after this command until <b>new-disabled</b> is invoked. Prevent profiling of specific procedures via <b>suspend</b>.</dd> 
<dt><b>::profiler::sortFunctions</b> <i>key</i></dt> 
<dd>Return a list of functions sorted by a particular profiling statistic. Supported values for <i>key</i> are: <b>calls</b>, <b>exclusiveTime</b>, <b>compileTime</b>, <b>nonCompileTime</b>, <b>totalRuntime</b>, <b>avgExclusiveTime</b>, and <b>avgRuntime</b>. The return result is a list of lists, where each sublist consists of a function name and the value of <i>key</i> for that function.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>profiler</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>performance, profile, speed</p> <h2>CATEGORY</h2>
<p>Programming tools</p>
