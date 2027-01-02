---
title: "sfsrestoremaster(8)"
name: "sfsrestoremaster"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sfsrestoremaster/"
description: "sfsrestoremaster – scripts automating starting master server on a metalogger machine."
---

<p>sfsrestoremaster – scripts automating starting master server on a metalogger machine.</p> <h2>SYNOPSIS</h2>
<pre><code>sfsrestoremaster &lt;net-interface&gt; [&lt;etc-sau-dir&gt;]</code></pre><p>&lt;net-interface&gt;</p><p>Network interface to reconfigure.</p><p>&lt;etc-sau-dir&gt;</p><p>SaunaFS configuration directory to use (default: /etc/saunafs).</p><h2>DESCRIPTION</h2>
<p>This scripts performs the following steps:</p>

<p>•verify basic sanity of configuration files,</p>

<p>•update metadata image with data from metalogger changelogs,</p>

<p>•set master’s IP address on given network interface,</p>

<p>•start the master server.</p> <h2>NOTES</h2>
<p>sfsrestoremaster makes use of sfsmetarestore.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmetarestore(8)</p>
