---
title: "reset-trace-bpfcc(8)"
name: "reset-trace-bpfcc"
section: "8"
letter: "r"
url: "/docs/linux/man/8-reset-trace-bpfcc/"
description: "reset-trace – reset the state of tracing."
---

<p>reset-trace – reset the state of tracing.</p> <h2>SYNOPSIS</h2>
<pre><code>reset-trace [-F] [-h] [-q] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>You will probably never need this tool. If you kill -9 a bcc tool (plus other signals, like SIGTERM), or if a bcc tool crashes, then kernel tracing can be left in a semi-enabled state. It's not as bad as it sounds: there may just be overhead for writing to ring buffers that are never read. This tool can be used to clean up the tracing state, and reset and disable active tracing.</p>
<p>Make sure no other tracing sessions are active. This tool might stop them from functioning (perhaps ungracefully).</p>
<p>This specifically clears the state in at least the following files in /sys/kernel/debug/tracing: kprobe_events, uprobe_events, trace_pipe. Other tracing facilities (ftrace) are checked, and if not in an expected state, a note is printed. All tracing files can be reset with -F for force, but this will interfere with any other running tracing sessions (eg, ftrace).</p> <h2>REQUIREMENTS</h2>
<p>/sys/kernel/debug mounted as debugfs</p> <h2>OPTIONS</h2>
<dl> 
<dt>-F</dt> 
<dd>Force. Will reset all tracing facilities, including those not used by bcc (ftrace). You shouldn't need to use this.</dd> 
<dt>-h</dt> 
<dd>USAGE message.</dd> 
<dt>-q</dt> 
<dd>Quiet. No output while working.</dd> 
<dt>-v</dt> 
<dd>Verbose: print what it is doing.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Reset the state of tracing:</dt> 
<dd># <b>reset-trace</b></dd> 
<dt>Verbose:</dt> 
<dd># <b>reset-trace -v</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p>
