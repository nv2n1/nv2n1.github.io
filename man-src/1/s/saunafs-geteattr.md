---
title: "saunafs-geteattr(1)"
name: "saunafs-geteattr"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-geteattr/"
description: "saunafs-geteattr, saunafs-seteattr, saunafs-deleattr – get, set or delete extra attributes"
---

<p>saunafs-geteattr, saunafs-seteattr, saunafs-deleattr – get, set or delete extra attributes</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs geteattr [-r] [-n|-h|-H] OBJECT...
saunafs seteattr [-r] [-n|-h|-H] -f ATTRNAME [-f ATTRNAME ...] OBJECT...
saunafs deleattr [-r] [-n|-h|-H] -f ATTRNAME [-f ATTRNAME ...] OBJECT...</code></pre><h2>DESCRIPTION</h2>
<p><b>geteattr</b>, <b>seteattr</b> and <b>deleattr</b> tools are used to get, set or delete some extra attributes. Attributes are described below.</p> <h2>OPTIONS</h2>
<p><b>-r</b></p>
<p>This option enables recursive mode.</p>
<p><b>-n</b>, <b>-h</b>, <b>-H</b></p>
<p>These options are described in saunafs(1).</p> <h2>EXTRA ATTRIBUTES</h2>
<p><b>noowner</b></p>
<p>This flag means, that particular object belongs to current user (<i>uid</i> and <i>gid</i> are equal to <i>uid</i> and <i>gid</i> values of accessing process). Only root (<i>uid</i>=0) sees the real <i>uid</i> and <i>gid</i>.</p>
<p><b>noattrcache</b></p>
<p>This flag means, that standard file attributes such as uid, gid, mode, length and so on won’t be stored in kernel cache.</p>
<p><b>noentrycache</b></p>
<p>This flag is similar to above. It prevents directory entries from being cached in kernel.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs(1)</p>
