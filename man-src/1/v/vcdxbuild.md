---

title: "vcdxbuild(1)"
name: "vcdxbuild"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcdxbuild/"
description: "vcdxbuild – Builds a VCD/SVCD according to a supplied XML control file"
---

<p>vcdxbuild – Builds a VCD/SVCD according to a supplied XML control file</p> <h2>SYNOPSIS</h2>
<pre><code>vcdxbuild [OPTION...] &lt;xml-control-file&gt;</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-i</b>, <b>--image-type</b>=<i>TYPE</i></dt> 
<dd>specify image type for output (default: 'bincue')</dd> 
<dt><b>-o</b>, <b>--image-option</b>=<i>KEY=VALUE</i></dt> 
<dd>specify image option</dd> 
<dt><b>-c</b>, <b>--cue-file</b>=<i>FILE</i></dt> 
<dd>specify cue file for output (default: 'videocd.cue')</dd> 
<dt><b>-b</b>, <b>--bin-file</b>=<i>FILE</i></dt> 
<dd>specify bin file for output (default: 'videocd.bin')</dd> 
<dt><b>--cdrdao-file</b>=<i>FILE</i></dt> 
<dd>specify cdrdao-style image filename base</dd> 
<dt><b>--sector-2336</b></dt> 
<dd>use 2336 byte sectors for output</dd> 
<dt><b>-T</b>, <b>--create-time</b>=<i>STRING</i></dt> 
<dd>specify creation date on files in CD image (default: current date)</dd> 
<dt><b>-p</b>, <b>--progress</b></dt> 
<dd>show progress</dd> 
<dt><b>--dump-dtd</b></dt> 
<dd>dump internal DTD to stdout</dd> 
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
