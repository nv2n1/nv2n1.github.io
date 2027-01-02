---
title: "mfsappendchunks(1)"
name: "mfsappendchunks"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfsappendchunks/"
description: "mfssnapshots – MooseFS snapshot tools"
---

<p>mfssnapshots – <b>MooseFS</b> snapshot tools</p> <h2>SYNOPSIS</h2>
<p>mfsappendchunks [-?] [-s FROM:TO] SNAPSHOT_FILE FILE...</p><p>mfsmakesnapshot [-?] [-o|-c|-p] SOURCE_OBJECT... DESTINATION</p><p>mfsrmsnapshot [-?] [-f] OBJECT...</p><h2>DESCRIPTION</h2>
<p><b>mfsappendchunks</b> (equivalent of <b>mfssnapshot</b> from MooseFS 1.5) appends a lazy copy of specified <i>FILE</i>(s) to specified <i>SNAPSHOT_FILE</i> (&quot;lazy&quot; means that creation of new chunks is delayed to the moment one copy is modified). IF <i>SNAPSHOT_FILE</i> does not exist, it is created. If multiple files are given, they are merged into one target file in such a way that each file begins at <i>chunk</i> (64MB) boundary; padding space is left empty. Optionally only slice of chunks can be appended (option <b>-s</b>). Slice definition is similar to Python: <i>FROM</i> is included, <i>TO</i> excluded, negative numbers mean backwards from the end. If <i>FROM</i> or <i>TO</i> is not specified then it means from the beginning or to the end of file respectively. See examples below.</p>

<p><b>mfsmakesnapshot</b> makes a &quot;real&quot; snapshot (lazy copy, like in case of <b>mfsappendchunks</b>) of some object(s) or subtree (similarly to <b>cp -r</b> command). It's atomic with respect to each <i>SOURCE_OBJECT</i> argument separately. If <i>DESTINATION</i> points to already existing file, error will be reported unless <b>-o</b> (overwrite) option is given. If destination points to an already existing directory, snapshot is created inside this directory. Note: if <i>SOURCE_OBJECT</i> is a directory, it is copied as a whole; but if it's followed by trailing slash, only directory content is copied. When <b>-c</b> option is given then attributes of newly created files are more similar to those created by ordinary <b>cp</b> (without attribute preserving). Option <b>-p</b> preserves hardlinks in <i>SOURCE</i> (when two or more objects inside <i>SOURCE</i> are hardlinked to each other then in <i>DESTINATION</i> folder those objects will be hardlinked to each other as well).</p>
<p><b>mfsrmsnapshot</b> removes objects created as a result of <b>mfsmakesnapshot</b> (similarly to <b>rm -r</b>, but much faster). For safety reasons objects created via <b>mfsmakesnapshot</b> have the <b>snapshot</b> attribute set (see <b>mfseattr</b>(1)) and only such objects can be removed using <b>mfsrmsnapshot</b> command. By default all files and directories inside specified directory must have this attribute set for the command to remove the whole directory; otherwise the command will not remove anything. This behavior can be overridden by <b>-f</b> option. With this option <b>mfsrmsnapshot</b> will remove only those files/directories that have <b>snapshot</b> attribute set and will leave everything else untouched.</p> <h3>SLICES</h3>
<p><i>FROM</i><b>:</b><i>TO</i> for source file with chunks 0,1,2,...,N-1,N:</p>
<p>2:4 = chunks 2 and 3</p>
<p>3: = chunks 3,4,...,N</p>
<p>:5 = chunks 0,1,2,3,4</p>
<p>:-1 = chunks 0,1,2,3,...,N-1</p>
<p>-4:-2 = chunks N-3,N-2</p> <h2>OPTIONS</h2>
<p>Option <b>-?</b> displays short usage message.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfseattr</b>(1)</p>
