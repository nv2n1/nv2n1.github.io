---
title: "hackbench(8)"
name: "hackbench"
section: "8"
letter: "h"
url: "/docs/linux/man/8-hackbench/"
description: "hackbench – scheduler benchmark/stress test"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>hackbench - scheduler benchmark/stress test</p> <h2>SYNOPSIS</h2>
<pre><code>hackbench [-f|--fds NUM] [-F|--fifo] [-g|--groups NUM] [-h|--help] [-l|--loops LOOPS] [-p|--pipe] [-s|--datasize SIZE] [-T|--threads] [-P|--process]</code></pre><h2>DESCRIPTION</h2>
<p>Hackbench is both a benchmark and a stress test for the Linux kernel scheduler. It's main job is to create a specified number of pairs of schedulable entities (either threads or traditional processes) which communicate via either sockets or pipes and time how long it takes for each pair to send data back and forth.</p>
 <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (&quot;--&quot;). <br/> A summary of options is included below.</p>
<dl> 
<dt><b>-f, --fds=NUM</b></dt> 
<dd>Defines how many file descriptors each child should use. Note that the effective number will be twice the amount you set here, as the sender and receiver children will each open the given amount of file descriptors.</dd> 
<dt><b>-F,--fifo</b></dt> 
<dd>Change the main thread to SCHED_FIFO after creating workers. This allows the management thread to run after many workers are created.</dd> 
<dt><b>-g, --groups=NUM</b></dt> 
<dd>Defines how many groups of senders and receivers should be started</dd> 
<dt><b>-h, --help</b></dt> 
 
<dt><b>-l, --loops=LOOPS</b></dt> 
<dd>How many messages each sender/receiver pair should send</dd> 
<dt><b>-p, --pipe</b></dt> 
<dd>Sends the data via a pipe instead of the socket (default)</dd> 
<dt><b>-s, --datasize=SIZE</b></dt> 
<dd>Sets the amount of data to send in each message</dd> 
<dt><b>-T, --threads</b></dt> 
<dd>Each sender/receiver child will be a POSIX thread of the parent.</dd> 
<dt><b>-P, --process</b></dt> 
<dd>Hackbench will use fork() on all children (default behaviour) <br/> Shows a simple help screen</dd>
</dl> <h2>EXAMPLES</h2>
<p>Running hackbench without any options will give default behaviour, using fork() and sending data between senders and receivers via sockets.</p>
<p>user@host: ~ $ hackbench <br/> Running in process mode with 10 groups using 40 file descriptors each (== 400 tasks) <br/> Each sender will pass 100 messages of 100 bytes <br/> Time: 0.890</p>
<p>To use pipes between senders and receivers and using threads instead of fork(), run</p>
<p>user@host: ~ $ hackbench --pipe --threads (or hackbench -p -T) <br/> Running in threaded mode with 10 groups using 40 file descriptors each (== 400 tasks) <br/> Each sender will pass 100 messages of 100 bytes <br/> Time: 0.497</p>
<p>Set the datasize to 512 bytes, do 200 messages per sender/receiver pairs and use 15 groups using 25 file descriptors per child, in process mode.</p>
<p>user@host: ~ $ hackbench -s 512 -l 200 -g 15 -f 25 -P <br/> Running in process mode with 15 groups using 50 file descriptors each (== 750 tasks) <br/> Each sender will pass 200 messages of 512 bytes <br/> Time: 4.497</p> <h2>AUTHORS</h2>
<p>hackbench was written by Rusty Russell &lt;rusty@rustcorp.com.au&gt; with contributions from Yanmin Zhang &lt;yanmin_zhang@linux.intel.com&gt;, Ingo Molnar &lt;mingo@elte.hu&gt; and David Sommerseth &lt;davids@redhat.com&gt;</p>
<p>This manual page was written by Clark Williams &lt;williams@redhat.com&gt; and David Sommerseth &lt;davids@redhat.com&gt;</p> <h2>HISTORY</h2>
<p>This version of hackbench is based on the code downloaded from http://people.redhat.com/mingo/cfs-scheduler/tools/hackbench.c. Yanmin Zhang merged the original hackbench code from <br/> http://devresources.linuxfoundation.org/craiger/hackbench/src/hackbench.c which uses fork() and a modified version from <br/> http://www.bullopensource.org/posix/pi-futex/hackbench_pth.c which uses pthread only and gave the possibility to change behaviour at run time. Hackbench have since then gone through some more rewriting to improve error handling and proper tracking of fork()ed children, to avoid leaving zombies on the system if hackbench stops unexpectedly.</p>
