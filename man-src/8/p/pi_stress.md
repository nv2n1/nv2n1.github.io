---
title: "pi_stress(8)"
name: "pi_stress"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pi_stress/"
description: "pi_stress – a stress test for POSIX Priority Inheritance mutexes"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>pi_stress - a stress test for POSIX Priority Inheritance mutexes</p> <h2>SYNOPSIS</h2>
<pre><code>pi_stress [-d|--debug] [-D|--duration [-g|--groups N] [-i|--inversions INV] [--json FILENAME] [-m|--mlockall] [-p|--prompt] [-q|--quiet] [-r|--rr] [-s|--sched OPTS] [-u|--uniprocessor] [-v|--verbose] [-V|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>pi_stress</b> is a program used to stress the <i>priority-inheritance</i> code paths for POSIX mutexes, in both the Linux kernel and the C library. It runs as a realtime-priority task and launches <i>inversion machine</i> thread groups. Each inversion group causes a <i>priority inversion</i> condition that will deadlock if <i>priority inheritance</i> doesn't work.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-d|--debug</dt> 
<dd>Run in debug mode; lots of extra prints</dd> 
<dt>-D TIME, --duration=TIME</dt> 
<dd>Specify a length for the test run. <br/> Append 'm', 'h', or 'd' to specify minutes, hours or days.</dd> 
<dt>-g N|--groups=N</dt> 
<dd>The number of inversion groups to run. Defaults to 10.</dd> 
<dt>-h|--help</dt> 
<dd>Display a short help message and options.</dd> 
<dt>-i N|--inversions=N</dt> 
<dd><i>N</i> number of inversion conditions. This is the total number of inversions for all inversion groups. Default is -1 for infinite.</dd> 
<dt>--json=FILENAME</dt> 
<dd>Write final results into <i>FILENAME</i> , JSON formatted.</dd> 
<dt>-m|--mlockall</dt> 
<dd>Call mlockall to lock current and future memory allocations and prevent being paged out</dd> 
<dt>-p|--prompt</dt> 
<dd>Prompt before actually starting the stress test</dd> 
<dt>-q|--quiet</dt> 
<dd>Suppress running output</dd> 
<dt>-r|--rr</dt> 
<dd>Run inversion group threads as SCHED_RR (round-robin). The default is to run the inversion threads as SCHED_FIFO.</dd> 
<dt>-s OPTS|--sched OPTS</dt> 
<dd>scheduling options per thread type: <br/> id=[high|med|low], <br/> policy=[fifo,rr],priority=N, <br/> policy=deadline,runtime=N,deadline=N,period=N</dd> 
<dt>-u|--uniprocessor</dt> 
<dd>Run all threads on one processor. The default is to run all inversion group threads on one processor and the admin threads (reporting thread, keyboard reader, etc.) on a different processor.</dd> 
<dt>-v|--verbose</dt> 
<dd>Run with verbose messages</dd> 
<dt>-V|--version</dt> 
<dd>Print version number</dd>
</dl> <h2>CAVEATS</h2>
<p>The pi_stress test threads run as SCHED_FIFO or SCHED_RR threads, which means that they can starve critical system threads. It is advisable to change the scheduling policy of critical system threads to be SCHED_FIFO prior to running pi_stress and use a priority of 10 or higher, to prevent those threads from being starved by the stress test.</p> <h2>BUGS</h2>
<p>No documented bugs.</p> <h2>AUTHOR</h2>
<p>Clark Williams &lt;williams@redhat.com&gt;</p>
