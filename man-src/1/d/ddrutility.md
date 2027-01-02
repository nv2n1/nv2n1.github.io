---
title: "ddrutility(1)"
name: "ddrutility"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddrutility/"
description: "ddrutility – Tool set to aid in data recovery"
---

<p>ddrutility – Tool set to aid in data recovery</p> <h2>SYNOPSIS</h2>
<pre><code>ddrutility [options]</code></pre><h2>DESCRIPTION</h2>
<p>ddrutility - Tool set to aid in data recovery</p>
<p>Ddrutility is a toolset designed to help aid in data recovery using GNU ddrescue. It contains the following programs:</p>
<p>Ddru_findbad - Utility for finding what files are related to bad sectors. For more info on ddru_findbad, try 'ddru_findbad <b>--help</b>'.</p>
<p>Ddru_ntfsbitmap - Utility to extract the bitmap file from a NTFS partition, and then create a domain log file to use with ddrescue that would only recover the used portion of the partition. For more info on ddru_ntfsbitmap, try 'ddru_ntfsbitmap <b>--help</b>'.</p>
<p>Ddru_ntfsfindbad - Utility for NTFS partitions to find which files are related to bad sectors in a ddrescue log file. You should use this for NTFS partitions in place of the original ddru_findbad. For more info on ddru_ntfsfindbad, try 'ddru_ntfsfindbad <b>--help</b>'.</p>
<p>Ddru_diskutility - Advanced LINUX ONLY utility that can perform several different functions on a disk, using some direct pass-through disk commands. For more info on ddru_diskutility, try 'ddru_diskutility <b>--help</b>'.</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help and exit</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to maximus57@hotmail.com <br/> Or better yet, report bugs at the project home page <br/> Ddrutility homepage: http://sourceforge.net/projects/ddrutility/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 Scott Dwyer. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddrutility</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddrutility</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrutility</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
