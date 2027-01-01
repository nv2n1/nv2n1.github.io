---
title: "dasdinit(1)"
name: "dasdinit"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dasdinit/"
description: "dasdlist – build an empty DASD image file"
---

<p>dasdlist – build an empty DASD image file</p> <h2>SYNOPSIS</h2>
<p>dasdinit [-v] [-z] [-bz2] [-0] [-lfs] [-a] [-r] [-linux] filename devtype[-model] [volser] [size]</p><p>This manual page documents the dasdinit program.</p><p>dasdlist builds an empty DASD image file</p><h2>PARAMETERS</h2>
<dl> 
<dt><b>filename</b> </dt> 
<dd>name of DASD image file to be created</dd> 
<dt><b>devtype</b> </dt> 
<dd>emulated device type</dd> 
<dt><b>model</b> </dt> 
<dd>emulated device model (optional)</dd> 
<dt><b>volser</b> </dt> 
<dd>volume serial number (1-6 characters) (only if '-r' option not used)</dd> 
<dt><b>size</b> </dt> 
<dd>number of cylinders (for CKD devices) or 512-byte sectors (for FBA devices) (optional if device specified)</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> </dt> 
<dd>display version info and help</dd> 
<dt><b>-z</b> </dt> 
<dd>build compressed DASD image file using zlib</dd> 
<dt><b>-bz2</b> </dt> 
<dd>build compressed DASD image file using bzip2</dd> 
<dt><b>-0</b> </dt> 
<dd>build compressed DASD image file with no compression</dd> 
<dt><b>-lfs</b> </dt> 
<dd>build a large (uncompressed) DASD file (if supported)</dd> 
<dt><b>-a</b> </dt> 
<dd>build DASD image file that includes alternate cylinders (option ignored if size is manually specified)</dd> 
<dt><b>-r</b> </dt> 
<dd>build 'raw' DASD image file (no VOL1 or IPL track)</dd> 
<dt><b>-linux</b> </dt> 
<dd>null track images will look like linux dasdfmt'ed images (3390 device type only)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>/usr/share/doc/hercules/html/hercload.html</b></p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>
