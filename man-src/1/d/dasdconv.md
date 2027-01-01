---
title: "dasdconv(1)"
name: "dasdconv"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dasdconv/"
description: "DASDCONV – convert a CKD disk image from HDR-30 to AWSCKD format"
---

<p>DASDCONV – convert a CKD disk image from HDR-30 to AWSCKD format</p> <h2>SYNOPSIS</h2>
<pre><code>dasdconv [-r] [-lfs] [-q] infile outfile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the dasdconv program.</p>
<p>dasdconv converts a CKD disk image from HDR-30 format to AWSCKD format.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>infile</b></dt> 
<dd>input ckd dasd file in HDR-30 format</dd> 
<dt><b>outfile</b></dt> 
<dd>output ckd dasd file in AWSCKD format. If the image is bigger then 2GB multiple files will creates with names suffixed _1, _2, etc.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Overwrite the existing outfile. By default no files will be overwritten.</dd> 
<dt><b>-lfs</b></dt> 
<dd>Output CKD file will be a single file even if it exceeds 2GB in size.</dd> 
<dt><b>-q</b></dt> 
<dd>Quiet</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>The Hercules</i> <i>System/370, ESA/390, and z/Architecture Emulator</i> available in <b>/usr/share/doc/hercules/html</b>.</p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>
