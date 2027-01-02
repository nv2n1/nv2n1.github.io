---
title: "sofdsnoop-bpfcc(8)"
name: "sofdsnoop-bpfcc"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sofdsnoop-bpfcc/"
description: "sofdsnoop – traces FDs passed by sockets"
---

<p>sofdsnoop – traces FDs passed by sockets</p> <h2>SYNOPSIS</h2>
<pre><code>usage: sofdsnoop [-h] [-T] [-p PID] [-t TID] [-n NAME] [-d DURATION]</code></pre><h2>DESCRIPTION</h2>
<p>Trace file descriptors passed via socket</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-T</b>, <b>--timestamp</b></dt> 
<dd>include timestamp on output</dd> 
<dt><b>-p</b> PID, <b>--pid</b> PID</dt> 
<dd>trace this PID only</dd> 
<dt><b>-t</b> TID, <b>--tid</b> TID</dt> 
<dd>trace this TID only</dd> 
<dt><b>-n</b> NAME, <b>--name</b> NAME</dt> 
<dd>only print process names containing this name</dd> 
<dt><b>-d</b> DURATION, <b>--duration</b> DURATION</dt> 
<dd>total duration of trace in seconds</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace passed file descriptors</dt> 
<dd># <b>sofdsnoop</b></dd> 
<dt>Include timestamps</dt> 
<dd># <b>sofdsnoop <b>-T</b></b></dd> 
<dt>Only trace PID 181</dt> 
<dd># <b>sofdsnoop <b>-p</b> 181</b></dd> 
<dt>Only trace TID 123</dt> 
<dd># <b>sofdsnoop <b>-t</b> 123</b></dd> 
<dt>Trace for 10 seconds only</dt> 
<dd># <b>sofdsnoop <b>-d</b> 10</b></dd> 
<dt>Only print process names containing &quot;main&quot;</dt> 
<dd># <b>sofdsnoop <b>-n</b> main</b></dd>
</dl> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p>
