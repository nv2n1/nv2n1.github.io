---

title: "iso-info(1)"
name: "iso-info"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iso-info/"
description: "iso-info – shows Information about an ISO 9660 image"
---

<p>iso-info – shows Information about an ISO 9660 image</p> <h2>SYNOPSIS</h2>
<pre><code>iso-info [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><b>-d</b>, <b>--debug</b>=<i>UINT</i></dt> 
<dd>Set debugging to LEVEL</dd> 
<dt><b>-i</b>, <b>--input</b>[=<i>FILE</i>]</dt> 
<dd>Filename to read ISO-9960 image from</dd> 
<dt><b>-f</b></dt> 
<dd>Generate output similar to 'find . <b>-print</b>'</dd> 
<dt><b>-l</b>, <b>--iso9660</b></dt> 
<dd>output similar to 'ls <b>-lR</b>' for an ISO 9660 fs</dd> 
<dt><b>-U</b>, <b>--udf</b></dt> 
<dd>output similar to 'ls <b>-lR</b>' for a UDF fs</dd> 
<dt><b>--no-header</b></dt> 
<dd>Don't display header and copyright (for regression</dd> 
<dt><b>--no-joliet</b></dt> 
<dd>Don't use Joliet-extension information</dd> 
<dt><b>--no-rock-ridge</b></dt> 
<dd>Don't use Rock-Ridge-extension information</dd> 
<dt><b>--no-xa</b></dt> 
<dd>Don't use XA-extension information</dd> 
<dt><b>-r</b> <b>--show-rock-ridge</b> UINT Show if image uses Rock-Ridge extensions</dt> 
<dd>A maximum of UINT files will be considered. Use 0 for all files.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Don't produce warning output</dd> 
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
<p><a href="/docs/linux/man/1-cd-info/">cd-info</a>(1) for information about an ISO-9660 image. <a href="/docs/linux/man/1-cd-read/">cd-read</a>(1) to read portions of an ISO 9660 image.</p>
