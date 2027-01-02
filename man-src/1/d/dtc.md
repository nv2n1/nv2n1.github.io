---
title: "dtc(1)"
name: "dtc"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dtc/"
description: "dtc – Device Tree Compiler"
---

<p><b>dtc</b> - Device Tree Compiler</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/bin/dtc [options] &lt;input file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Device Tree Compiler, dtc, takes as input a device-tree in a given format and outputs a device-tree in another format for booting kernels on embedded systems. Typically, the input format is &quot;dts&quot;, a human readable source format, and creates a &quot;dtb&quot;, or binary format as output.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>Display help text.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet:</dd>
<dd><b>-q</b> - Suppress warnings. <br/> <b>-qq</b> - Suppress errors. <br/> <b>-qqq</b> - Suppress all.</dd></dl>
<dl> 
<dt><b>-I</b> &lt;input format&gt;</dt> 

<dd>Input formats are:</dd> 
 
<dd><b>dts</b> - device tree source text <br/> <b>dtb</b> - device tree blob <br/> <b>fs</b> - /proc/device-tree style directory</dd></dl>
<dl> 
<dt><b>-o</b> &lt;output file&gt;</dt> 

<dd>Dump the result into a file, instead of stdout.</dd></dl>
<dl> 
<dt><b>-O</b> &lt;output format&gt;</dt> 

<dd>Output formats are:</dd> 
 
<dd><b>dts</b> - device tree source text <br/> <b>dtb</b> - device tree blob <br/> <b>asm</b> - assembler source</dd></dl>
<dl> 
<dt><b>-V</b> &lt;output version&gt;</dt> 

<dd>Blob version to produce. The default is 17 (only relevant for dtb and asm output).</dd></dl>
<dl> 
<dt><b>-d</b> &lt;output dependency file&gt;</dt> 
 
<dt><b>-R</b> &lt;number&gt;</dt> 

<dd>Make space for &lt;number&gt; reserve map entries (only relevant for dtb and asm output).</dd></dl>
<dl> 
<dt><b>-S</b> &lt;bytes&gt;</dt> 

<dd>Make the blob at least &lt;bytes&gt; long (extra space).</dd></dl>
<dl> 
<dt><b>-p</b> &lt;bytes&gt;</dt> 

<dd>Add padding to the blob of &lt;bytes&gt; long (extra space)</dd></dl>
<p><b>-b</b> &lt;number&gt;</p>
<dl> 
 
<dd>Set the physical boot CPU.</dd>
</dl>
<dl> 
<dt><b>-f</b></dt> 

<dd>Force - try to produce output even if the input tree has errors.</dd></dl>
<dl> 
<dt><b>-s</b></dt> 

<dd>Sort nodes and properties before outputting (only useful for comparing trees)</dd></dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>Print DTC version and exit.</dd> 
<dt><b>-H</b> &lt;phandle format&gt;</dt> 

<dd>phandle formats are:</dd> 
 
<dd><b>legacy</b> - &quot;linux,phandle&quot; properties only <br/> <b>epapr</b> - &quot;phandle&quot; properties only <br/> <b>both</b> - Both &quot;linux,phandle&quot; and &quot;phandle&quot; properties</dd></dl> <h2>AUTHOR</h2>
<p><b>dtc</b> was written by David Gibson &lt;david@gibson.dropbear.id.au&gt;. Since April 1, 2006, Jon Loeliger &lt;jdl@jdl.com&gt; assumes maintainership.</p>
<p>This manual page was originally written by Aurélien GÉRÔME &lt;ag@roxor.cx&gt;, for the Debian project (but may be used by others).</p>
<p>This manual page is currently maintained and update it by Héctor Orón &lt;zumbi@debian.org&gt;, for the Debian project.</p>
