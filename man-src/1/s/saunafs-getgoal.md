---
title: "saunafs-getgoal(1)"
name: "saunafs-getgoal"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-getgoal/"
description: "saunafs-getgoal, saunafs-setgoal – change or retrieve goal"
---

<p>saunafs-getgoal, saunafs-setgoal – change or retrieve goal</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs getgoal [-r] [-n|-h|-H] OBJECT...
saunafs setgoal [-r] [-n|-h|-H] GOAL_NAME OBJECT...</code></pre><h2>DESCRIPTION</h2>
<p><b>getgoal</b> and <b>setgoal</b> operate on object’s <i>goal</i> value.</p>
<p><b>getgoal</b> prints current <i>goal</i> value of given object(s). These tools can be used on any file, directory or deleted (<i>trash</i>) file.</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>This option enables recursive mode, which works as usual for every given file, but for every given directory additionally prints current value of all contained objects (files and directories).</p>
<p><b>-n</b>, <b>-h</b>, <b>-H</b></p>
<p>These options are described in saunafs(1).</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs(1)</p>
