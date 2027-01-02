---
title: "sfsglobaliolimits.cfg(5)"
name: "sfsglobaliolimits-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfsglobaliolimits-cfg/"
description: "sfsglobaliolimits.cfg – global I/O limiting configuration"
---

<p>sfsglobaliolimits.cfg – global I/O limiting configuration</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfsglobaliolimits.cfg</b> contains configuration of the global I/O limiter.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>option</i> <i>value</i></p>
<p>Lines starting with <b>#</b> character are ignored.</p> <h2>OPTIONS</h2>
<p>Configuration options:</p>
<p><b>subsystem &lt;subsystem&gt;</b></p>
<p>The cgroups subsystem by which clients are classified. If left unspecified, all clients are considered <i>unclassified</i> (see below).</p>
<p><b>limit unclassified &lt;throughput in KiB/s&gt;</b></p>
<p>This is a special entry for clients that don’t match any group specified in configuration file or for all clients if <b>subsystem</b> is unspecified. If this entry is unspecified and subsystem is unspecified as well, I/O limiting is disabled entirely. If this entry is unspecified but subsystem is specified, unclassified clients are not allowed to perform I/O.</p>
<p><b>limit &lt;group&gt; &lt;throughput in KiB/s&gt;</b></p>
<p>Set limit for clients belonging to the cgroups group <b>&lt;group&gt;</b>. In SaunaFS, subgroups of <b>&lt;group&gt;</b> constitute independent groups; they are not allowed to use <b>&lt;group&gt;'s</b> bandwidth reservation and they don’t count against <b>&lt;group&gt;'s</b> usage.</p> <h2>EXAMPLES</h2> <pre># empty file</pre> <p>I/O limiting is disabled, no limits are enforced.</p>
 <pre>limit unclassified 1024</pre> <p>All clients are <i>unclassified</i> and share 1MiB/s of bandwidth.</p>
 <pre>subsystem blkio
limit /a 1024</pre> <p>Clients in the <b>blkio</b> <b>/a</b> group are limited to 1MiB/s, no other clients can perform any I/O.</p>
 <pre>subsystem blkio
limit unclassified 256
limit /a   1024
limit /b/a 2048</pre> <p>The <b>blkio</b> group <b>/a</b> is allowed to transfer 1MiB/s, while <b>/b/a</b> gets 2MiB/s. Clients from other groups (e.g. <b>/b</b>, <b>/z</b>, <b>/a/a</b>, <b>/b/z</b>) are considered <i>unclassified</i> and share 256KiB/s of bandwidth.</p> <h2>TUNING NOTES</h2>
<p>Global I/O limiting is managed by the master server. Mount instances reserve bandwidth allocations from master when they want to perform I/O to chunkservers.</p>
<p>To avoid overloading the master under heavy traffic, mounts try to predict their future usage and reserve at once all the bandwidth they will for the next renegotiation period (see sfsmaster.cfg(5)).</p>
<p>Such reservation are wasted if the traffic at given mount instance suddenly drops.</p>
<p>The ratio of bandwidth being wasted due to this phenomenon shouldn’t exceed <b>fsp/b</b>, where:</p>
 <pre>f is the frequency of sudden traffic drops in the whole installation (in 1/s)
s is the average size of such drop (in KiB/s)
p is the renegotiation period (in s)
b is the bandwidth limit (in KiB/s)</pre> <p>This applies to each group separately, because groups reserve their bandwidth independently from each other.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster.cfg(5)</p>
