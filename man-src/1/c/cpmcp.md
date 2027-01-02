---
title: "cpmcp(1)"
name: "cpmcp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpmcp/"
description: "cpmcp – copy files from and to CP/M disks"
---

<p>cpmcp – copy files from and to CP/M disks</p> <h2>SYNOPSIS</h2>
<pre><code>cpmcp [-f format] [-p] [-t] image [-u] user:file file
cpmcp [-f format] [-p] [-t] image [-u] user:file ... directory
cpmcp [-f format] [-p] [-t] image [-u] file user:file
cpmcp [-f format] [-p] [-t] image [-u] file ... user:</code></pre><h2>DESCRIPTION</h2>
<p><b>cpmcp</b> copies one or more files to or from a CP/M disk. When copying multiple files, the last argument must be a drive or directory. The drive letter does not matter because the device is specified by the image, it is only used to specify which direction you want to copy. The user number is specified after the drive letter, if omitted user 0 is used.</p>
<p>You can use <b>*</b> and <b>?</b> in CP/M file names, which have the same meaning in <i><a href="/docs/linux/man/1-sh/">sh</a></i>(1) file name patterns.</p>
<p>On CP/M, the slash is a legal file name character. When copying such files to the host, it is translated to a comma. Filenames with a comma have that translated back to a slash on CP/M. That is no restriction, because a comma is not a legal CP/M filename character.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>format</i></dt> 
<dd>Use the given CP/M disk <i>format</i> instead of the default format.</dd> 
<dt><b>-T</b> <i>libdsk-type</i></dt> 
<dd>libdsk driver type, e.g. <b>tele</b> for Teledisk images or <b>raw</b> for raw images (requires building cpmtools with support for libdsk).</dd> 
<dt><b>-p</b></dt> 
<dd>Preserve time stamps when copying files from CP/M to UNIX (not implemented for copying the other way so far).</dd> 
<dt><b>-t</b></dt> 
<dd>Convert text files between CP/M and UNIX conventions.</dd> 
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
<p><i>cpmls</i>(1), <i>cpm</i>(5)</p>
