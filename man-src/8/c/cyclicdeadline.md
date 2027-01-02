---
title: "cyclicdeadline(8)"
name: "cyclicdeadline"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyclicdeadline/"
description: "cyclicdeadline – This program is used to test the deadline scheduler (SCHED_DEADLINE) using a cyclictest style program"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p>cyclicdeadline - This program is used to test the deadline scheduler (SCHED_DEADLINE) using a cyclictest style program</p> <h2>SYNOPSIS</h2>
<pre><code>cyclicdeadline [-a [CPUSET]] [-D TIME] [-h] [-i INTV] [--json FILENAME] [-s STEP] [-t NUM] [-q]</code></pre><h2>DESCRIPTION</h2>
<p><b>cyclicdeadline</b> is a cyclictest style program for testing the deadline scheduler</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a --affinity [CPUSET]</b></dt> 
<dd>Comma / hypen separated list of CPUs to run deadline tasks on</dd> 
<dt><b>-D --duration TIME</b></dt> 
<dd>Specify a length for the test to run Append 'm', 'h', or 'd' to specify minutes, hours, or days</dd> 
<dt><b>-h --help</b></dt> 
<dd>Show this help menu</dd> 
<dt><b>-i --interval INTV</b></dt> 
<dd>The shortest deadline for the tasks in us. (default 1000us)</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-s --step STEP</b></dt> 
<dd>The amount to increase the deadline for each task in us. (default 500us)</dd> 
<dt><b>-t --threads NUM</b></dt> 
<dd>The number of threads to run as deadline (default 1)</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Print a summary only on exit. Useful for automated tests, where only the summary output needs to be captured.</dd> 
<dt><b>-b, --breaktrace=USEC</b></dt> 
<dd>Send break trace command when latency &gt; USEC</dd> 
<dt><b>--tracemark</b></dt> 
<dd>write a trace mark when -b latency is exceeded.</dd>
</dl> <h2>AUTHOR</h2>
<p>cyclicdeadline was written by Steven Rostedt &lt;rostedt@goodmis.org&gt;</p>
<p>This manual page was written by John Kacur &lt;jkacur@redhat.com&gt;</p>
