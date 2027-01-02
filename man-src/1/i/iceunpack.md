---
title: "iceunpack(1)"
name: "iceunpack"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iceunpack/"
description: "iceunpack – Unpacks binary bitstreams for Lattice FPGA to readable .txt file"
---

<p><b>iceunpack </b>- Unpacks binary bitstreams for Lattice FPGA to readable .txt file <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>iceunpack [options] [input-file [output-file]]</code></pre><h2>DESCRIPTION</h2>
<p>This tool can be used to unpack binary bitstreams for Lattice FPGA. It is part of the icestorm project.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-u</b></b></dt> 
<dd>unpack mode (implied when called as '<b>iceunpack</b>')</dd> 
<dt><b><b>-v</b></b></dt> 
<dd>verbose (repeat to increase verbosity)</dd> 
<dt><b><b>-b</b></b></dt> 
<dd>write cram bitmap as netpbm file</dd> 
<dt><b><b>-f</b></b></dt> 
<dd>write cram bitmap (fill tiles) as netpbm file</dd> 
<dt><b><b>-c</b></b></dt> 
<dd>write cram bitmap (checkerboard) as netpbm file. repeat to flip the selection of tiles</dd> 
<dt><b><b>-r</b></b></dt> 
<dd>write bram data, not cra, to the netpbm file</dd> 
<dt><b><b>-B0</b>,<b>-B1</b>,<b>-B2</b>,<b>-B3</b></b></dt> 
<dd>only include the specified banks in the netpbm file</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>icepack</b>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Ruben Undheim &lt;ruben.undheim@gmail.com&gt; for the Debian project (and may be used by others). <br/>
</p>
