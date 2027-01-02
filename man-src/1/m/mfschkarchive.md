---
title: "mfschkarchive(1)"
name: "mfschkarchive"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfschkarchive/"
description: "mfsarchive – MooseFS archive storage mode management tools"
---

<p>mfsarchive – <b>MooseFS</b> archive storage mode management tools</p> <h2>SYNOPSIS</h2>
<p>mfschkarchive [-?] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfsclrarchive [-?] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfssetarchive [-?] [-n|-h|-H|-k|-m|-g] OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools operate on a filesystem object's (file, special file, or directory) archive bit. This bit is usually set automatically according to storage class definition (<b>ARCH_DELAY</b>). When this bit is set then <b>ARCH_LABELS</b> from storage class definition are used, otherwise <b>KEEP_LABES</b> are used.</p>
<p><b>mfschkarchive</b> prints current <i>archive</i> bit value of given object(s). If given <i>OBJECT</i> is a <i>DIRECTORY</i> then it prints current <i>archive</i> bit value of all contained files (recursively).</p>
<p><b>mfsclrarchive</b> and <b>mfssetarchive</b> clears/sets current <i>archive</i> bit of given object(s). As in <b>mfschkarchive</b> if <i>OBJECT</i> is a <i>DIRECTORY</i> then this tool works recursively.</p> <h2>OPTIONS</h2>
<p>Most <b>MooseFS</b> tools use <b>-n</b>, <b>-h</b>, <b>-H</b>, <b>-k</b>, <b>-m</b> and <b>-g</b> options to select format of printed numbers. <b>-n</b> causes to print exact numbers, <b>-h</b> uses binary prefixes (Ki, Mi, Gi as 2^10, 2^20 etc.) while <b>-H</b> uses SI prefixes (k, M, G as 10^3, 10^6 etc.). <b>-k</b>, <b>-m</b> and <b>-g</b> show plain numbers respectivaly in kibis (binary kilo - 1024), mebis (binary mega - 1024^2) and gibis (binary giga - 1024^3). The same can be achieved by setting <b>MFSHRFORMAT</b> environment variable to: <b>0</b> (exact numbers), <b>1</b> or <b>h</b> (binary prefixes), <b>2</b> or <b>H</b> (SI prefixes), <b>3</b> or <b>h+</b> (exact numbers and binary prefixes), <b>4</b> or <b>H+</b> (exact numbers and SI prefixes). The default is to print just exact numbers.</p>
<p>Option <b>-?</b> displays short usage message.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfssclass</b>(1)</p>
