---
title: "ctdb_diagnostics(1)"
name: "ctdb_diagnostics"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ctdb_diagnostics/"
description: "ctdb_diagnostics – dump diagnostic information about CTDB/Samba installation"
---

<p>ctdb_diagnostics – dump diagnostic information about CTDB/Samba installation</p> <h2>SYNOPSIS</h2>
<pre><code>ctdb_diagnostics [OPTIONS] ...</code></pre><h2>DESCRIPTION</h2>
<p>ctdb_diagnostics is used to dump diagnostic information about a clustered Samba installation. This includes configuration files, output of relevant commands and logs. This information can be used to check the correctness of the configuration and to diagnose problems.</p> <h2>OPTIONS</h2>
<p>-n &lt;nodes&gt;</p>
<p>Comma separated list of nodes to operate on</p>
<p>-c</p>
<p>Ignore comment lines (starting with '#') in file comparisons</p>
<p>-w</p>
<p>Ignore whitespace in file comparisons</p>
<p>--no-ads</p>
<p>Do not use commands that assume an Active Directory Server</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ctdb/">ctdb</a></b>(1), <b><a href="/docs/linux/man/7-ctdb/">ctdb</a></b>(7), <b>https://ctdb.samba.org/</b></p> <h2>AUTHOR</h2>
<p>This documentation was written by Martijn van Brummelen</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015 Martijn van Brummelen <br/>
</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see <b>http://www.gnu.org/licenses</b>.</p>
