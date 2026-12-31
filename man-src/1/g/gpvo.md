---

title: "gpvo(1)"
name: "gpvo"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpvo/"
description: "gpvo – GNU PIC object file viewer"
---

<p>gpvo – GNU PIC object file viewer</p> <h2>SYNOPSIS</h2>
<pre><code>gpvo [options] file</code></pre><h2>WARNING</h2>
<p>The information in this man page is an extract from the full documentation of gputils and is limited to the meaning of the options. For complete and current documentation, refer to &quot;gputils.ps&quot; located in the gputils docs directory.</p> <h2>DESCRIPTION</h2>
<p><b>gpvo</b> is an COFF object file viewer for Microchip (TM) PIC (TM) micro-controllers. COFF files are relocatable objects output from gpasm. <b>gpvo</b> is part of gputils. Check the <b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1) manpage for details on other GNU PIC utilities.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>Display binary data.</dd> 
<dt><b>-c</b>, <b>--mnemonics</b></dt> 
<dd>Decode special mnemonics.</dd> 
<dt><b>-f</b>, <b>--file</b></dt> 
<dd>Display file header.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show the usage message and exit.</dd> 
<dt><b>-n</b>, <b>--no-names</b></dt> 
<dd>Suppress filenames.</dd> 
<dt><b>-s</b>, <b>--section</b></dt> 
<dd>Display sections.</dd> 
<dt><b>--strict-options</b></dt> 
<dd>If this is set, then an option may not be parameter of an another option. For example: -x --symbol</dd> 
<dt><b>-t</b>, <b>--symbol</b></dt> 
<dd>Display symbol table.</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Show the version information and exit.</dd> 
<dt><b>-x FILE</b>,<b> --export FILE</b></dt> 
<dd>Export the external symbols.</dd> 
<dt><b>-y</b>, <b>--extended</b></dt> 
<dd>Enable 18xx extended mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gputils/">gputils</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Craig Franklin &lt;craigfranklin@users.sourceforge.net&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002, 2003, 2004, 2005 Craig Franklin</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
