---
title: "heaptrack(1)"
name: "heaptrack"
section: "1"
letter: "h"
url: "/docs/linux/man/1-heaptrack/"
description: "heaptrack – heap memory profiler for linux, command line utility"
---

<p>heaptrack – heap memory profiler for linux, command line utility</p> <h2>SYNOPSIS</h2>
<pre><code>heaptrack [--debug|-d] DEBUGGEE [ARGUMENT]...
heaptrack [--debug|-d] -p PID</code></pre><h2>DESCRIPTION</h2>
<p>A heap memory usage profiler. It uses LD_PRELOAD to track all calls to the core memory allocation functions and logs these occurrances. Additionally, backtraces are obtained and logged. Combined this can give interesting answers to questions such as:</p>
<dl> 
 
<dd>* How much heap memory is my application using? * Where is heap memory being allocated, and how often? * How much space are heap individual allocations requesting?</dd>
</dl>
<p>To evaluate the generated heaptrack data, use heaptrack_print or heaptrack_gui.</p> <h3>Mandatory arguments to heaptrack:</h3>
<dl> 
<dt>DEBUGGEE</dt> 
<dd>The name or path to the application that should be run with heaptrack analyzation enabled.</dd>
</dl> <h3>Alternatively, to attach to a running process:</h3>
<dl> 
<dt><b>-p</b>, <b>--pid</b> PID</dt> 
<dd>The process ID of a running process into which heaptrack will be injected. This only works with applications that already link against libdl.</dd>
</dl> <h3>Optional arguments to heaptrack:</h3>
<dl> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Run the debuggee in GDB and heaptrack.</dd> 
<dt>ARGUMENT</dt> 
<dd>Any number of arguments that will be passed verbatim to the debuggee.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Displays version information.</dd>
</dl> <h2>SEE ALSO</h2>
<p>The full documentation for <b>heaptrack</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>heaptrack</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info heaptrack</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
