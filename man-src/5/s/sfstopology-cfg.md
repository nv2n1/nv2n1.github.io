---
title: "sfstopology.cfg(5)"
name: "sfstopology-cfg"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sfstopology-cfg/"
description: "sfstopology.cfg – SaunaFS network topology definitions"
---

<p>sfstopology.cfg – SaunaFS network topology definitions</p> <h2>DESCRIPTION</h2>
<p>The file <b>sfstopology.cfg</b> contains assignments of IP addresses into network locations (usually switch numbers). This file is optional. If your network has one switch or decreasing traffic between switches is not necessary then leave this file empty.</p> <h2>SYNTAX</h2>
<p>Syntax is:</p>
<p><i>ADDRESS</i> <i>SWITCH-NUMBER</i></p>
<p>Lines starting with <b>#</b> character are ignored.</p>
<p><i>ADDRESS</i> can be specified in several forms:</p>

<p>•<b>*</b> all addresses</p>

<p>•<b>n.n.n.n</b> single IP address</p>

<p>•<b>n.n.n.n/b</b> IP class specified by network address and bits number</p>

<p>•<b>n.n.n.n/m.m.m.m</b> IP class specified by network address and mask</p>

<p>•<b>f.f.f.f-t.t.t.t</b> IP range specified by from-to addresses (inclusive)</p>
<p><i>SWITCH-NUMBER</i> can be specified as any positive 32-bit number.</p> <h2>NOTES</h2>
<p>If one IP belongs to more than one definition then last definition is used.</p>
<p>As for now distance between switches is constant. So distance between machines is calculated as: <b>0</b> when IP numbers are the same, <b>1</b> when IP numbers are different, but switch numbers are the same and <b>2</b> when switch numbers are different</p>
<p>Distances are used only to sort chunkservers during read and write operations. New chunks are still created randomly. Also rebalance routines do not take distances into account.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to the GitHub repository <i></i> &lt;https://github.com/leil-io/saunafs&gt; as an issue.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2008-2009 Gemius SA</p>
<p>Copyright 2013-2019 Skytechnology sp. z o.o.</p>
<p>Copyright 2023-2024 Leil Storage OÜ</p>
<p>SaunaFS is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 3.</p>
<p>SaunaFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with SaunaFS. If not, see <i></i> &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>sfsmaster(8), sfsmaster.cfg(5)</p>
