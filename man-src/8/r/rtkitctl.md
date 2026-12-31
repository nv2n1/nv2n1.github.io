---
title: "rtkitctl(8)"
name: "rtkitctl"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rtkitctl/"
description: "rtkitctl – Realtime Policy and Watchdog daemon control"
---

<p>rtkitctl – Realtime Policy and Watchdog daemon control</p> <h2>SYNOPSIS</h2>
<pre><code>rtkitctl [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>RealtimeKit</b> is a D-Bus system service that changes the scheduling policy of user processes/threads to SCHED_RR (i.e. realtime scheduling mode) on request. It is intended to be used as a secure mechanism to allow real-time scheduling to be used by normal user processes.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Show version.</dd> 
<dt><b>--reset-known</b></dt> 
<dd>Reset real-time status of known threads.</dd> 
<dt><b>--reset-all</b></dt> 
<dd>Reset real-time status of all threads.</dd> 
<dt><b>--suspend</b></dt> 
<dd>Temporarily reset real-time status of known threads.</dd> 
<dt><b>--resume</b></dt> 
<dd>Restore real-time status of known threads temporarily reset by suspend.</dd> 
<dt><b>--start</b></dt> 
<dd>Start RealtimeKit if it is not running already.</dd> 
<dt><b>-k, --exit</b></dt> 
<dd>Terminate running RealtimeKit daemon.</dd>
</dl> <h2>AUTHOR</h2>
<p>RealtimeKit was written by Lennart Poettering &lt;lennart@poettering.net&gt;.</p>
