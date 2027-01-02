---
title: "ppchcalls-bpfcc(8)"
name: "ppchcalls-bpfcc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-ppchcalls-bpfcc/"
description: "ppchcalls – Summarize ppc hcall counts and latencies."
---

<p>ppchcalls – Summarize ppc hcall counts and latencies.</p> <h2>SYNOPSIS</h2>
<pre><code>ppchcalls [-h] [-p PID] [-t TID] [-i INTERVAL] [-d DURATION] [-T TOP] [-x] [-e ERRNO] [-L] [-m] [-P] [-l] [--hcall HCALL]</code></pre><h2>DESCRIPTION</h2>
<p>This tool traces hcall entry and exit raw tracepoints and summarizes either the number of hcalls of each type, or the number of hcalls per process. It can also collect min, max and average latency for each hcall or each process.</p>
<p>Since this uses BPF, only the root user can use this tool.</p> <h2>REQUIREMENTS</h2>
<p>CONFIG_BPF and bcc. Linux 4.17+ is required to attach a BPF program to the raw_hcalls:hcall_{enter,exit} tracepoints, used by this tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h</dt> 
<dd>Print usage message.</dd> 
<dt>-p PID</dt> 
<dd>Trace only this process.</dd> 
<dt>-t TID</dt> 
<dd>Trace only this thread.</dd> 
<dt>-i INTERVAL</dt> 
<dd>Print the summary at the specified interval (in seconds).</dd> 
<dt>-d DURATION</dt> 
<dd>Total duration of trace (in seconds).</dd> 
<dt>-T TOP</dt> 
<dd>Print only this many entries. Default: 10.</dd> 
<dt>-x</dt> 
<dd>Trace only failed hcalls (i.e., the return value from the hcall was &lt; 0).</dd> 
<dt>-e ERRNO</dt> 
<dd>Trace only hcalls that failed with that error (e.g. -e EPERM or -e 1).</dd> 
<dt>-m</dt> 
<dd>Display times in milliseconds. Default: microseconds.</dd> 
<dt>-P</dt> 
<dd>Summarize by process and not by hcall.</dd> 
<dt>-l</dt> 
<dd>List the hcalls recognized by the tool (hard-coded list). Hcalls beyond this list will still be displayed, as &quot;[unknown: nnn]&quot; where nnn is the hcall number.</dd> 
<dt>--hcall HCALL</dt> 
<dd>Trace this hcall only (use option -l to get all recognized hcalls).</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>Summarize all hcalls by hcall:</dt> 
<dd># <b>ppchcalls</b></dd> 
<dt>Summarize all hcalls by process:</dt> 
<dd># <b>ppchcalls -P</b></dd> 
<dt>Summarize only failed hcalls:</dt> 
<dd># <b>ppchcalls -x</b></dd> 
<dt>Summarize only hcalls that failed with EPERM:</dt> 
<dd># <b>ppchcalls -e EPERM</b></dd> 
<dt>Trace PID 181 only:</dt> 
<dd># <b>ppchcalls -p 181</b></dd> 
<dt>Summarize hcalls counts and latencies:</dt> 
<dd># <b>ppchcalls -L</b></dd>
</dl> <h2>FIELDS</h2>
<dl> 
<dt>PID</dt> 
<dd>Process ID</dd> 
<dt>COMM</dt> 
<dd>Process name</dd> 
<dt>HCALL</dt> 
<dd>Hcall name, or &quot;[unknown: nnn]&quot; for hcalls that aren't recognized</dd> 
<dt>COUNT</dt> 
<dd>The number of events</dd> 
<dt>MIN</dt> 
<dd>The minimum elapsed time (in us or ms)</dd> 
<dt>MAX</dt> 
<dd>The maximum elapsed time (in us or ms)</dd> 
<dt>AVG</dt> 
<dd>The average elapsed time (in us or ms)</dd>
</dl> <h2>OVERHEAD</h2>
<p>For most applications, the overhead should be manageable if they perform 1000's or even 10,000's of hcalls per second. For higher rates, the overhead may become considerable.</p> <h2>SOURCE</h2>
<p>This is from bcc.</p>
<dl> 
 
<dd>https://github.com/iovisor/bcc</dd>
</dl>
<p>Also look in the bcc distribution for a companion _examples.txt file containing example usage, output, and commentary for this tool.</p> <h2>OS</h2>
<p>Linux</p> <h2>STABILITY</h2>
<p>Unstable - in development.</p> <h2>AUTHOR</h2>
<p>Harsh Prateek Bora</p> <h2>SEE ALSO</h2>
<p>syscount(8)</p>
