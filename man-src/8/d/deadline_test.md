---
title: "deadline_test(8)"
name: "deadline_test"
section: "8"
letter: "d"
url: "/docs/linux/man/8-deadline_test/"
description: "deadline_test – High resolution test program"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p>deadline_test - High resolution test program</p> <h2>DESCRIPTION</h2>
<p>This program is used to test the deadline scheduler (SCHED_DEADLINE tasks)</p> <h2>SYNOPSIS</h2>
<pre><code>deadline_test [ -hb ] [ -c CPUSET ] [ -i INTV ] [ -p PERCENT ] [ -P PERCENT ] [ -r PRIO ] [ -s STEP ] [ -t NUM ]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Bind on the last cpu. (shortcut for -c &lt;lastcpu&gt;)</dd> 
<dt><b>-c CPUSET</b></dt> 
<dd>Comma/hyphen separated list of CPUs to run deadline tasks on</dd> 
<dt><b>-h</b></dt> 
<dd>Show this help menu</dd> 
<dt><b>-i INTV</b></dt> 
<dd>The shortest deadline for the tasks</dd> 
<dt><b>-p PERCENT</b></dt> 
<dd>The percent of bandwidth to use (1-90%)</dd> 
<dt><b>-P PERCENT</b></dt> 
<dd>The percent of runtime for execution completion (default 100%)</dd> 
<dt><b>-r PRIO</b></dt> 
<dd>Add an RT task with given prio to stress system</dd> 
<dt><b>-s STEP</b></dt> 
<dd>The amount to increase the deadline for each task in us (default 500us)</dd> 
<dt><b>-t NUM</b></dt> 
<dd>The number of threads to run as deadline (default 1)</dd>
</dl> <h2>AUTHOR</h2>
<p>Deadline test was written by Steven Rostedt &lt;rostedt@goodmis.org&gt;</p>
<p>This manual page was written by John Kacur &lt;jkacur@redhat.com&gt;</p>
