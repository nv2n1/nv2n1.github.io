---
title: "saunafs-settrashtime(1)"
name: "saunafs-settrashtime"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-settrashtime/"
description: "saunafs-gettrashtime, saunafs-settrashtime – get or set trash time"
---

<p>saunafs-gettrashtime, saunafs-settrashtime – get or set trash time</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs gettrashtime [-r] [-n|-h|-H] OBJECT...
saunafs settrashtime [-r] [-n|-h|-H] SECONDS[+|-] OBJECT...</code></pre><h2>DESCRIPTION</h2>
<p><b>gettrashtime</b> and <b>settrashtime</b> operate on object’s <i>trashtime</i> value, i.e. the number of seconds the file is preserved in special <i>trash</i> directory before it’s finally removed from filesystem. <i>Trashtime</i> must be non-negative integer value. <b>gettrashtime</b> prints current <i>trashtime</i> value of given object(s).</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>This option enables recursive mode, which works as usual for every given file, but for every given directory additionally prints current <i>trashtime</i> value of all contained objects (files and directories).</p>
<p><i>N</i>\[<b>+</b>|<b>-</b>]</p>
<p>If new value is specified in <i>N</i><b>+</b> form, <i>trashtime</i> value is increased to <i>N</i> for objects with lower <i>trashtime</i> value and unchanged for the rest. Similarly, if new value is specified as <i>N</i><b>-</b>, <i>trashtime</i> value is decreased to <i>N</i> for objects with higher <i>trashtime</i> value and unchanged for the rest. These tools can be used on any file, directory or deleted (<i>trash</i>) file.</p>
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
