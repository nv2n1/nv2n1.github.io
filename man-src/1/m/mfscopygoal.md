---
title: "mfscopygoal(1)"
name: "mfscopygoal"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mfscopygoal/"
description: "mfsgoal – MooseFS goal management tools DEPRECATED, use mfssclass tools instead"
---

<p>mfsgoal – <b>MooseFS</b> goal management tools DEPRECATED, use <b>mfssclass</b> tools instead</p> <h2>SYNOPSIS</h2>
<p>mfsgetgoal [-r] [-n|-h|-H|-k|-m|-g] OBJECT...</p><p>mfssetgoal [-r] [-n|-h|-H|-k|-m|-g] GOAL[+|-] OBJECT...</p><p>mfscopygoal [-r] [-n|-h|-H|-k|-m|-g] SOURCE_OBJECT OBJECT...</p><h2>DESCRIPTION</h2>
<p>These tools are DEPRECATED and no longer available in MooseFS. The old synopsis is provided for reference. Currently, scripts with names as above call mfssclass tool with <i>OBJECT</i>, <i>GOAL</i>, <i>SOURCE_OBJECT</i> provided. +/- signs in mfssetgoal are not supported.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;bugs@moosefs.com&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmount</b>(8), <b>mfstools</b>(1), <b>mfssclass</b>(1)</p>
