---
title: "ecppack(1)"
name: "ecppack"
section: "1"
letter: "e"
url: "/docs/linux/man/1-ecppack/"
description: "ecppack – Project Trellis"
---

<p>ecppack – Project Trellis</p> <h2>SYNOPSIS</h2>
<pre><code>ecppack input.config [output.bit] [options]</code></pre><h2>DESCRIPTION</h2>
<p>Error: input file is mandatory.</p>
<p>Project Trellis - Open Source Tools for ECP5 FPGAs Version 1.4-3 debian/tmp/usr/bin/ecppack: ECP5 bitstream packer</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2018 gatecat &lt;gatecat@ds0.me&gt;</p> <h3>Allowed options:</h3>
<dl> 
<dt><b>-h</b> [ <b>--help</b> ]</dt> 
<dd>show help</dd> 
<dt><b>-v</b> [ <b>--verbose</b> ]</dt> 
<dd>verbose output</dd> 
<dt><b>--db</b> arg</dt> 
<dd>Trellis database folder location</dd> 
<dt><b>--usercode</b> arg</dt> 
<dd>USERCODE to set in bitstream</dd> 
<dt><b>--idcode</b> arg</dt> 
<dd>IDCODE to override in bitstream</dd> 
<dt><b>--freq</b> arg</dt> 
<dd>config frequency in MHz</dd> 
<dt><b>--svf</b> arg</dt> 
<dd>output SVF file</dd> 
<dt><b>--svf-rowsize</b> arg</dt> 
<dd>SVF row size in bits (default 8000)</dd> 
<dt><b>--compress</b></dt> 
<dd>compress bitstream to reduce size</dd> 
<dt><b>--spimode</b> arg</dt> 
<dd>SPI Mode to use (fast-read, dual-spi, qspi)</dd> 
<dt><b>--background</b></dt> 
<dd>enable background reconfiguration in bitstream</dd> 
<dt><b>--delta</b> arg</dt> 
<dd>create a delta partial bitstream given a reference config</dd> 
<dt><b>--bootaddr</b> arg</dt> 
<dd>set next BOOTADDR in bitstream and enable multi-boot</dd> 
<dt><b>--input</b> arg</dt> 
<dd>input textual configuration</dd> 
<dt><b>--bit</b> arg</dt> 
<dd>output bitstream file</dd> 
<dt><b>--version</b></dt> 
<dd>show current version and exit</dd>
</dl>
