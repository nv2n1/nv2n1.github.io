---
title: "bg_setenv(1)"
name: "bg_setenv"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bg_setenv/"
description: "EFI – bg_setenv"
---

<p>EFI – bg_setenv</p> <h2>SYNOPSIS</h2>
<pre><code>bg_setenv [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>bg_setenv - Environment tool for the EFI Boot Guard</p>
<dl> 
<dt><b>-a</b>, <b>--args</b>=<i>KERNEL_ARGS</i></dt> 
<dd>Set kernel arguments</dd> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>search on all devices instead of root device only</dd> 
<dt><b>-c</b>, <b>--confirm</b></dt> 
<dd>Confirm working environment</dd> 
<dt><b>-f</b>, <b>--filepath</b>=<i>ENVFILE</i></dt> 
<dd>Environment to use. Expects a file name, usually called BGENV.DAT.</dd> 
<dt><b>-i</b>, <b>--in_progress</b>=<i>IN_PROGRESS</i></dt> 
<dd>Set in_progress variable to simulate a running update process.</dd> 
<dt><b>-k</b>, <b>--kernel</b>=<i>KERNEL</i></dt> 
<dd>Set kernel to load</dd> 
<dt><b>-p</b>, <b>--part</b>=<i>ENV_PART</i></dt> 
<dd>Set environment partition to use. If no partition is specified, the one with the smallest revision value above zero is selected.</dd> 
<dt><b>-P</b>, <b>--preserve</b></dt> 
<dd>Preserve existing entries</dd> 
<dt><b>-r</b>, <b>--revision</b>=<i>REVISION</i></dt> 
<dd>Set revision value</dd> 
<dt><b>-s</b>, <b>--ustate</b>=<i>USTATE</i></dt> 
<dd>Set update status for environment</dd> 
<dt><b>-u</b>, <b>--update</b></dt> 
<dd>Automatically update oldest revision</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-w</b>, <b>--watchdog</b>=<i>WATCHDOG_TIMEOUT</i></dt> 
<dd>Watchdog timeout in seconds</dd> 
<dt><b>-x</b>, <b>--uservar</b>=<i>KEY=VAL</i></dt> 
<dd>Set user-defined string variable. For setting multiple variables, use this option multiple times.</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
