---
title: "bg_printenv(1)"
name: "bg_printenv"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bg_printenv/"
description: "EFI – bg_printenv"
---

<p>EFI – bg_printenv</p> <h2>SYNOPSIS</h2>
<pre><code>bg_printenv [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>bg_printenv - Environment tool for the EFI Boot Guard</p>
<dl> 
<dt><b>-A</b>, <b>--all</b></dt> 
<dd>search on all devices instead of root device only</dd> 
<dt><b>-c</b>, <b>--current</b></dt> 
<dd>Only print values from the current environment</dd> 
<dt><b>-f</b>, <b>--filepath</b>=<i>ENVFILE</i></dt> 
<dd>Environment to use. Expects a file name, usually called BGENV.DAT.</dd> 
<dt><b>-o</b>, <b>--output</b>=<i>LIST</i></dt> 
<dd>Comma-separated list of fields which are printed. Available fields: in_progress, revision, kernel, kernelargs, watchdog_timeout, ustate, user. If omitted, all available fields are printed.</dd> 
<dt><b>-p</b>, <b>--part</b>=<i>ENV_PART</i></dt> 
<dd>Set environment partition to use. If no partition is specified, the one with the smallest revision value above zero is selected.</dd> 
<dt><b>-r</b>, <b>--raw</b></dt> 
<dd>Raw output mode, e.g. for shell scripting</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Be verbose</dd> 
<dt>-?, <b>--help</b></dt> 
<dd>Give this help list</dd> 
<dt><b>--usage</b></dt> 
<dd>Give a short usage message</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version</dd>
</dl>
<p>Mandatory or optional arguments to long options are also mandatory or optional for any corresponding short options.</p>
