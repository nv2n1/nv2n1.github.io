---
title: "reset-ftrace-perf(8)"
name: "reset-ftrace-perf"
section: "8"
letter: "r"
url: "/docs/linux/man/8-reset-ftrace-perf/"
description: "reset-ftrace – reset state of ftrace, disabling all tracing. Written for Linux ftrace."
---

<p>reset-ftrace – reset state of ftrace, disabling all tracing. Written for Linux ftrace.</p> <h2>SYNOPSIS</h2>
<pre><code>reset-ftrace [-fhq]</code></pre><h2>DESCRIPTION</h2>
<p>This resets the state of various ftrace files, and shows the before and after state.</p>
<p>This may only be of use to ftrace hackers who, in the process of developing ftrace software, often get the subsystem into a partially active state, and would like a quick way to reset state. Check the end of this script for the actually files reset, and add more if you need.</p>
<p>WARNING: Only use this if and when you are sure that there are no other active ftrace sessions on your system, as otherwise it will kill them.</p> <h2>REQUIREMENTS</h2>
<p>FTRACE CONFIG.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-f</dt> 
<dd>Force. If the ftrace lock file exists (/var/tmp/.ftrace-lock), delete it.</dd> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-q</dt> 
<dd>Quiet. Run, but don't print any output.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Reset various ftrace files:</dt> 
<dd># <b>reset-ftrace</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perf/">perf</a>(1)</p>
