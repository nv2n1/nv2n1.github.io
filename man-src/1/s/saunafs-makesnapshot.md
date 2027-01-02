---
title: "saunafs-makesnapshot(1)"
name: "saunafs-makesnapshot"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-makesnapshot/"
description: "saunafs-makesnapshot – make lazy copies"
---

<p>saunafs-makesnapshot – make lazy copies</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs makesnapshot [-o] [-f] SOURCE... DESTINATION</code></pre><h2>DESCRIPTION</h2>
<p><b>makesnapshot</b> makes a &quot;real&quot; snapshot (lazy copy, like in case of <b>appendchunks</b>) of some object(s) or subtree (similarly to <b>cp -r</b> command). It’s atomic with respect to each <i>SOURCE</i> argument separately. If <i>DESTINATION</i> points to already existing file, error will be reported unless <b>-f</b> (force) or it’s alias <b>-o</b> (overwrite) option is given.</p>

<p><br/>
<b>Note</b></p><p>if <i>SOURCE</i> is a directory, it’s copied as a whole; but if it’s followed <br/> by trailing slash, only directory content is copied.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs(1), saunafs-appendchunks(1)</p>
