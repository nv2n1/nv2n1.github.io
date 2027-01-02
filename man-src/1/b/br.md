---
title: "br(1)"
name: "br"
section: "1"
letter: "b"
url: "/docs/linux/man/1-br/"
description: "br – utility to interact with Firecracker device"
---

<p>br – utility to interact with Firecracker device</p> <h2>SYNOPSIS</h2>
<pre><code>br [options] [housecode[list]] [native command] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>br</b> command. <b>br</b> is a program that interacts with X10's Firecracker device allowing the user to manipulate X10 devices throughout their house/office.</p> <h2>OPTIONS</h2>
<p>The programs follow the usual GNU command line syntax, with long options starting with two dashes (`-'). A summary of options are included below.</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Each -v will increase the verbosity.</dd> 
<dt><b>-x, --port=PORT</b></dt> 
<dd>Set port to communicate with (should be the port the Firecracker module is plugged into)</dd> 
<dt><b>-c, --house=[A-P]</b></dt> 
<dd>Use alternate house code for operations, default is A</dd> 
<dt><b>-n, --on=LIST</b></dt> 
<dd>Turn on all devices in LIST</dd> 
<dt><b>-f, --off=LIST</b></dt> 
<dd>Turn off all devices in LIST</dd> 
<dt><b>-N, --ON</b></dt> 
<dd>Turn on all devices in housecode</dd> 
<dt><b>-F, --OFF</b></dt> 
<dd>Turn off all devices in housecode</dd> 
<dt><b>-d, --dim=LEVEL[,LIST]</b></dt> 
<dd>Dim devices in housecode [or LIST] to relative LEVEL</dd> 
<dt><b>-B, --lamps_on</b></dt> 
<dd>Turn on all lamps in housecode</dd> 
<dt><b>-D, --lamps_off</b></dt> 
<dd>Turn off all lamps in housecode</dd> 
<dt><b>-r, --repeat=NUM</b></dt> 
<dd>Repeat commands NUM times (0 = ~forever)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ashley Clark &lt;aclark@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
