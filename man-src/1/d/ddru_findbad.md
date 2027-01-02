---
title: "ddru_findbad(1)"
name: "ddru_findbad"
section: "1"
letter: "d"
url: "/docs/linux/man/1-ddru_findbad/"
description: "ddru_findbad – Part of the ddrutility tool set."
---

<p>ddru_findbad – Part of the ddrutility tool set.</p> <h2>SYNOPSIS</h2>
<pre><code>ddru_findbad &lt;target&gt; &lt;logfile&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>ddru_findbad - Part of the ddrutility tool set</p>
<p>Ddru_findbad is meant to be a compliment to gnuddrescue. It tries to find which files are related to the bad sectors.</p> <h3>OPTIONS:</h3>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show help</dd> 
<dt><b>-o</b>, <b>--output</b> &lt;file&gt;</dt> 
<dd>Results files base name, default is results</dd> 
<dt><b>-w</b>, <b>--loopwait</b> &lt;seconds&gt;</dt> 
<dd>Number of seconds to wait before doing loop commands</dd> 
<dt><b>-s</b>, <b>--sectorsize</b> &lt;bytes&gt;</dt> 
<dd>Sector size, default is 512</dd> 
<dt><b>-a</b>, <b>--autooff</b></dt> 
<dd>Allows manual control of partition types</dd> 
<dt><b>-m</b>, <b>--moreinfo</b></dt> 
<dd>Puts lots of extra data in the long results (slow)</dd> 
<dt><b>-e</b>, <b>--extraoutput</b></dt> 
<dd>Produces more types of output files (really slow)</dd> 
<dt><b>-q</b>, <b>--quick</b></dt> 
<dd>Only check first and last sector of each group</dd> 
<dt><b>-Q</b>, <b>--quickntfs</b></dt> 
<dd>Quick with special NTFS processing</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to maximus57@hotmail.com <br/> Or better yet, report them at the project home page: http://sourceforge.net/projects/ddrutility/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2014 Scott Dwyer. License GPLv3+: GNU GPL version 3 or later &lt;http://gnu.org/licenses/gpl.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>ddru_findbad</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>ddru_findbad</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info ddrutility</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
