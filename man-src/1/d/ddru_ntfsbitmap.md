---
title: "ddru_ntfsbitmap(1)"
name: "ddru_ntfsbitmap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddru_ntfsbitmap/"
description: "ddru_ntfsbitmap – Reads the bitmap file from a NTFS partition"
---

<p>ddru_ntfsbitmap – Reads the bitmap file from a NTFS partition</p> <h2>SYNOPSIS</h2>
<pre><code>ddru_ntfsbitmap [options] &lt;source_disk&gt; &lt;output_logfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p>ddru_ntfsbitmap - Part of the ddrutility tool set Reads the bitmap file from a NTFS partition and creates a domain logfile to use with GNU ddrescue so that only the used portion of the partition is recovered.</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version and exit</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help and exit</dd> 
<dt><b>-D</b>, <b>--debug</b></dt> 
<dd>Turn on debugging and create a debug file</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Show additional information</dd> 
<dt><b>-g</b>, <b>--mingap</b> &lt;clusters&gt;</dt> 
<dd>Minimum gap size for unused space (default 0)</dd> 
<dt><b>-i</b>, <b>--inputoffset</b> &lt;bytes&gt;</dt> 
<dd>Set input offset (partition offset)</dd> 
<dt><b>-o</b>, <b>--options</b></dt> 
<dd>&lt;&quot;options&quot;&gt; Options to pass to ddrescue, use quotes</dd> 
<dt><b>-m</b>, <b>--mftdomain</b> &lt;file&gt;</dt> 
<dd>Create an additional domain file for the MFT</dd> 
<dt><b>-r</b>, <b>--restart</b></dt> 
<dd>Delete all output files and start over</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to maximus57@hotmail.com <br/> Or better yet, report bugs at the project home page <br/> Ddrutility homepage: http://sourceforge.net/projects/ddrutility/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015 Scott Dwyer. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddru_ntfsbitmap</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddru_ntfsbitmap</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrutility</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
