---
title: "parse-edid(1)"
name: "parse-edid"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parse-edid/"
description: "get-edid, parse-edid – read-edid tools to retrieve and interpret monitor specifications using the VESA VBE DDC protocol"
---

<p>get-edid, parse-edid – read-edid tools to retrieve and interpret monitor specifications using the VESA VBE DDC protocol</p> <h2>SYNOPSIS</h2>
<pre><code>get-edid [OPTIONS] | parse-edid
get-edid [OPTIONS] &gt; filename
parse-edid &lt; filename</code></pre><h2>DESCRIPTION</h2>
<p>The <i>read-edid</i> utility comprises two tools: <b>get-edid</b> and <b>parse-edid</b>.</p>
<p><b>get-edid</b> uses real mode calls to perform Data Display Channel (DDC) transfers, or Linux i2c calls to perform Enhanced DDC transfers to retrieve information from monitors, including identification strings, supported sync ranges, available video modes, and video mode parameters. Such information can be useful for configuring X Window System servers in certain cases.</p>
<p><b>get-edid</b> returns the raw Extended Display Identification Data (EDID) block directly from the monitor, so the <b>parse-edid</b> command is available to interpret it and generate a human-readable block of text information that can also be included in a X11 xorg.conf file.</p>
<p>Generally the output of <b>get-edid</b> is piped directly to <b>parse-edid</b>.</p>
<p>New in version 3.0.0, <b>get-edid</b> takes a few options.</p>
<dl> 
<dt><b>-b </b><i>BUS</i>, <b>--bus </b><i>BUS</i></dt> 
<dd>only scan the i2c bus <i>BUS</i> (if built with i2c support)</dd> 
<dt><b>-c</b>, <b>--classiconly</b></dt> 
<dd>only use the older VBE interface (if built with i2c and VBE support)</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display a basic help message</dd> 
<dt><b>-i</b>, <b>--i2conly</b></dt> 
<dd>only use the newer i2c interface (if built with i2c and VBE support)</dd> 
<dt><b>-m </b><i>NUM</i>, <b>--monitor </b><i>NUM</i></dt> 
<dd>try to return information about monitor number <i>NUM</i> (VBE only)</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>do not output messages over stderr</dd>
</dl>
<p><b>parse-edid</b> still does not take any options. <b>--help</b> will show you which options your build of <i>read-edid</i> supports.</p> <h2>AUTHOR</h2>
<p><i>read-edid</i> is originally the work of John Fremlin and others. Since 1.4.2, the new maintainer and programmer has been Matthew Kern. Nearly all of the code for this project, as well as this manual page, has been rewritten for 3.0.0 by Matthew Kern. See AUTHORS for more details.</p> <h2>SEE ALSO</h2>
<p>Matthew Kern's <i>read-edid</i> website at &lt;http://polypux.org/projects/read-edid&gt;</p>
