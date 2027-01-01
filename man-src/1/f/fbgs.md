---

title: "fbgs(1)"
name: "fbgs"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fbgs/"
description: "fbgs – Poor man's PostScript/pdf viewer for the linux framebuffer console."
---

<p>fbgs – Poor man's PostScript/pdf viewer for the linux framebuffer console.</p> <h2>SYNOPSIS</h2>
<pre><code>fbgs [-l|-xl|-xxl|-r n] [-c] [-b] [-p password] [--fp number] [--lp number] [fbi options] file</code></pre><h2>DESCRIPTION</h2>
<p><b>Fbgs</b> is a simple wrapper script which takes a <i>PostScript</i> (PS) or <i>Portable</i> <i>Document Format</i> (PDF) file as input, renders the pages using <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1) - GhostScript - into a temporary directory and finally calls <b><a href="/docs/linux/man/1-fbi/">fbi</a></b>(1) to display them.</p> <h2>OPTIONS</h2>
<p><b>Fbgs</b> understands all <b><a href="/docs/linux/man/1-fbi/">fbi</a></b>(1) options (they are passed through), except: store, list, text, (no)comments, e, (no)edit, (no)backup, (no)preserve, (no)readahead, cachemem, blend.</p>
<p>Additionally you can specify:</p>
<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Print usage info (overwrites fbi option).</dd> 
<dt><b>-b, --bell</b></dt> 
<dd>Emit a beep when the document is ready.</dd> 
<dt><b>-c, --color</b></dt> 
<dd>To render the pages in color (default is N&amp;B).</dd> 
<dt><b>-l</b></dt> 
<dd>To get the pages rendered with 100 dpi (default is 75).</dd> 
<dt><b>-xl</b></dt> 
<dd>To get the pages rendered with 120 dpi.</dd> 
<dt><b>-xxl</b></dt> 
<dd>To get the pages rendered with 150 dpi.</dd> 
<dt><b>-r</b><i> n</i><b>, --resolution</b><i> n</i></dt> 
<dd>To get the pages rendered with <i>n</i> dpi (overwrites fbi option).</dd> 
<dt><b>-fp</b><i> number</i><b>, --firstpage</b><i> number</i></dt> 
<dd>Begins interpreting on the designated page of the document.</dd> 
<dt><b>-lp</b><i> number</i><b>, --lastpage</b><i> number</i></dt> 
<dd>Stops interpreting after the designated page of the document.</dd> 
<dt><b>-p</b><i> password</i><b>, --password</b><i> password</i></dt> 
<dd>You can use this option if your PDF file requires a <i>password</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-fbi/">fbi</a></b>(1), <b><a href="/docs/linux/man/1-gs/">gs</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Gerd Hoffmann <b>&lt;gerd@kraxel.org&gt;</b></p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1999-2012 Gerd Hoffmann &lt;gerd@kraxel.org&gt;</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
