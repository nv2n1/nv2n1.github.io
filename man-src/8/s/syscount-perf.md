---
title: "syscount-perf(8)"
name: "syscount-perf"
section: "8"
letter: "s"
url: "/docs/linux/man/8-syscount-perf/"
description: "syscount – count system calls. Uses Linux perf_events."
---

<p>syscount – count system calls. Uses Linux perf_events.</p> <h2>SYNOPSIS</h2>
<pre><code>syscount [-chv] [-t top] {-p PID|-d seconds|command}</code></pre><h2>DESCRIPTION</h2>
<p>This is a proof-of-concept using perf_events capabilities for older kernel versions, that lack custom in-kernel aggregations. Once they exist, this script can be substantially rewritten and improved (lower overhead).</p> <h2>REQUIREMENTS</h2>
<p>Linux perf_events: add linux-tools-common, run &quot;perf&quot;, then add any additional packages it requests. Also needs awk.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-c</dt> 
<dd>Show counts by syscall name. This mode (without -v) uses in-kernel counts, which have lower overhead than the default mode.</dd> 
<dt>-h</dt> 
<dd>Usage message.</dd> 
<dt>-v</dt> 
<dd>Verbose: include PID.</dd> 
<dt>-p PID</dt> 
<dd>Trace this process ID only.</dd> 
<dt>-d seconds</dt> 
<dd>Duration of trace in seconds.</dd> 
<dt>command</dt> 
<dd>Run and trace this command.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Trace and summarize syscalls by process name:</dt> 
<dd># <b>syscount</b></dd> 
<dt>Trace and summarize syscalls by syscall name (lower overhead):</dt> 
<dd># <b>syscount -c</b></dd> 
<dt>Trace for 5 seconds, showing by process name:</dt> 
<dd># <b>syscount -d 5</b></dd> 
<dt>Trace PID 932 only, and show by syscall name (lower overhead):</dt> 
<dd># <b>syscount -cp 923</b></dd> 
<dt>Execute the &quot;&quot;&quot;ls&quot;&quot;&quot; command, and show by syscall name:</dt> 
<dd># <b>syscount -c ls</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID.</dd> 
<dt>COMM</dt> 
<dd>Process command name.</dd> 
<dt>SYSCALL</dt> 
<dd>Syscall name.</dd> 
<dt>COUNT</dt> 
<dd>Number of syscalls during tracing.</dd>
</dl> <h2>OVERHEAD</h2>
<p>Modes that report syscall names only (-c, -cp PID, -cd secs) have lower overhead, since they use in-kernel counts. Other modes which report process IDs (-cv) or process names (default) create a perf.data file for post processing, and you will see messages about it doing this. Beware of the file size (test for short durations, or use -c to see counts based on in-kernel counters), and gauge overheads based on the perf.data size.</p>
<p>Note that this script delibrately does not pipe perf record into perf script, which would avoid perf.data, because it can create a feedback loop where the perf script syscalls are recorded. Hopefully there will be a fix for this in a later perf version, so perf.data can be skipped, or other kernel features to aggregate by process name in-kernel directly (eg, via eBPF, ktap, or SystemTap).</p> <h2>SOURCE</h2>
<p>This is from the perf-tools collection.</p>
<dl> 
 
<dd>https://github.com/brendangregg/perf-tools</dd>
</dl>
<p>Also look under the examples directory for a text file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Brendan Gregg</p> <h2>SEE ALSO</h2>
<p>iosnoop(8), iolatency(8), <a href="/docs/linux/man/1-iostat/">iostat</a>(1)</p>
