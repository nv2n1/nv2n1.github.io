---
title: "signaltest(8)"
name: "signaltest"
section: "8"
letter: "s"
url: "/docs/linux/man/8-signaltest/"
description: "signaltest – signal roundtrip test software"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p>signaltest - signal roundtrip test software</p> <h2>SYNOPSIS</h2>
<pre><code>signaltest [ -a|--affinity NUM] [ -b|--backtrace USEC ] [-D|--duration TIME] [-h|--help] [--json FILENAME] [-l|--loops LOOPS ] [-p|--prio PRIO] [-q|--quiet] [-S|--smp] [-t|--threads NUM] [-m|--mlockall ] [-v|--verbose ]</code></pre><h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes ('--').</p>
<dl> 
<dt><b>-a, --affinity[=PROC-SET]</b></dt> 
<dd>Run threads on the set of processors given by PROC-SET. If PROC-SET is not specified, all processors will be used. Threads will be assigned to processors in the set in numeric order, in a round-robin fashion. <br/> The set of processors can be specified as A,B,C, or A-C, or A-B,D-F, and so on*. The ! character can be used to negate a set. For example, !B-D means to use all available CPUs except B through D. The cpu numbers are the same as shown in the <i>processor</i> field in /proc/cpuinfo. See <a href="/docs/linux/man/3-numa/">numa</a>(3) for more information on specifying CPU sets. * Support for CPU sets requires libnuma version &gt;= 2. For libnuma v1, PROC-SET, if specified, must be a single CPU number.</dd> 
<dt><b>-b, --breaktrace=USEC</b></dt> 
<dd>Send break trace command when latency &gt; USEC</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt><b>--help</b></dt> 
<dd>display usage information</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-l, --loops=LOOPS</b></dt> 
<dd>Number of loops: default=0 (endless)</dd> 
<dt><b>-p, --priority=PRIO</b></dt> 
<dd>Priority of highest priority thread</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>print a summary only on exit</dd> 
<dt><b>-S, --smp</b></dt> 
<dd>Set options for standard testing on SMP systems. Equivalent to using the options: &quot;-t -a&quot; as well keeping any specified priority equal across all threads</dd> 
<dt><b>-t, --threads=NUM</b></dt> 
<dd>number of threads: default=2</dd> 
<dt><b>-m, --mlockall</b></dt> 
<dd>lock current and future memory allocations</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>output values on stdout for statistics <br/> format: n:c:v n=tasknum c=count v=value in us</dd>
</dl> <h2>AUTHOR</h2>
<p>signaltest was written by Thomas Gleixner &lt;tglx@linuxtronix.de&gt;.</p>
<p>This manual page was originally written by <br/> John Kacur &lt;jkacur@redhat.com&gt;</p>
<p>Copying and distribution of this file, with or without modification, are permitted in any medium without royalty provided the copyright notice and this notice are preserved. This file is offered as-is, without any warranty.</p>
