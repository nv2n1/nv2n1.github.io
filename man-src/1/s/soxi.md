---

title: "soxi(1)"
name: "soxi"
section: "1"
letter: "s"
url: "/docs/linux/man/1-soxi/"
description: "SoXI_ng – Sound eXchange Information, display sound file metadata"
---

<p>SoXI_ng – Sound eXchange Information, display sound file metadata</p> <h2>SYNOPSIS</h2>
<pre><code>soxi_ng [-V[level]] [-T]
    [-t|-r|-c|-s|-d|-D|-b|-B|-p|-e|-a]
    infile1 ...</code></pre><h2>DESCRIPTION</h2>
<p>Displays information from the header of a given audio file or files. Supported audio file types are listed and described in <b>soxformat_ng</b>(7). Note however, that <b>soxi_ng</b> is intended for use only with audio files with a self-describing header.</p>
<p>By default, as much information as is available is shown. An option may be given to select just a single piece of information (perhaps for use in a script or batch file).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Set verbosity. See <b>sox_ng</b>(1) for details.</dd> 
<dt><b>-T</b></dt> 
<dd>Used with multiple files; changes the behavior of <b>-s</b>, <b>-d</b> and <b>-D</b> to display the total across all given files. Note that when used with <b>-s</b> with files with different sampling rates, this is of questionable value.</dd> 
<dt><b>-t</b></dt> 
<dd>Show detected file type.</dd> 
<dt><b>-r</b></dt> 
<dd>Show sample-rate.</dd> 
<dt><b>-c</b></dt> 
<dd>Show number of channels.</dd> 
<dt><b>-s</b></dt> 
<dd>Show number of samples (0 if unavailable).</dd> 
<dt><b>-d</b></dt> 
<dd>Show duration in hours, minutes and seconds (0 if unavailable). Equivalent to number of samples divided by the sample-rate.</dd> 
<dt><b>-D</b></dt> 
<dd>Show duration in seconds (0 if unavailable).</dd> 
<dt><b>-b</b></dt> 
<dd>Show number of bits per sample (0 if not applicable).</dd> 
<dt><b>-B</b></dt> 
<dd>Show the bitrate averaged over the whole file (0 if unavailable).</dd> 
<dt><b>-p</b></dt> 
<dd>Show estimated sample precision in bits.</dd> 
<dt><b>-e</b></dt> 
<dd>Show the name of the audio encoding.</dd> 
<dt><b>-a</b></dt> 
<dd>Show file comments (annotations) if available.</dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs found in this version of SoX to the mailing list (sox-ng@groups.io)</p> <h2>SEE ALSO</h2>
<p><b>sox_ng</b>(1), <b>soxformat_ng</b>(7), <b>libsox_ng</b>(3)</p>
<p>The SoX web site at https://codeberg.org/sox_ng</p> <h2>LICENSE</h2>
<p>Copyright 2008-2013 by Chris Bagwell and SoX and SoX Contributors.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHORS</h2>
<p>Chris Bagwell (cbagwell@users.sourceforge.net). Other authors and contributors are listed in the ChangeLog file that is distributed with the source code.</p>
