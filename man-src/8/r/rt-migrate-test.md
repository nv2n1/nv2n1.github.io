---
title: "rt-migrate-test(8)"
name: "rt-migrate-test"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rt-migrate-test/"
description: "rt-migrate-test – real-time task migration program"
---

<p># SPDX-License-Identifier: GPL-2.0-only</p><h2>NAME</h2>
<p>rt-migrate-test - real-time task migration program</p> <h2>SYNOPSIS</h2>
<pre><code>rt-migrate-test [-c|--check] [-D|--duration TIME] [-e|--equal] [-h|--help] [--json FILENAME] [-l|--loops LOOPS] [-m|--maxerr TIME] [-p|--prio PRIO] [-r|--run-time TIME] [-s|--sleep-time TIME] [NR_TASKS]</code></pre><h2>DESCRIPTION</h2>
<p>Test real-time multiprocessor scheduling of tasks to ensure the highest priority tasks are running on all available CPUs</p> <h2>OPTIONS</h2>
<p>This program follows the usual GNU command line syntax, with long options starting with two dashes ('--'). <br/>
</p>
<dl> 
<dt>In the summary of options, a value in brackets (), indicates a default value</dt> 
<dd></dd> 
<dt><b>-c, --check</b></dt> 
<dd>Stop if lower prio task is quicker than higher (off)</dd> 
<dt><b>-D, --duration=TIME</b></dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt><b>-e, --equal</b></dt> 
<dd>Use equal prio for #CPU-1 tasks (requires &gt; 2 CPUS)</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display usage</dd> 
<dt><b>--json=FILENAME</b></dt> 
<dd>Write final results into FILENAME, JSON formatted.</dd> 
<dt><b>-l --loops=LOOPS</b></dt> 
<dd>Number of iterations to run (50)</dd> 
<dt><b>-m, --maxerr=TIME</b></dt> 
<dd>Max allowed error (microsecs)</dd> 
<dt><b>-p, --prio=PRIO</b></dt> 
<dd>base priority to start RT tasks with (2)</dd> 
<dt><b>-r, --run-time=TIME</b></dt> 
<dd>Run time (ms) to busy loop the threads (20)</dd> 
<dt><b>-s, --sleep-time=TIME</b></dt> 
<dd>Sleep time (ms) between intervals (100)</dd> 
<dt><b>[NR_TASKS]</b></dt> 
<dd>number of tasks to run (number of cpus + 1)</dd>
</dl> <h2>AUTHOR</h2>
<p>rt-migrate-test was written by Steven Rostedt &lt;srostedt@redhat.com&gt;</p>
<dl> 
<dt>This manual page was written by John Kacur &lt;jkacur@redhat.com&gt;</dt> 

</dl>
