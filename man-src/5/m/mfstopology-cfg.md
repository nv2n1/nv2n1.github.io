---
title: "mfstopology.cfg(5)"
name: "mfstopology-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfstopology-cfg/"
description: "mfstopology.cfg – MooseFS network topology definitions"
---

<p>mfstopology.cfg – MooseFS network topology definitions</p> <h2>DESCRIPTION</h2>
<p>The file <b>mfstopology.cfg</b> assigns IP addresses to network locations. This file is optional. If your network is very small (i.e. has just one switch) or network topology is not necessary then leave this file empty.</p> <h3>SYNTAX</h3>
<p>Syntax is:</p>
<dl> 
<dt><i>IP_ADDRESSES</i> <i>LOCATION_PATH</i></dt> 

</dl>
<p>Lines starting with <b>#</b> character are ignored as comments.</p>
<p><i>IP_ADDRESS</i> can be specified in several forms:</p>

<pre><b>*</b>	all addresses
<b>n.n.n.n</b>	single IP address
<b>n.n.n.n/b</b>	IP class specified by network address and bits number
<b>n.n.n.n/m.m.m.m</b>	IP class specified by network address and mask
<b>f.f.f.f-t.t.t.t</b>	IP range specified by from-to addresses (inclusive)</pre>
<p><i>LOCATION_PATH</i> can be specified as a sequence of words separated by vertical bars.</p> <h2>NOTES</h2>
<p>If one IP belongs to more than one definition then the last definition is used.</p>
<p>Each set of ip addresses with a common location path is considered one rack. Rack and/or IP information is used by the master if <b>CHUNKS_UNIQUE_MODE</b> in <b>mfsmaster.cfg</b> is set to value greater than 0 (refer to <b>mfsmaster.cfg</b>(5) manual for more information) and in storage classes if the distinguish feature is used (refer to <b>mfsscadmin</b>(1) manual for more information).</p>
<p>Distance between IP numbers is defined as follows: <b>0</b> when IP numbers are the same, <b>1</b> when IP numbers are different, but paths specified by these numbers are the same. In case of different paths distance is defined as one plus maximum number of elements from both paths after common starting part.</p>
<p>Distance is used for the following purposes: <br/> Copies of chunks are sent to the client(mount) sorted by the distance from this client when a chunk is needed for I/O operations. Notice that the client may alter that order based on internal settings (preferred labels or internal congestion preventing algorithms; for more information about preferred labels refer to <b>mfsmount</b>(8) manual). <br/> In the master the distance and racks information is used when <b>CREATIONS_RESPECT_TOPOLOGY</b> and/or <b>REPLICATIONS_RESPECT_TOPOLOGY</b> are set to value greater than 0. For more information refer to <b>mfsmaster.cfg</b>(5) manual.</p> <h2>EXAMPLES</h2>
<p>192.168.1.0/24 US|CHICAGO|WTOWER|R1A</p>
<p>192.168.2.0-192.168.2.255 PL|WARSAW|GROCHOWSKA|R154</p>
<p>192.168.3.0/255.255.255.0 123</p>
<p>192.168.1.1 A|B|C</p> <h3>DISTANCE EXAMPLES</h3>
<p>Distances calculated for two different IP numbers mapped to given location paths:</p>
<p>d('US','DE') = 2</p>
<p>d('US','') = 2</p>
<p>d('US|PHOENIX|AT&amp;T|RACK1','US|PHOENIX|AT&amp;T|RACK2') = 2</p>
<p>d('US|PHOENIX|AT&amp;T|RACK1','US|PHOENIX|ATM|RACK7') = 3</p>
<p>d('US|PHOENIX|AT&amp;T|RACK1','US|CHICAGO|AT&amp;T|RACK2') = 4</p>
<p>d('US|PHOENIX|AT&amp;T|RACK1','US|ATM') = 4</p>
<p>d('US|PHOENIX|AT&amp;T|RACK1','DE|BERLIN|ATM|RACK175') = 5</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmaster.cfg</b>(5)</p>
