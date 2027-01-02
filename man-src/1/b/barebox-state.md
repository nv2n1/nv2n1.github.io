---
title: "barebox-state(1)"
name: "barebox-state"
section: "1"
letter: "b"
url: "/docs/linux/man/1-barebox-state/"
description: "barebox-state – Manage Barebox's state in a device tree"
---

<p>barebox-state – Manage Barebox's state in a device tree</p> <h2>SYNOPSIS</h2>
<pre><code>barebox-state [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>The Barebox bootloader has a state framework that saves information in a device tree node. This program operates on that node.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b>, <b>--get</b> &lt;variable&gt;</dt> 
<dd>get the value of a variable</dd> 
<dt><b>-s</b>, <b>--set</b> &lt;variable&gt;=&lt;value&gt;</dt> 
<dd>set the value of a variable</dd> 
<dt><b>-n</b>, <b>--name</b> &lt;name&gt;</dt> 
<dd>specify the state to use (default=&quot;state&quot;). Multiple states are allowed.</dd> 
<dt><b>-d</b>, <b>--dump</b></dt> 
<dd>dump the state</dd> 
<dt><b>--dump-shell</b></dt> 
<dd>dump the state suitable for shell sourcing</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>increase verbosity</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>decrease verbosity</dd> 
<dt><b>--help</b></dt> 
<dd>this help</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>dtblint</b>(1)</p>
