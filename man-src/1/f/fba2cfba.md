---
title: "fba2cfba(1)"
name: "fba2cfba"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fba2cfba/"
description: "fba2cfba – copy a FBA dasd file to a compressed FBA DASD file"
---

<p>fba2cfba – copy a FBA dasd file to a compressed FBA DASD file</p> <h2>SYNOPSIS</h2>
<pre><code>fba2cfba [-options] ifile ofile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the fba2cfba program.</p>
<p>fba2cfba copies a FBA DASD file to a compressed FBA DASD file.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>ifile</b>	</dt> 
<dd>input FBA DASD file</dd> 
<dt><b>ofile</b>	</dt> 
<dd>output compressed FBA DASD file</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b> </dt> 
<dd>display program version and quit</dd> 
<dt><b>-h</b> </dt> 
<dd>display help and quit</dd> 
<dt><b>-q</b> </dt> 
<dd>quiet mode, don't display status</dd> 
<dt><b>-r</b> </dt> 
<dd>replace the output file if it exists</dd> 
<dt><b>-blks n</b> </dt> 
<dd>size of output file</dd> 
<dt><b>-z</b> </dt> 
<dd>compress using zlib [default]</dd> 
<dt><b>-bz2</b> </dt> 
<dd>compress using bzip2</dd> 
<dt><b>-0</b> </dt> 
<dd>don't compress track images</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>The Hercules</i> <i>System/370, ESA/390, and z/Architecture Emulator</i> available in <b>/usr/share/doc/hercules/html</b>.</p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>
