---
title: "kw-device(1)"
name: "kw-device"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kw-device/"
description: "kw-device – Retrieve hardware information -"
---

<p>kw-device - Retrieve hardware information -</p> <h2>SYNOPSIS</h2>
<pre><code>kw device [--local | --remote [&lt;remote&gt;:&lt;port&gt;] [--verbose]</code></pre><h2>DESCRIPTION</h2>
<p>In order to easily retrieve basic information about the hardware of a target machine, kw provides the <b>device</b> option, which outputs details such as:</p> <pre>- CPU architecture
- RAM
- Operating system
- Storage device
- GPU</pre>

<h2>OPTIONS</h2> <dl> 
<dt><b>--local:</b></dt> 
<dd>Show hardware information from host machine.</dd> 
<dt><b>--remote [&lt;remote&gt;:&lt;port&gt;]:</b></dt> 
<dd>Show hardware information from remote machine.</dd> 
<dt><b>--verbose:</b></dt> 
<dd>Verbose mode is an option that causes the kw program to display debug messages to track its progress. This functionality is very useful during the debugging process, allowing you to identify possible errors more easily.</dd>
</dl>
