---
title: "mfscopytrashtime(1)"
name: "mfscopytrashtime"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscopytrashtime/"
description: "mfstrashtime – DEPRECATED MooseFS trash time management tools (use mfstrashretention tools instead)"
---

<p>mfstrashtime – DEPRECATED <b>MooseFS</b> trash time management tools (use mfstrashretention tools instead)</p> <h2>SYNOPSIS</h2>
<p>mfsgettrashtime [-?] [-r] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfssettrashtime [-?] [-r] [-n|-h|-H|-k|-m|-g] SECONDS[+|-] OBJECT...</p><p>mfscopytrashtime [-?] [-r] [-n|-h|-H|-k|-m|-g] SOURCE_OBJECT OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools operate on a filesystem object's (file, special file, or directory) <i>trashtime</i> value, i.e. the number of seconds the file is preserved in special <i>trash</i> directory before it's finally removed from filesystem. <i>Trashtime</i> must be non-negative integer value.</p>
<p><b>mfsgettrashtime</b> prints current <i>trashtime</i> value of given object(s). <b>-r</b> option enables recursive mode, which works as usual for every given file, but for every given directory additionally prints current <i>trashtime</i> value of all contained objects (files and directories).</p>
<p><b>mfssettrashtime</b> changes current <i>trashtime</i> value of given object(s). If new value is specified in <i>SECONDS</i><b>+</b> form, <i>trashtime</i> value is increased to <i>SECONDS</i> for objects with lower <i>trashtime</i> value and unchanged for the rest. Similarly, if new value is specified as <i>SECONDS</i><b>-</b>, <i>trashtime</i> value is decreased to <i>SECONDS</i> for objects with higher <i>trashtime</i> value and unchanged for the rest. <b>-r</b> option enables recursive mode. These tools can be used on any file, directory or deleted (<i>trash</i>) file.</p>
<p><b>mfscopytrashtime</b> tool can be used to copy <i>trashtime</i> value from one object to another.</p> <h3>PRECISION</h3>
<p>Since version 3.0 of MooseFS <i>trashtime</i> is stored in the system as number of <b>hours</b> the file is preserved in <i>trash</i> directory. Given value in seconds is rounded up to hours.</p> <h2>OPTIONS</h2>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays short usage message.</p> <h2>NOTES</h2> <h3>INHERITANCE</h3>
<p>When a new object is created in MooseFS, trashtime is inherited from the parent directory. A newly created object inherits always the current value of its parent's trashtime. Changing a directory's trashtime does not affect its already created children. To change trashtime for a directory and all of its children use <b>-r</b> option.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstrashretention</b>(1), <b>mfstools</b>(1)</p>
