---
title: "rr(1)"
name: "rr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rr/"
description: "rr – record and replay application execution"
---

<p>rr – record and replay application execution</p> <h2>SYNOPSIS</h2>
<pre><code>rr dump [&lt;options&gt;] [&lt;trace-dir&gt;] [&lt;event-specs&gt;]
rr gdbinit
rr help [&lt;command&gt;]
rr ps [&lt;trace-dir&gt;]
rr record [&lt;options&gt;] &lt;executable&gt; [&lt;exe-args&gt;]
rr replay [&lt;options&gt;] [&lt;trace-dir&gt;]</code></pre><h2>DESCRIPTION</h2> <h3>Common options</h3>
<dl> 
<dt><b>-A</b> &lt;<b><i>name</i></b>&gt;, <b>--microarch=</b>&lt;<b><i>name</i></b>&gt;</dt> 
<dd>force <b>rr</b> to assume it's running on a CPU with microarch <i>name</i> even if runtime detection says otherwise. <i>name</i> should be a string like `Ivy Bridge'.</dd> 
<dt><b>-C</b> {<b>on-syscalls</b>,<b>on-all-events</b>,&lt;<b><i>from-time</i></b>&gt;}, <b>--checksum=</b>{<b>on-syscalls</b>,<b>on-all-events</b>,&lt;<b><i>from-time</i></b>&gt;}</dt> 
<dd>compute and store (during recording) or read and verify (during replay) checksums of each of a tracee's memory mappings either at the end of all syscalls (<b>on-syscalls</b>), at all events (<b>on-all-events</b>), or starting from a global timepoint <i>from-time</i>.</dd> 
<dt><b>-D</b> {&lt;<b><i>syscall-num</i></b>,<b>-</b>&lt;<b><i>signal-num</i></b>&gt;}, <b>--dump-on=</b>{&lt;<b><i>syscall-num</i></b>,<b>-</b>&lt;<b><i>signal-num</i></b>&gt;}</dt> 
<dd>dump memory at <i>syscall</i> or <i>signal</i> to the file <i>tid</i><b>.</b><i>time</i><b>_</b><i>{</i><b>rec</b><i>,</i><b>rep</b><i>}</i> in <i>trace-dir</i>; <b>_rec</b> for dumps during recording, <b>_rep</b> for dumps during replay.</dd> 
<dt><b>-F</b>, <b>--force-things</b></dt> 
<dd>force <b>rr</b> to do some things that don't seem like good ideas, such as launching an interactive emergency debugger if <b>stderr</b> isn't a tty.</dd> 
<dt><b>-K</b>, <b>--check-cached-mmaps</b></dt> 
<dd>verify that cached task mmaps match <b>/proc/maps</b>.</dd> 
<dt><b>-E</b>, <b>--fatal-errors</b></dt> 
<dd>any warning or error that is printed is treated as fatal.</dd> 
<dt><b>-M</b>, <b>--mark-stdio</b></dt> 
<dd>mark <b>stdio</b> writes with <b>[rr &lt;</b><i>pid</i><b>&gt; &lt;</b><i>ev</i><b>&gt;]</b><i> where</i> <i></i><i>ev</i><i> is the global trace time at which the write occurs and</i> <i></i><i>pid</i><i> is the pid of the process it occurs in.</i></dd> 
<dt><b>-N</b>, <b>--version</b></dt> 
<dd>print the version number and exit.</dd> 
<dt><b>-S</b>, <b>--suppress-environment-warnings</b></dt> 
<dd>suppress warnings about issues in the environment that <b>rr</b> has no control over.</dd> 
<dt><b>-T</b> &lt;<b><i>time</i></b>&gt;, <b>--dump-at=</b>&lt;<b><i>time</i></b>&gt;</dt> 
<dd>dump memory at global timepoint <i>time</i></dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>log messages that may not be urgently critical to the user</dd> 
<dt><b>-W</b> &lt;<b><i>num-secs</i></b>&gt;, <b>--wait-secs=</b>&lt;<b><i>num-secs</i></b>&gt;</dt> 
<dd>wait <i>num-secs</i> seconds just after startup, before initiating recording or replaying.</dd>
</dl> <h3>Syntax for `record'</h3>
<dl> 
 
<dd><b>rr record</b> [&lt;<i>options</i>&gt;] &lt;<i>executable</i>&gt; [&lt;<i>exe-args</i>&gt;]</dd>
</dl>
<dl> 
<dt><b>-b</b>, <b>--force-syscall-buffer</b></dt> 
<dd>force the systall buffer preload library to be used, even if that's probably a bad idea</dd> 
<dt><b>-c</b> &lt;<i>num</i>&gt;, <b>--num-cpu-ticks=</b>&lt;<i>num</i>&gt;</dt> 
<dd>maximum number of `CPU ticks' (currently retired conditional branches) to allow a task to run before interrupting it</dd> 
<dt><b>-e</b> &lt;<i>num</i>&gt;, <b>--num-events=</b>&lt;<i>num</i>&gt;</dt> 
<dd>maximum number of events (syscall enter/exit, signal, CPU interrupt, ...) to allow a task before descheduling it</dd> 
<dt><b>-i</b> &lt;<i>signal</i>&gt;, <b>--ignore-signal=</b>&lt;<i>signal</i>&gt;</dt> 
<dd>block <i>signal</i> from being delivered to tracees; probably only useful for unit tests</dd> 
<dt><b>-n</b>, <b>--no-syscall-buffer</b></dt> 
<dd>disable the syscall buffer preload library even if it would otherwise be used</dd> 
<dt><b>-u</b>, <b>--cpu-unbound</b></dt> 
<dd>allow tracees to run on any virtual CPU (default is to bind to CPU 0); this option can cause replay divergence: use with caution</dd> 
<dt><b>-v</b> &lt;<i>name&gt;</i><b><i>=</i></b><i>&lt;</i><i>value</i><i>&gt;, </i><b><i>--env=</i></b><i>&lt;</i><i>name&gt;</i><b><i>=</i></b><i>&lt;</i><i>value</i><i>&gt;</i></dt> 
<dd>value to add to the environment of the tracee; there can be any number of these</dd>
</dl> <h3>Syntax for `replay'</h3>
<dl> 
 
<dd><b>rr replay</b> [&lt;<i>options</i>&gt;] [&lt;<i>trace-dir</i>&gt;]</dd>
</dl>
<dl> 
<dt><b>-a</b>, <b>--autopilot</b></dt> 
<dd>replay without debug server</dd> 
<dt><b>-d</b> &lt;<i>command</i>&gt;, <b>--debugger=</b>&lt;<i>command</i>&gt;</dt> 
<dd>use <i>command</i> as the <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) command</dd> 
<dt><b>-f</b> &lt;<i>pid</i>&gt;, <b>--onfork=</b>&lt;<i>pid</i>&gt;</dt> 
<dd>start a debug server when <i>pid</i> has been forked, <b>and</b> the target event has been reached</dd> 
<dt><b>-g</b> &lt;<i>event-num</i>&gt;, <b>--goto=</b>&lt;<i>event-num</i>&gt;</dt> 
<dd>start a debug server on reaching <i>event-num</i> in the trace; see <b>-M</b> in the general options</dd> 
<dt><b>-p</b> {&lt;<i>pid</i>&gt;,&lt;<i>command</i>&gt;}, <b>--onprocess=</b>{&lt;<i>pid</i>&gt;,&lt;<i>command</i>&gt;}</dt> 
<dd>start a debug server when <i>pid</i> or <i>command</i> has been exec'd, <b>and</b> the target event has been reached</dd> 
<dt><b>-q</b>, <b>--no-redirect-output</b></dt> 
<dd>don't replay writes to <b>stdout</b>/<b>stderr</b></dd> 
<dt><b>-s</b> &lt;<i>port</i>&gt;, <b>--dbgport=</b>&lt;<i>port</i>&gt;</dt> 
<dd>only start a debug server on <i>port</i>; don't automatically launch the debugger client too</dd> 
<dt><b>-t</b> &lt;<i>event</i>&gt;, <b>--trace=</b>&lt;<i>event</i>&gt;</dt> 
<dd>singlestep instructions and dump register states when replaying towards <i>event</i> or later</dd> 
<dt><b>-x</b> &lt;<i>file</i>&gt;, <b>--gdb-x=</b>&lt;<i>file</i>&gt;</dt> 
<dd>execute <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) commands from <i>file</i></dd>
</dl> <h3>Syntax for `dump`</h3>
<dl> 
 
<dd><b>rr dump</b> [&lt;<i>options</i>&gt;] [&lt;<i>trace-dir</i>&gt;] [&lt;<i>event-specs</i>&gt;]</dd>
</dl>
<p>Event specs can be either an event number like `127', or a range like `1000-5000'. By default, all events are dumped.</p>
<dl> 
<dt><b>-b</b>, <b>--syscallbuf</b></dt> 
<dd>dump syscallbuf contents</dd> 
<dt><b>-m</b>, <b>--recorded-metadata</b></dt> 
<dd>dump recorded metadata</dd> 
<dt><b>-p</b>, <b>--mmaps</b></dt> 
<dd>dump mmap data</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>dump trace frames in a more easily machine-parseable format instead of the default human-readable format</dd> 
<dt><b>-s</b>, <b>--statistics</b></dt> 
<dd>dump statistics about the trace</dd>
</dl> <h2>AUTHORS</h2>
<p><b>rr</b> was written by Robert O'Callahan, Chris Jones, Nathan Froyd and others.</p>
<p>This manual page was adapted from the help output by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It was last modified for <b>rr</b> version 4.0.1.</p>
