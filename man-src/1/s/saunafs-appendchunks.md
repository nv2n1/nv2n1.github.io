---
title: "saunafs-appendchunks(1)"
name: "saunafs-appendchunks"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-appendchunks/"
description: "saunafs-appendchunks – lazy append chunks"
---

<p>saunafs-appendchunks – lazy append chunks</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs appendchunks SNAPSHOT_FILE OBJECT...</code></pre><h2>DESCRIPTION</h2>
<p><b>appendchunks</b> (equivalent of <b>sfssnapshot</b>) appends a lazy copy of specified file(s) to specified snapshot file (&quot;lazy&quot; means that creation of new chunks is delayed to the moment one copy is modified). If multiple files are given, they are merged into one target file in the way that each file begins at <i>chunk</i> (64MB) boundary; padding space is left empty.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>saunafs(1)</p>
