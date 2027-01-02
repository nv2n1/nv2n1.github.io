---
title: "msrtool(8)"
name: "msrtool"
section: "8"
letter: "m"
url: "/docs/linux/man/8-msrtool/"
description: "msrtool – Dumps chipset-specific MSR registers"
---

<p>msrtool – Dumps chipset-specific MSR registers</p> <h2>SYNOPSIS</h2>
<pre><code>msrtool [-hvqrkl] [-c cpu] [-m system] [-t target ...] [-i addr=hi[:]lo] | [-s file] | [-d [:]file] | addr...</code></pre><h2>DESCRIPTION</h2>
<p>Dumps chipset-specific MSR registers</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Show this help text</dd> 
<dt><b>-v</b></dt> 
<dd>Be verbose</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet (overrides <b>-v</b>)</dd> 
<dt><b>-r</b></dt> 
<dd>Include [Reserved] values</dd> 
<dt><b>-k</b></dt> 
<dd>List all known systems and targets</dd> 
<dt><b>-l</b></dt> 
<dd>List MSRs and bit fields for current target(s) (<b>-kl</b> for ALL targets!)</dd> 
<dt><b>-c</b></dt> 
<dd>Access MSRs on the specified CPU, default=0</dd> 
<dt><b>-m</b></dt> 
<dd>Force a system, e.g: <b>-m</b> linux</dd> 
<dt><b>-t</b></dt> 
<dd>Force a target, can be used multiple times, e.g: <b>-t</b> geodelx <b>-t</b> cs5536</dd> 
<dt><b>-i</b></dt> 
<dd>Immediate mode <pre>Decode hex addr=hi:lo for the target without reading hw value
e.g: <b>-i</b> 4c00000f=f2f100ff56960004</pre> </dd> 
<dt><b>-s</b></dt> 
<dd> <pre>Stream mode
Read one MSR address per line and append current hw value to the line
use the filename - for stdin/stdout
using <b>-l</b> <b>-s</b> ignores input and will output all MSRs with values</pre> </dd> 
<dt><b>-d</b></dt> 
<dd> <pre>Diff mode
read one address and value per line and compare with current hw value, printing differences to stdout.
use the filename - to read from stdin
use :file or :- to reverse diff, normally hw values are considered new
addr.. direct mode, read and decode values for the given MSR address(es)</pre> </dd>
</dl> <h2>AUTHORS</h2>
<pre>coresystems GmbH.
Man page written by Ahmad Khalifa.</pre>
