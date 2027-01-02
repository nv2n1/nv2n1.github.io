---
title: "determine_maximum_mpps(8)"
name: "determine_maximum_mpps"
section: "8"
letter: "d"
url: "/docs/linux/man/8-determine_maximum_mpps/"
description: "determine_maximum_mpps – Determine the maximum mpps the machine can handle"
---

<p># SPDX-License-Identifier: GPL-2.0-or-later</p><h2>NAME</h2>
<p>determine_maximum_mpps - Determine the maximum mpps the machine can handle</p> <h2>SYNOPSIS</h2>
<pre><code>determine_maximum_mpps [-a cpulist] [-m maxlat] [-n cycles] [-f | -r] [-p priority] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>determine_maximum_mpps will find the maximum mpps parameter which can sustain</p>

<p>1. 10 consecutive 30 second runs.
<br/>
2. 1 run of 10 minutes.</p>
<p>Without violating the latency specified with $MAXLAT (default 20000)</p> <h2>TERMINOLOGY</h2>
<p>mpps : million-packets-per-second</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a cpulist</b></dt> 
<dd>List of processors to run on. The default is processor 0 <br/> Numbers are separated by commas and may include ranges. Eg. 0,3,7-11</dd> 
<dt><b>-m maxlat</b></dt> 
<dd>Maximum latency in nanoseconds. The default is 20000. If the maximum is exceeded, that run of queuelat quits.</dd> 
<dt><b>-n cycles</b></dt> 
<dd>Extimated number of cycles it takes to process one packet. The default is 300</dd> 
<dt><b>-f</b></dt> 
<dd>Set the scheduling policy to SCHED_FIFO. This is the default if not specified.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the scheduling policy to SCHED_RR.</dd> 
<dt><b>-p priority</b></dt> 
<dd>default priority = 1. Valid numbers are from 1 to 99</dd> 
<dt><b>-h</b></dt> 
<dd>help</dd>
</dl> <h2>AUTHOR</h2>
<p>determine_maximum_mpps was written by <br/> Marcelo Tosatti &lt;mtosatti@redhat.com&gt;</p>
<p>This man page was written by John Kacur &lt;jkacur@redhat.com&gt;</p>
