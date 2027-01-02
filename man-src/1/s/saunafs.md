---
title: "saunafs(1)"
name: "saunafs"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs/"
description: "saunafs – open prompt to perform SaunaFS-specific operations"
---

<p>saunafs – open prompt to perform SaunaFS-specific operations</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs getgoal [-r] [-n|-h|-H] OBJECT...
saunafs setgoal [-r] [-n|-h|-H] NAME OBJECT...
saunafs setquota (-u UID | -g GID) SOFT-LIMIT-SIZE HARD-LIMIT-SIZE
              SOFT-LIMIT-INODES HARD-LIMIT-INODES MOUNTPOINT-ROOT-PATH
saunafs repquota [-nhH] (-u UID | -g GID)+ MOUNTPOINT-ROOT-PATH
saunafs repquota [-nhH] -a MOUNTPOINT-ROOT-PATH
saunafs gettrashtime [-r] [-n|-h|-H] OBJECT...
saunafs settrashtime [-r] [-n|-h|-H] [+|-]SECONDS OBJECT...
saunafs geteattr [-r] [-n|-h|-H] OBJECT...
saunafs seteattr [-r] [-n|-h|-H] -f ATTRNAME [-f ATTRNAME ...] OBJECT...
saunafs deleattr [-r] [-n|-h|-H] -f ATTRNAME [-f ATTRNAME ...] OBJECT...
saunafs checkfile FILE...
saunafs fileinfo FILE...
saunafs dirinfo [-n|-h|-H] OBJECT...
saunafs filerepair [-n|-h|-H] FILE...
saunafs appendchunks SNAPSHOT_FILE OBJECT...
saunafs makesnapshot [-o] SOURCE... DESTINATION
saunafs rremove [-l] OBJECT...</code></pre><h2>DESCRIPTION</h2>
<p>See respective documents.</p> <h2>GENERAL OPTIONS</h2>
<p>Most of <b>saunafs</b> operations use following options to select format of printed numbers:</p>
<p><b>-n</b></p>
<p>Print exact numbers (e.g. 1024).</p>
<p><b>-h</b></p>
<p>Print numbers with binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.).</p>
<p><b>-H</b></p>
<p>Print numbers with SI prefixes (k, M, G as 10^3, 10^6 etc.).</p>
<p>The same can be achieved by setting <b>SFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Other options:</p>
<p><b>-r</b></p>
<p>This option enables recursive mode.</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Print version and exit</p> <h2>INHERITANCE</h2>
<p>When new object is created in SaunaFS, attributes such as goal, trashtime and extra attributes are inherited from parent directory. So if you set i.e. &quot;noowner&quot; attribute and goal to 3 in a directory then every new object created in this directory will have goal set to 3 and &quot;noowner&quot; flag set. A newly created object inherits always the current set of its parent’s attributes. Changing a directory attribute does not affect its already created children. To change an attribute for a directory and all of its children use '-r' option.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmount(1), saunafs-appendchunks(1), saunafs-checkfile(1), saunafs-deleattr(1), saunafs-dirinfo(1), saunafs-fileinfo(1), saunafs-filerepair(1), saunafs-geteattr(1), saunafs-getgoal(1), saunafs-gettrashtime(1), saunafs-makesnapshot(1), saunafs-seteattr(1), saunafs-setgoal(1), saunafs-settrashtime(1), saunafs-rremove(1), saunafs-repquota(1), saunafs-setquota(1), sfs(7)</p>
