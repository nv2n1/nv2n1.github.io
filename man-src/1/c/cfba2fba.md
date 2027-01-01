---
title: "cfba2fba(1)"
name: "cfba2fba"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cfba2fba/"
description: "cfba2fba – copy a compressed FBA DASD file to a plain FBA DASD file"
---

<p>cfba2fba – copy a compressed FBA DASD file to a plain FBA DASD file</p> <h2>SYNOPSIS</h2>
<pre><code>cfba2fba [-options] ifile [sf=sfile] ofile</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents the cfba2fba program.</p>
<p>cfba2fba copies a compressed FBA file to a FBA file.</p> <h2>PARAMETERS</h2>
<dl> 
<dt><b>ifile</b>	</dt> 
<dd>input compressed FBA DASD file</dd> 
<dt><b>sfile</b>	</dt> 
<dd>input compressed FBA shadow file (optional)</dd> 
<dt><b>ofile</b>	</dt> 
<dd>output fba dasd file</dd>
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
<dt><b>-lfs</b> </dt> 
<dd>create single large output file</dd> 
<dt><b>-blks n</b> </dt> 
<dd>size of output file</dd>
</dl> <h2>SEE ALSO</h2>
<p>The programs are documented fully by <i>The Hercules</i> <i>System/370, ESA/390, and z/Architecture Emulator</i> available in <b>/usr/share/doc/hercules/html</b>.</p> <h2>AUTHOR</h2>
<p>Hercules was created by Roger Bowler and is maintained by Jay Maynard. Jan Jaeger designed and implemented many of the advanced features of Hercules, including dynamic reconfiguration, integrated console, interpretive execution, and z/Architecture support.</p>
<p>This manual page was written by Peter De Schrijver p2@debian.org for the <b>Debian GNU/Linux</b> system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GPL.</p>
