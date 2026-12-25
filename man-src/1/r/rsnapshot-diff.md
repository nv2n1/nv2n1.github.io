---

title: "rsnapshot-diff(1)"
name: "rsnapshot-diff"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rsnapshot-diff/"
description: "rsnapshot-diff – a utility for comparing the disk usage of two snapshots taken by rsnapshot"
---

<p>rsnapshot-diff – a utility for comparing the disk usage of two snapshots taken by rsnapshot</p> <h2>SYNOPSIS</h2>
<pre><code>rsnapshot-diff [-h|vVi] dir1 dir2</code></pre><h2>DESCRIPTION</h2>
<p>rsnapshot-diff is a companion utility for rsnapshot, which traverses two parallel directory structures and calculates the difference between them. By default it is silent apart from displaying summary information at the end, but it can be made more verbose.</p>
<p>In the summary, &quot;added&quot; files may very well include files which at first glance also appear at the same place in the older directory structure. However, because the files differ in some respect, they are different files. They have a different inode number. Consequently if you use -v most of its output may appear to be pairs of files with the same name being removed and added.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h (help)</dt> 
<dd>Displays help information</dd> 
<dt>-H (human)</dt> 
<dd>Display more human-friendly numbers - as well as showing the number of bytes changed, also show MB and GB.</dd> 
<dt>-i (ignore)</dt> 
<dd>If verbosity is turned on, -i suppresses information about symlinks, directories, and special files.</dd> 
<dt>-s (show size)</dt> 
<dd>Show the size of each changed file after the + or - sign. To sort the files by decreasing size, use this option and run the output through &quot;sort -k 2 -rn&quot;.</dd> 
<dt>-v (verbose)</dt> 
<dd>Be verbose. This will spit out a list of all changes as they are encountered, apart from symlink, as well as the summary at the end.</dd> 
<dt>-V (more verbose)</dt> 
<dd>Be more verbose - as well as listing changed files, unchanged files and symlinks will be listed too.</dd> 
<dt>dir1 and dir2</dt> 
<dd>These are the only compulsory parameters, and should be the names of two directories to compare. Their order doesn't matter, rsnapshot-diff will always compare the younger to the older, so files that appear only in the older will be reported as having been removed, and files that appear only in the younger will be reported as having been added.</dd>
</dl> <h2>SEE ALSO</h2>
<p>rsnapshot</p> <h2>BUGS</h2>
<p>Please report bugs (and other comments) to the rsnapshot-discuss mailing list:</p>
<p>&lt;http://lists.sourceforge.net/lists/listinfo/rsnapshot-discuss&gt;</p> <h2>AUTHOR</h2>
<p>David Cantrell &lt;david@cantrell.org.uk&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2010 David Cantrell</p> <h2>LICENCE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301 USA</p>
