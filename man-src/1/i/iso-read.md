---

title: "iso-read(1)"
name: "iso-read"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iso-read/"
description: "iso-read – reads portions of an ISO 9660 image"
---

<p>iso-read – reads portions of an ISO 9660 image</p> <h2>SYNOPSIS</h2>
<pre><code>iso-read [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b>=<i>INT</i></dt> 
<dd>Set debugging to LEVEL.</dd> 
<dt><b>-i</b>, <b>--image</b>=<i>FILE</i></dt> 
<dd>Read from ISO-9660 image. This option is mandatory</dd> 
<dt><b>-e</b>, <b>--extract</b>=<i>FILE</i></dt> 
<dd>Extract FILE from ISO-9660 image. This option is mandatory.</dd> 
<dt><b>-k</b>, <b>--ignore</b></dt> 
<dd>Ignore read error(s), i.e. keep going</dd> 
<dt><b>--no-header</b></dt> 
<dd>Don't display header and copyright (for regression testing)</dd> 
<dt><b>-o</b>, <b>--output-file</b>=<i>FILE</i></dt> 
<dd>Output file. This option is mandatory.</dd> 
<dt><b>-U</b> <b>--udf</b></dt> 
<dd>Contents are in UDF format</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and copyright information and exit</dd>
</dl> <h3>Help options:</h3>
<dl> 
<dt>-?, <b>--help</b></dt> 
<dd>Show this help message</dd> 
<dt><b>--usage</b></dt> 
<dd>Display brief usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>Rocky Bernstein &lt;rocky@gnu.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2005, 2007-2008, 2011-2015, 2017, 2025 R. Bernstein <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. Have driver: GNU/Linux ioctl and MMC driver Have driver: cdrdao (TOC) disk image driver Have driver: bin/cuesheet disk image driver Have driver: Nero NRG disk image driver No CD-ROM device found.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-iso-info/">iso-info</a>(1) for information about an ISO-9660 image. <a href="/docs/linux/man/1-cd-read/">cd-read</a>(1) to read portions of an ISO 9660 image.</p>
