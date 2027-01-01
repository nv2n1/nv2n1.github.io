---

title: "lsdvd(1)"
name: "lsdvd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lsdvd/"
description: "lsdvd – read the content info of a DVD"
---

<p>lsdvd – read the content info of a DVD</p> <h2>SYNOPSIS</h2>
<pre><code>lsdvd [ options ] [-t track_number] [dvd path]</code></pre><h2>DESCRIPTION</h2>
<p>An application for reading the contents of a DVD and printing the contents to your terminal and dump for further processing in external applications.</p> <h2>OPTIONS FOR EXTRA INFORMATION</h2>
<dl> 
<dt><b>-a </b></dt> 
<dd>Dump information about audio streams.</dd> 
<dt><b>-d </b></dt> 
<dd>Dump information about cells.</dd> 
<dt><b>-n </b></dt> 
<dd>Dump information about angles (video layers).</dd> 
<dt><b>-c </b></dt> 
<dd>Dump chapter information.</dd> 
<dt><b>-s </b></dt> 
<dd>Dump subpicture information (e.g. subtitles).</dd> 
<dt><b>-P </b></dt> 
<dd>Dump palette information.</dd> 
<dt><b>-v </b></dt> 
<dd>Dump video information.</dd> 
<dt><b>-x </b></dt> 
<dd>Dump all information.  </dd>
</dl> <h2>FORMATTING OPTIONS</h2>
<dl> 
<dt><b>-Oh </b></dt> 
<dd>Dump output human readable (default setting).  </dd> 
<dt><b>-Oj </b></dt> 
<dd>Dump output as JSON.  </dd> 
<dt><b>-Op </b></dt> 
<dd>Dump output as a Perl hash. (Using -p is deprecated).  </dd> 
<dt><b>-Oy </b></dt> 
<dd>Dump output as Python.  </dd> 
<dt><b>-Or </b></dt> 
<dd>Dump output in Ruby format.  </dd> 
<dt><b>-Ox </b></dt> 
<dd>Dump output in XML.  </dd>
</dl> <h2>OTHER OPTIONS</h2>
<dl> 
<dt><b>-h </b></dt> 
<dd>Display help.  </dd> 
<dt><b>-q </b></dt> 
<dd>Quiet output - do not summarize output.  </dd> 
<dt><b>-V </b></dt> 
<dd>Display version information.  </dd>
</dl> <h2>LICENSE</h2>
<p>lsdvd is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; version 2 of the License.</p> <h2>AUTHORS</h2>
<p><b>lsdvd</b> was written by Chris Philips. &lt;acid_kewpie@users.sourceforge.net&gt;</p>
<p>This manual page was written by Moritz Muehlenhoff &lt;jmm@inutil.org&gt; for the Debian GNU/Linux system (but may be used by others).</p>
