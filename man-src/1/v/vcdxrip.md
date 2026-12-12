---

title: "vcdxrip(1)"
name: "vcdxrip"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcdxrip/"
description: "vcdxrip – manual page for vcdxrip 0.7.24"
---

<p> vcdxrip &#8211; manual page for vcdxrip 0.7.24</p>
<h2>SYNOPSIS</h2>
<p> <code>lt-vcdxrip</code> [<i>OPTION</i>&#8230;]</p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>-o</code>, <code>--output-file</code>=<i>FILE</i></dt>
<dd> specify xml file for output (default: &#8216;videocd.xml&#8217;)</dd>
<dt><code>-b</code>, <code>--bin-file</code>[=<i>FILE</i>]</dt>
<dd> set image file as source (default: &#8216;videocd.bin&#8217;)</dd>
<dt><code>-c</code>, <code>--cue-file</code>[=<i>FILE</i>]</dt>
<dd> set &quot;cue&quot; CD-ROM disk image file as source</dd>
<dt><code>-N</code>, <code>--nrg-file</code>[=<i>FILE</i>]</dt>
<dd> set Nero CD-ROM disk image image file as source</dd>
<dt><code>--toc-file</code>[=<i>FILE</i>]</dt>
<dd> set &quot;toc&quot; CD-ROM disk image file as source</dd>
<dt><code>-C</code>, <code>--cdrom-device</code>[=<i>DEVICE</i>]</dt>
<dd> set CDROM device as source</dd>
<dt><code>--sector-2336</code></dt>
<dd> use 2336 byte sector mode for image file</dd>
<dt><code>-i</code>, <code>--input</code>[=<i>FILE</i>]</dt>
<dd> set source and determine if &quot;bin&quot; image or device</dd>
<dt><code>--no-ext-psd</code></dt>
<dd> ignore /EXT/PSD_X.VCD</dd>
<dt><code>--no-command-comment</code></dt>
<dd> Don&#8217;t include command name as a comment</dd>
<dt><code>--norip</code></dt>
<dd> only extract XML structure</dd>
<dt><code>--nofiles</code></dt>
<dd> don&#8217;t extract files</dd>
<dt><code>--nosequences</code></dt>
<dd> don&#8217;t extract sequences</dd>
<dt><code>--nosegments</code></dt>
<dd> don&#8217;t extract segment play items</dd>
<dt><code>-p</code>, <code>--progress</code></dt>
<dd> show progress</dd>
<dt><code>-t</code>, <code>--track</code>=<i>INT</i></dt>
<dd> rip only this track</dd>
<dt><code>-T</code>, <code>--notrack</code>=<i>INT</i></dt>
<dd> do not rip this track</dd>
<dt><code>--filename-encoding</code>=<i>STRING</i></dt>
<dd> use given charset encoding for filenames instead of UTF8</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> be verbose</dd>
<dt><code>-q</code>, <code>--quiet</code></dt>
<dd> show only critical messages</dd>
<dt><code>--gui</code></dt>
<dd> enable GUI mode</dd>
<dt><code>-V</code>, <code>--version</code></dt>
<dd> display version and copyright information and exit</dd></dl>
<h3>Help options:</h3>
<dl>
<dt>-?, <code>--help</code></dt>
<dd> Show this help message</dd>
<dt><code>--usage</code></dt>
<dd> Display brief usage message</dd></dl>
<h2>AUTHOR</h2>
<p> Written by Herbert Valerio Riedel and Rocky Bernstein. </p>
<p> <a rel="nofollow" href="http://www.gnu.org/software/vcdimager/">http://www.gnu.org/software/vcdimager/</a></p>
<h2>COPYRIGHT</h2>
<p> Copyright &#169; 2000-2003 Herbert Valerio Riedel &lt;hvr [at] gnu.org&gt;</p>
<dl>
<dd> 2003 Rocky Bernstein &lt;rocky [at] panix.com&gt;</dd></dl>
<p> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<h2>SEE ALSO</h2>
<p> The full documentation for <code>vcdxrip</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>vcdxrip</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info vcdxrip</code></dd></dl>
<p> should give you access to the complete manual. </p>
