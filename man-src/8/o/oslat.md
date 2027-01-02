---
title: "oslat(8)"
name: "oslat"
section: "8"
letter: "o"
url: "/docs/linux/man/8-oslat/"
description: "oslat – OS Latency Detector"
---

<p># SPDX-License-Identifier: GPL-3.0-only</p><h2>NAME</h2>
<p>oslat - OS Latency Detector</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>oslat</code></td> <td>[ -shvz ] [ -b <i>bucket-size</i> ] [ -B <i>bias</i> ] [ -c <i>cpu-list</i> ] [ -C <i>cpu-main-thread</i> ] [ -f <i>rt-prio</i> ] [ --json <i>filename</i> ] [ -m <i>workload-mem</i> ] [-t <i>runtime</i> ] [ -T <i>trace-threshold</i> ] [ -w <i>workload</i> ] [ -W <i>bucket-width</i> ]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>oslat</b> is an open source userspace polling mode stress program to detect OS level latency. The program runs a busy loop with no or various workloads, collecting TSC information and measuring the time frequently during the process.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b, --bucket-size=N</b></dt> 
<dd>Specify the number of the buckets (4-1024).</dd> 
<dt><b>-B, --bias</b></dt> 
<dd>Add a bias to all the buckets using the estimated mininum.</dd> 
<dt><b>-c, --cpu-list=CPULIST</b></dt> 
<dd>Specify CPUs to run on. For example, '1,3,5,7-15'.</dd> 
<dt><b>-C, --cpu-main-thread=CORE</b></dt> 
<dd>Specify which CPU the main thread runs on. Default is cpu0.</dd> 
<dt><b>-f, --rtprio=PRIORITY</b></dt> 
<dd>Using specific SCHED_FIFO priority (1-99). Otherwise use the default priority, normally it will be SCHED_OTHER.</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-m, --workload-mem=SIZE</b></dt> 
<dd>Size of the memory to use for the workload (e.g., 4K, 1M). Total memory usage will be this value multiplies 2*N, because there will be src/dst buffers for each thread, and N is the number of processors for testing.</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify test duration, e.g., 60, 20m, 2H (m/M: minutes, h/H: hours, d/D: days). By default the unit is s/second.</dd> 
<dt><b>-T, --trace-threshold=THRESHOLD</b></dt> 
<dd>Stop the test when threshold triggered (in USEC). At the meantime, print a marker in ftrace and stop ftrace too.</dd> 
<dt><b>-w, --workload=WORKLOAD</b></dt> 
<dd>Specify a kind of workload, default is no workload. Options: &quot;no&quot;, &quot;memmove&quot;.</dd> 
<dt><b>-s, --single-preheat</b></dt> 
<dd>Use a single thread when measuring latency at preheat stage NOTE: please make sure the CPU frequency on all testing cores are locked before using this parmater. If you don't know how to lock the freq then please don't use this parameter.</dd> 
<dt><b>-W, --bucket-width</b></dt> 
<dd>Interval between buckets in nanoseconds <p>NOTE: Widths not a multiple of 1000 cause ns-precision output You are responsible for considering the impact of measurement overhead at the nanosecond scale.</p> </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show the help message.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show the version of the program.</dd> 
<dt><b>-z, --zero-omit</b></dt> 
<dd>Don't display buckets in the output histogram if all zeros.</dd>
</dl> <h2>AUTHOR</h2>
<p><b>oslat</b> was written by Peter Xu &lt;peterx@redhat.com&gt;.</p>
