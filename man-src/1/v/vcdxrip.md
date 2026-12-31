---

title: "vcdxrip(1)"
name: "vcdxrip"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcdxrip/"
description: "vcdxrip – Reverses the process for a given VCD or SVCD disc"
---

<p>vcdxrip – Reverses the process for a given VCD or SVCD disc</p> <h2>SYNOPSIS</h2>
<pre><code>vcdxrip [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>specify xml file for output (default: 'videocd.xml')</dd> 
<dt><b>-b</b>, <b>--bin-file</b>[=<i>FILE</i>]</dt> 
<dd>set image file as source (default: 'videocd.bin')</dd> 
<dt><b>-c</b>, <b>--cue-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;cue&quot; CD-ROM disk image file as source</dd> 
<dt><b>-N</b>, <b>--nrg-file</b>[=<i>FILE</i>]</dt> 
<dd>set Nero CD-ROM disk image image file as source</dd> 
<dt><b>--toc-file</b>[=<i>FILE</i>]</dt> 
<dd>set &quot;toc&quot; CD-ROM disk image file as source</dd> 
<dt><b>-C</b>, <b>--cdrom-device</b>[=<i>DEVICE</i>]</dt> 
<dd>set CDROM device as source</dd> 
<dt><b>--sector-2336</b></dt> 
<dd>use 2336 byte sector mode for image file</dd> 
<dt><b>-i</b>, <b>--input</b>[=<i>FILE</i>]</dt> 
<dd>set source and determine if &quot;bin&quot; image or device</dd> 
<dt><b>--no-ext-psd</b></dt> 
<dd>ignore <i>/EXT/PSD_X.VCD</i></dd> 
<dt><b>--no-command-comment</b></dt> 
<dd>Don't include command name as a comment</dd> 
<dt><b>--norip</b></dt> 
<dd>only extract XML structure</dd> 
<dt><b>--nofiles</b></dt> 
<dd>don't extract files</dd> 
<dt><b>--nosequences</b></dt> 
<dd>don't extract sequences</dd> 
<dt><b>--nosegments</b></dt> 
<dd>don't extract segment play items</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>show progress</dd> 
<dt><b>-t</b>, <b>--track</b>=<i>INT</i></dt> 
<dd>rip only this track</dd> 
<dt><b>-T</b>, <b>--notrack</b>=<i>INT</i></dt> 
<dd>do not rip this track</dd> 
<dt><b>--filename-encoding</b>=<i>STRING</i></dt> 
<dd>use given charset encoding for filenames instead of UTF8</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>be verbose</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>show only critical messages</dd> 
<dt><b>--gui</b></dt> 
<dd>enable GUI mode</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Herbert Valerio Riedel and Rocky Bernstein.</p>
<p>http://www.gnu.org/software/vcdimager/</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2000-2003 Herbert Valerio Riedel &lt;hvr@gnu.org&gt;</p>
<dl> 
 
<dd>2003 Rocky Bernstein &lt;rocky@gnu.org&gt;</dd>
</dl>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
