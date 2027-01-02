---
title: "tapeout(1)"
name: "tapeout"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tapeout/"
description: "tapeout – Output tapefiles to real tape"
---

<p>tapeout – Output tapefiles to real tape</p> <h2>SYNOPSIS</h2>
<pre><code>tapeout sample_rate tapefile [start_block [output_file]]</code></pre><h2>DESCRIPTION</h2>
<p>This program lets you copy a tapefile ( <i>.tap</i> or <i>.tzx</i> ) to real tape via soundcard.</p>
<p>You have to connect the soundcard's <b>line out</b> socket with the tape recorder's <b>mic</b> socket, then start this program.</p> <h2>OPERANDS</h2>
<dl> 
<dt><b>sample_rate</b></dt> 
<dd>Sampling rate for the output. The higher this is, the better quality the the result will be. It should be at least 16000.</dd> 
<dt><b>tapefile</b></dt> 
<dd>Name of the tape file to interpret, and output to the soundcard. It should have either <i>.tap</i> or <i>.tzx</i> extension.</dd> 
<dt><b>start_block</b></dt> 
<dd>Specifies where to start playing the tapefile. Default is 0.</dd> 
<dt><b>output_file</b></dt> 
<dd>If given, the program writes the sound output into this file instead of the soundcard.</dd>
</dl> <h2>SEE ALSO</h2>
<p>xspect (1), vgaspect (1)</p>
<p>http://www.inf.bme.hu/~mszeredi/spectemu/spectemu.html</p> <h2>BUGS</h2>
<p>Many parameters are not changeable (like pause between tape blocks).</p>
<p>Not interactive (except for Ctrl-c).</p> <h2>AUTHOR</h2>
<p>Miklos Szeredi (EMAIL: mszeredi@inf.bme.hu)</p>
<p>Tapeout is copyright (C) 1998 Miklos Szeredi</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version. See the file COPYING.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
