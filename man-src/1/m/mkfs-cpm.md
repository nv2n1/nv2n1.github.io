---
title: "mkfs.cpm(1)"
name: "mkfs-cpm"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkfs-cpm/"
description: "mkfs.cpm – make a CP/M file system"
---

<p>mkfs.cpm – make a CP/M file system</p> <h2>SYNOPSIS</h2>
<pre><code>mkfs.cpm [-f format] [-b boot] [-L label] [-t] [-u] image</code></pre><h2>DESCRIPTION</h2>
<p><b>mkfs.cpm</b> makes a CP/M file system on an image file or device.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Use the given CP/M disk <i>format</i> instead of the default format.</dd> 
<dt><b>-b</b> <i>bootblock</i></dt> 
<dd>Write the contents of the file <i>bootblock</i> to the system tracks instead of filling them with 0xe5. This option can be used up to four times. The file contents (typically boot block, CCP, BDOS and BIOS) are written to sequential sectors, padding with 0xe5 if needed.</dd> 
<dt><b>-L</b> <i>label</i></dt> 
<dd>Label the file system. This is only supported by CP/M Plus.</dd> 
<dt><b>-t</b></dt> 
<dd>Create time stamps.</dd> 
<dt><b>-u</b></dt> 
<dd>Show all CP/M file names in upper case.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, exit code 0 is returned.</p> <h2>ERRORS</h2>
<p>Any errors are indicated by exit code 1.</p> <h2>ENVIRONMENT</h2>
<p>CPMTOOLSFMT Default format</p> <h2>FILES</h2>
<p>/etc/cpmtools/diskdefs	CP/M disk format definitions</p> <h2>AUTHORS</h2>
<p>This program is copyright 1997–2021 Michael Haardt &lt;michael@moria.de&gt;. The Windows port is copyright 2000, 2001, 2011 John Elliott &lt;jce@seasip.demon.co.uk&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>SEE ALSO</h2>
<p><i>fsck.cpm</i>(1), <i>cpmls</i>(1), <i><a href="/docs/linux/man/1-mkfs/">mkfs</a></i>(1), <i>cpm</i>(5)</p>
