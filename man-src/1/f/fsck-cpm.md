---
title: "fsck.cpm(1)"
name: "fsck-cpm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fsck-cpm/"
description: "fsck.cpm – check a CP/M file system"
---

<p>fsck.cpm – check a CP/M file system</p> <h2>SYNOPSIS</h2>
<pre><code>fsck.cpm [-f format] [-n] [-u] image</code></pre><h2>DESCRIPTION</h2>
<p><b>fsck.cpm</b> is used to check and repair a CP/M file system. After reading the directory, it makes two passes. The first pass checks extent fields for range and format violations (bad status, extent number, last record byte count, file name, extension, block number, record count, size of .COM files, time stamp format, invalid password characters, invalid time stamp mode). The second pass checks extent connectivity (multiple allocated blocks and duplicate directory entries).</p>
<p><b>fsck.cpm</b> can not yet repair all errors.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Use the given CP/M disk <i>format</i> instead of the default format.</dd> 
<dt><b>-T</b> <i>libdsk-type</i></dt> 
<dd>libdsk driver type, e.g. <b>tele</b> for Teledisk images or <b>raw</b> for raw images (requires building cpmtools with support for libdsk).</dd> 
<dt><b>-n</b></dt> 
<dd>Open the file system read-only and do not repair any errors.</dd> 
<dt><b>-u</b></dt> 
<dd>Show all CP/M file names in upper case.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Upon successful completion, exit code 0 is returned.</p> <h2>ERRORS</h2>
<p>Any errors are indicated by exit code 1.</p> <h2>FILES</h2>
<p>/etc/cpmtools/diskdefs	CP/M disk format definitions</p> <h2>ENVIRONMENT</h2>
<p>CPMTOOLSFMT Default format</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><i>image</i>: <i>used</i>/<i>total</i> files (<i>n</i>.<i>n</i>% non-contiguos), <i>used</i>/<i>total</i> blocks</dt> 
<dd>No inconsistencies could be found. The number of used files actually is the number of used extents. Since a file may use more than one extent, this may be greather than the actual number of files, but a correct measure would not reflect how many files could still be created at most. A file is considered fragmented, if sequential data blocks pointed to by the same extent do not have sequential block numbers. The number of used blocks includes the blocks used for system tracks and the directory.</dd>
</dl> <h2>AUTHORS .</h2>
<p>This program is copyright 1997–2021 Michael Haardt &lt;michael@moria.de&gt;. The Windows port is copyright 2000, 2001, 2011 John Elliott &lt;jce@seasip.demon.co.uk&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307, USA.</p> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/8-fsck/">fsck</a></i>(8), <i>mkfs.cpm</i>(1), <i>cpm</i>(5)</p>
