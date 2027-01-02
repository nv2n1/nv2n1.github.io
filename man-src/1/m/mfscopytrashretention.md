---
title: "mfscopytrashretention(1)"
name: "mfscopytrashretention"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscopytrashretention/"
description: "mfstrashretention – MooseFS trash retention management tools"
---

<p>mfstrashretention – <b>MooseFS</b> trash retention management tools</p> <h2>SYNOPSIS</h2>
<p>mfsgettrashretention [-?] [-r] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfssettrashretention [-?] [-r] [-n|-h|-H|-k|-m|-g] TIME[+|-] OBJECT...</p><p>mfscopytrashretention [-?] [-r] [-n|-h|-H|-k|-m|-g] SOURCE_OBJECT OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools operate on a filesystem object's (file, special file, or directory) <i>trash retention</i> value, i.e. the time the file is preserved in special <i>trash</i> directory before it's finally removed from filesystem. <i>Trash retention</i> must be a non-negative integer value.</p>
<p><b>mfsgettrashretention</b> prints current <i>trash retention</i> value of given object(s). <b>-r</b> option enables recursive mode, which works as usual for every given file, but for every given directory additionally prints current <i>trash retention</i> value of all contained objects (files and directories).</p>
<p><b>mfssettrashretention</b> changes current <i>trash retention</i> value of given object(s). If new value is specified in <i>TIME</i><b>+</b> form, <i>trash retention</i> value is increased to <i>TIME</i> for objects with lower <i>trash retention</i> value and unchanged for the rest. Similarly, if new value is specified as <i>TIME</i><b>-</b>, <i>trash retention</i> value is decreased to <i>TIME</i> for objects with higher <i>trash retention</i> value and unchanged for the rest. <b>-r</b> option enables recursive mode. These tools can be used on any file, directory or deleted (<i>trash</i>) file.</p>
<p><b>mfscopytrashretention</b> tool can be used to copy <i>trash retention</i> value from one object to another.</p>
<p><i>TIME</i> parameter is specified as a general time type value, with minimum unit being hours and with an additional possibility of adding a + or - sign at the end; for details about time format see TIME</p> <h2>OPTIONS</h2>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays short usage message.</p> <h2>NOTES</h2> <h3>TIME</h3>
<p>For time variables their value can be defined as a number of seconds or hours (integer), depending on minimum unit of the variable, or as a time period in one of two possible formats:</p>
<p>first format: #.#T where T is one of: s-seconds, m-minutes, h-hours, d-days or w-weeks; fractions of minimum unit will be rounded to integer value</p>
<p>second format: #w#d#h#m#s, any number of definitions can be omitted, but the remaining definitions must be in order (so #d#m is still a valid definition, but #m#d is not); ranges: s,m: 0 to 59, h: 0 to 23, d: 0 t o 6, w is unlimited and the first definition is also always unlimited (i.e. for #d#h#m d will be unlimited)</p>
<p>If a minimum unit of a variable is larger than seconds, units below the minimum one will not be accepted. For example, a variable that has hours as a minimum unit will not accept s and m units.</p>
<p>Examples:</p>
<p>1.5d is the same as 1d12h, is the same as 36h</p>
<p>2.5w is the same as 2w3d12h, is the same as 420h; 2w84h is not a valid time period (h is not the first definition, so it is bound by range 0 to 23)</p> <h3>INHERITANCE</h3>
<p>When a new object is created in MooseFS, trash retention is inherited from the parent directory. A newly created object inherits always the current value of its parent's trash retention. Changing a directory's trash retention does not affect its already created children. To change trash retention for a directory and all of its children use <b>-r</b> option.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1)</p>
