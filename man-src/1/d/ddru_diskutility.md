---
title: "ddru_diskutility(1)"
name: "ddru_diskutility"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddru_diskutility/"
description: "ddru_diskutility – Part of the ddrutility tool set."
---

<p>ddru_diskutility – Part of the ddrutility tool set.</p> <h2>SYNOPSIS</h2>
<pre><code>ddru_diskutility [options] &lt;source_disk&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ddru_diskutility - Part of the ddrutility tool set Multi-purpose tool that uses direct passthrough commands to perform actions on the source disk</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help and exit</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Show additional information</dd> 
<dt><b>-b</b>, <b>--sectorsize</b> &lt;bytes&gt;</dt> 
<dd>Sets sector size (default=512)</dd> 
<dt><b>-B</b>, <b>--binary</b></dt> 
<dd>output some results in binary</dd> 
<dt><b>-c</b>, <b>--clustersize</b> &lt;sectors&gt;</dt> 
<dd>Number of sectors per block (default=1)</dd> 
<dt><b>-d</b>, <b>--direct</b></dt> 
<dd>Use direct I/O</dd> 
<dt><b>-p</b>, <b>--sgpt</b></dt> 
<dd>Use SCSI passthrough commands</dd> 
<dt><b>-P</b>, <b>--sgptata</b></dt> 
<dd>Use ATA passthrough commands</dd> 
<dt><b>-i</b>, <b>--inputoffset</b> &lt;bytes&gt;</dt> 
<dd>Input read offset in bytes</dd> 
<dt><b>-I</b>, <b>--inquiry</b></dt> 
<dd>Show device information</dd> 
<dt><b>-s</b>, <b>--readsize</b> &lt;bytes&gt;</dt> 
<dd>Size to be read in bytes</dd> 
<dt><b>-r</b>, <b>--readsector</b> &lt;sector&gt;</dt> 
<dd>Reads block of sectors starting at &lt;sector&gt;</dd> 
<dt><b>-l</b>, <b>--readlong28</b> &lt;sector&gt;</dt> 
<dd>Performs old readlong command</dd> 
<dt><b>-L</b>, <b>--readlong48</b> &lt;sector&gt;</dt> 
<dd>Performs readlong extended command</dd> 
<dt><b>-g</b>, <b>--readlongbest</b> &lt;count&gt;</dt> 
<dd>Peforms multiple readlongs and shows average</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to maximus57@hotmail.com <br/> Or better yet, report bugs at the project home page <br/> Ddrutility homepage: http://sourceforge.net/projects/ddrutility/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Scott Dwyer. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddru_diskutility</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddru_diskutility</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrutility</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
