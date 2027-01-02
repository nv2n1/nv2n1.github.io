---
title: "fsed.cpm(1)"
name: "fsed-cpm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsed-cpm/"
description: "fsed.cpm – edit a CP/M file system"
---

<p>fsed.cpm – edit a CP/M file system</p> <h2>SYNOPSIS</h2>
<pre><code>fsed.cpm [-f format] [-u] image</code></pre><h2>DESCRIPTION .</h2>
<p><b>fsed.cpm</b> edits a CP/M file system on an image file or device. It knows about the system, directory and data area, using sector skew on the last two. Directory entries are decoded. The interactive usage is self-explanatory.</p> <h2>OPTIONS .</h2>
<dl> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Use the given CP/M disk <i>format</i> instead of the default format.</dd> 
<dt><b>-T</b> <i>libdsk-type</i></dt> 
<dd>libdsk driver type, e.g. <b>tele</b> for Teledisk images or <b>raw</b> for raw images (requires building cpmtools with support for libdsk).</dd> 
<dt><b>-u</b></dt> 
<dd>Show all CP/M file names in upper case.</dd>
</dl> <h2>RETURN VALUE .</h2>
<p>Upon successful completion, exit code 0 is returned.</p> <h2>ERRORS .</h2>
<p>Any errors are indicated by exit code 1.</p> <h2>ENVIRONMENT</h2>
<p>CPMTOOLSFMT Default format</p> <h2>FILES .</h2>
<p>/etc/cpmtools/diskdefs	CP/M disk format definitions</p> <h2>AUTHORS</h2>
<p>This program is copyright 1997–2021 Michael Haardt &lt;michael@moria.de&gt;. The Windows port is copyright 2000, 2001, 2011 John Elliott &lt;jce@seasip.demon.co.uk&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>SEE ALSO</h2>
<p><i>fsck.cpm</i>(1), <i>mkfs.cpm</i>(1), <i>cpmls</i>(1), <i>cpm</i>(5)</p>
