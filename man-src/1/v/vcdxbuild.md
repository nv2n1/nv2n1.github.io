---

title: "vcdxbuild(1)"
name: "vcdxbuild"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcdxbuild/"
description: "vcdxbuild – manual page for vcdxbuild 0.7.24"
---

<p> vcdxbuild &#8211; manual page for vcdxbuild 0.7.24</p>
<h2>SYNOPSIS</h2>
<p> <code>vcdxbuild</code> [<i>OPTION</i>&#8230;] <i>&lt;xml-control-file&gt;</i></p>
<h2>DESCRIPTION</h2>
<dl>
<dt><code>-i</code>, <code>--image-type</code>=<i>TYPE</i></dt>
<dd> specify image type for output (default: &#8216;bincue&#8217;)</dd>
<dt><code>-o</code>, <code>--image-option</code>=<i>KEY=VALUE</i></dt>
<dd> specify image option</dd>
<dt><code>-c</code>, <code>--cue-file</code>=<i>FILE</i></dt>
<dd> specify cue file for output (default: &#8216;videocd.cue&#8217;)</dd>
<dt><code>-b</code>, <code>--bin-file</code>=<i>FILE</i></dt>
<dd> specify bin file for output (default: &#8216;videocd.bin&#8217;)</dd>
<dt><code>--cdrdao-file</code>=<i>FILE</i></dt>
<dd> specify cdrdao-style image filename base</dd>
<dt><code>--sector-2336</code></dt>
<dd> use 2336 byte sectors for output</dd>
<dt><code>-T</code>, <code>--create-time</code>=<i>STRING</i></dt>
<dd> specify creation date on files in CD image (default: current date)</dd>
<dt><code>-p</code>, <code>--progress</code></dt>
<dd> show progress</dd>
<dt><code>--dump-dtd</code></dt>
<dd> dump internal DTD to stdout</dd>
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
<p> The full documentation for <code>vcdxbuild</code> is maintained as a Texinfo manual. If the <code>info</code> and <code>vcdxbuild</code> programs are properly installed at your site, the command</p>
<dl>
<dd> <code>info vcdxbuild</code></dd></dl>
<p> should give you access to the complete manual. </p>
