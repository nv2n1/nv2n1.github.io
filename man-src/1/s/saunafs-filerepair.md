---
title: "saunafs-filerepair(1)"
name: "saunafs-filerepair"
section: "1"
letter: "s"
url: "/docs/linux/man/1-saunafs-filerepair/"
description: "saunafs-filerepair – repair broken files"
---

<p>saunafs-filerepair – repair broken files</p> <h2>SYNOPSIS</h2>
<pre><code>saunafs filerepair [-n|-h|-H] FILE...</code></pre><h2>DESCRIPTION</h2>
<p><b>filerepair</b> deals with broken files (those which cause I/O errors on read operations) to make them partially readable. In case of missing chunk it fills missing parts of file with zeros; in case of chunk version mismatch it sets chunk version known to <b>sfsmaster</b> to highest one found on chunkservers.</p>

<p><br/>
<b>Note</b></p><p>Because in the second case content mismatch can occur in chunks with the <br/> same version, it’s advised to make a copy (not a snapshot!) and delete original file after &quot;repairing&quot;.</p>
 <h2>OPTIONS</h2>
<p><b>-c</b></p>
<p>This option enables correct-only mode, which will restore chunk to a previous version if possible, but will never erase any data.</p>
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
