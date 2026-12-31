---

title: "gpstrip(1)"
name: "gpstrip"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpstrip/"
description: "gpstrip – discard symbols from object file"
---

<p>gpstrip – discard symbols from object file</p> <h2>SYNOPSIS</h2>
<pre><code>gpstrip [options] [file(s)]</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of gputils and is limited to the meaning of the options. For complete and current documentation, refer to &quot;gputils.ps&quot; located in the gputils docs directory.</p> <h2>DESCRIPTION</h2>
<p><b>gpstrip</b> discards symbols from GNU PIC object files. <b>gpstrip</b> is part of gputils. Check the <b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1) manpage for details on other GNU PIC utilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b>, <b>--strip-debug</b></dt> 
<dd>Strip debug symbols.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>-k SYMBOL</b>,<b> --keep-symbol SYMBOL</b></dt> 
<dd>Keep symbol.</dd> 
<dt><b>-n SYMBOL</b>,<b> --strip-symbol SYMBOL</b></dt> 
<dd>Remove symbol.</dd> 
<dt><b>-o FILE</b>,<b> --output FILE</b></dt> 
<dd>Alternate name of output file.</dd> 
<dt><b>-p</b>, <b>--preserve-dates</b></dt> 
<dd>Preserve dates.</dd> 
<dt><b>-r SECTION</b>,<b> --remove-section SECTION</b></dt> 
<dd>Remove section.</dd> 
<dt><b>--strict-options</b></dt> 
<dd>If this is set, then an option may not be parameter of an another option. For example: -o --version</dd> 
<dt><b>-s</b>, <b>--strip-all</b></dt> 
<dd>Remove all symbols.</dd> 
<dt><b>-u</b>, <b>--strip-unneeded</b></dt> 
<dd>Strip symbols not need for relocations.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version information and exit.</dd> 
<dt><b>-V</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-x</b>, <b>--discard-all</b></dt> 
<dd>Remove non-global symbols.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Craig Franklin &lt;craigfranklin@users.sourceforge.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005 Craig Franklin</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
