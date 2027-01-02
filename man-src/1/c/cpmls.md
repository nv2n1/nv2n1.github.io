---
title: "cpmls(1)"
name: "cpmls"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpmls/"
description: "cpmls – list sorted contents of directory"
---

<p>cpmls – list sorted contents of directory</p> <h2>SYNOPSIS</h2>
<pre><code>cpmls [-f format] [-T libdsk-type] [-d|-D|-F|-A|-l[-c][-i]] [-u] image [file-pattern...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Cpmls</b> lists the sorted contents of the directory.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Use the given CP/M disk <i>format</i> instead of the default format.</dd> 
<dt><b>-T</b> <i>libdsk-type</i></dt> 
<dd>libdsk driver type, e.g. <b>tele</b> for Teledisk images or <b>raw</b> for raw images (requires building cpmtools with support for libdsk).</dd> 
<dt><b>-d</b></dt> 
<dd>Old CP/M 2.2 dir output.</dd> 
<dt><b>-D</b></dt> 
<dd>P2DOS 2.3 ddir-like output.</dd> 
<dt><b>-F</b></dt> 
<dd>CP/M 3.x dir output.</dd> 
<dt><b>-A</b></dt> 
<dd>E2fs lsattr-like output.</dd> 
<dt><b>-l</b></dt> 
<dd>Long UNIX-style directory listing including size, time stamp and user number.</dd> 
<dt><b>-c</b></dt> 
<dd>Output the creation time, not the modification time.</dd> 
<dt><b>-i</b></dt> 
<dd>Print index number of each file.</dd> 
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
<p><i>cpmcp</i>(1), <i>cpm</i>(5)</p>
