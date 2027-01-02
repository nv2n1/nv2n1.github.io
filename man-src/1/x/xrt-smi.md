---
title: "xrt-smi(1)"
name: "xrt-smi"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xrt-smi/"
description: "xrt-smi – system management interface for XRT devices"
---

<p>xrt-smi – system management interface for XRT devices</p> <h2>SYNOPSIS</h2>
<pre><code>xrt-smi [--help] [--version] [--verbose] [--batch] [--force] [command [commandArgs]]</code></pre><h2>DESCRIPTION</h2>
<p><b>xrt-smi</b> is a command-line utility for configuring, examining, programming, resetting, and validating supported XRT devices.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>configure</b></dt> 
<dd>Device and host configuration.</dd> 
<dt><b>examine</b></dt> 
<dd>Status of the system and device.</dd> 
<dt><b>program</b></dt> 
<dd>Download the acceleration program to a given device.</dd> 
<dt><b>reset</b></dt> 
<dd>Reset the given device.</dd> 
<dt><b>validate</b></dt> 
<dd>Validate basic device acceleration functionality.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show help.</dd> 
<dt><b>--version</b></dt> 
<dd>Report the version of XRT and its drivers.</dd> 
<dt><b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>--batch</b></dt> 
<dd>Enable batch mode.</dd> 
<dt><b>--force</b></dt> 
<dd>Force operations when possible.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>xbmgmt</b>(1), <b>xclbinutil</b>(1)</p>
