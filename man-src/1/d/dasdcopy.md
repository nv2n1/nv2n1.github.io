---
title: "dasdcopy(1)"
name: "dasdcopy"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dasdcopy/"
description: "dasdcopy – copy a DASD file to another DASD file"
---

<p>dasdcopy – copy a DASD file to another DASD file</p> <h2>SYNOPSIS</h2>
<pre><code>dasdcopy [-v] [-h] [-q] [-r] [-z] [-bz2] [-0] [-a] [-lfs] [-blks n] [-cyls n] [-o type] ifile [sf=sfile] ofile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the dasdcopy program.</p>
<p>dasdcopy copies a DASD file to another DASD file.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>ifile</b></dt> 
<dd>input FBA DASD file</dd> 
<dt><b>sfile</b></dt> 
<dd>input compressed FBA shadow file (optional)</dd> 
<dt><b>ofile</b></dt> 
<dd>output compressed FBA DASD file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>display program version and quit</dd> 
<dt><b>-h</b></dt> 
<dd>display help and quit</dd> 
<dt><b>-q</b></dt> 
<dd>quiet mode, don't display status</dd> 
<dt><b>-r</b></dt> 
<dd>replace the output file if it exists</dd> 
<dt><b>-blks n</b></dt> 
<dd>size of output FBA file</dd> 
<dt><b>-cyls n</b></dt> 
<dd>size of output CKD file</dd> 
<dt><b>-z</b></dt> 
<dd>compress using output zlib [default]</dd> 
<dt><b>-bz2</b></dt> 
<dd>compress using output bzip2</dd> 
<dt><b>-0</b></dt> 
<dd>don't compress output</dd> 
<dt><b>-a</b></dt> 
<dd>output ckd file will have alternate cylinders</dd> 
<dt><b>-lfs</b></dt> 
<dd>output ckd file will be a single file even if it exceeds 2GB in size</dd> 
<dt><b>-o type</b></dt> 
<dd>output file type (CKD, CCKD, FBA, CFBA)</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>The Hercules</i> <i>System/370, ESA/390, and z/Architecture Emulator</i> available in <b>/usr/share/doc/hercules/html</b>.</p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>
