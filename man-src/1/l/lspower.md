---
title: "lspower(1)"
name: "lspower"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lspower/"
description: "lspower – enumerate power sources"
---

<p>lspower – enumerate power sources</p> <h2>SYNOPSIS</h2>
<pre><code>lspower</code></pre><h2>DESCRIPTION</h2>
<p>This program displays power sources available on this machine, and their status.</p>
<p>The status is given as an icon:</p>
<dl> 
<dt><b>✗</b></dt> 
<dd>a power source that's not present or somehow disabled</dd> 
<dt><b>✓</b></dt> 
<dd>a power source that's not an (apparent) battery, that is working ok</dd> 
<dt><b>+</b></dt> 
<dd>a battery that's currently charging</dd> 
<dt><b>•</b></dt> 
<dd>a battery that's full or otherwise not charging</dd> 
<dt><b>-</b></dt> 
<dd>a battery that's giving off its stored power</dd>
</dl>
<p>If the charge level is known, it is displayed as well. So are abnormal conditions such as overheating.</p> <h2>CAVEATS</h2>
<p>The output is meant only for human consumption, and is not supposed to be screen-scraped. For a program, it's much easier to read data from the kernel directly (<i>/sys/class/power_supply/*</i>).</p>
