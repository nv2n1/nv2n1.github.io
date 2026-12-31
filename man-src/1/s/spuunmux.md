---

title: "spuunmux(1)"
name: "spuunmux"
section: "1"
letter: "s"
url: "/docs/linux/man/1-spuunmux/"
description: "spuunmux – demultiplexes subtitles from an existing mpeg2 program stream"
---

<p>spuunmux – demultiplexes subtitles from an existing mpeg2 program stream</p> <h2>SYNOPSIS</h2>
<pre><code>spuunmux [ input file ] [ input file ... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>spuunmux</b> demultiplexes subtitles from an existing mpeg2 program stream</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o </b><i>name</i><b></b></dt> 
<dd>base name for script and images. Defaults to <i>sub</i>.</dd> 
<dt><b>-v </b><i>level</i><b></b></dt> 
<dd>verbosity level. <i>sub</i>. Defaults to <i>0</i>.</dd> 
<dt><b>-f</b></dt> 
<dd>resize images to full size, which is 720x480 for NTSC, 720x576 for PAL.</dd> 
<dt><b>-F PAL|NTSC</b></dt> 
<dd>specifies the video format, which is used to compute the dimensions of full size for -f.</dd> 
<dt><b>-s </b><i>stream</i><b></b></dt> 
<dd>number of the substream to extract. Defaults to <i>0</i>.</dd> 
<dt><b>-p </b><i>file</i><b></b></dt> 
<dd>name of file with dvd palette. If palette file ends with .rgb, treated as a RGB else as a YCbCr color</dd> 
<dt><b>-h</b></dt> 
<dd>print this help</dd> 
<dt><b>-V</b></dt> 
<dd>print version number</dd>
</dl> <h2>USAGE</h2>
<p><b>spuunmux</b> inputfile1 inputfile2</p>
<p>demultiplexes subtitles from an existing mpeg2 program stream. To use stdin for demultiplexing, use - for the inputfile:</p>
<p>play_cell GoldFinger.iso 1 1 6 | <b>spuunmux</b> -</p> <h2>CAVEATS</h2>
<p>None.</p> <h2>BUGS</h2>
<p>None.</p> <h2>AUTHOR</h2>
<p>MarcLeemanThis manual page was written by Marc Leeman &lt;marc.leeman@gmail.com&gt;, for the Debian GNU/Linux system (but may be used by others). &lt;marc.leeman@gmail.com&gt; MarcLeeman2016Marc Leeman</p>
