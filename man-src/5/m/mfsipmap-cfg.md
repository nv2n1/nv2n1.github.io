---
title: "mfsipmap.cfg(5)"
name: "mfsipmap-cfg"
section: "5"
letter: "m"
url: "/docs/linux/man/5-mfsipmap-cfg/"
description: "mfsipmap.cfg – MooseFS chunkserver IP mappings"
---

<p>mfsipmap.cfg – MooseFS chunkserver IP mappings</p> <h2>DESCRIPTION</h2>
<p>The file <b>mfsipmap.cfg</b> contains MooseFS chunk server IPs mapping lists.</p> <h3>SYNTAX</h3>
<p>General file format: the content is one or more different LAN remappings. Each LAN remapping consists of first the list of client IPs that will have the chunk server's IPs remapped and then the chunk server's remmapings themselves. Proper file is build like this: client IP list - mapping list - client IP list - mapping list etc.</p>
<p>Clients' IPs can be defined as classes in two formats: IP/MASK or IP/BITS: <br/> <b>n.n.n.n/m.m.m.m</b> <br/> <b>n.n.n.n/b</b> <br/> Class definitions can use shortened IP, for example <b>a.b.c.0/24</b> is the same as <b>a.b.c/24</b>, and <b>a.b.0.0/255.255.0.0</b> is the same as <b>a.b/255.255.0.0</b>.</p>
<p>Clients' IPs can also be defined as ranges in format IP - IP: <br/> <b>f.f.f.f-t.t.t.t</b></p>
<p>And lasty, clients' IPs can be defined as single IPs, one IP per line: <br/> <b>n.n.n.n</b> <br/> <b>x.x.x.x</b></p>
<p>Chunk server's IP mappings are always defined in one format IP:IP: <br/> <b>n.n.n.n:r.r.r.r</b> <br/> If a client's IP is defined in the list directly preceding this mapping, the chunkserver with IP on the left side of the mapping will be presented to this client with the IP on the right side of the mapping.</p>
<p>Lines starting with <b>#</b> character are ignored as comments.</p> <h2>NOTES</h2>
<p>This file allows to define LAN mappings in cases where there is no common scheme of numbering in LANs, i.e. where the same servers have different IP suffixes in each LAN. If machines have common suffixes, use <b>MULTILAN_BITS</b> and <b>MULTILAN_CLASSES</b> options from mfsmaster.cfg file instead.</p> <h2>EXAMPLES</h2>
<p>File content:</p>
<p><b>192.168.1/24</b> <br/> <b>192.168.2.1-192.168.2.24</b> <br/> <b>192.168.3.20</b></p>
<p><b>10.10.10.3:10.20.30.7</b> <br/> <b>10.10.10.4:10.20.33.19</b></p>
<p>Behaviour:</p>
<p>Any client having IP starting with <b>192.168.1</b>, starting with <b>192.168.2</b> and ending in <b>1</b> to <b>24</b>, or with IP <b>192.168.3.20</b>, if it wants to communicate with chunkserver with IP <b>10.10.10.3</b>, will instead do so using IP <b>10.20.30.7</b>, with chunkserver with IP <b>10.10.10.4</b> it will use IP <b>10.20.33.19</b>.</p>
<p>File content:</p>
<p><b>192.168.1/24</b></p>
<p><b>10.10.10.3:10.20.30.7</b> <br/> <b>10.10.10.4:10.20.33.19</b></p>
<p><b>192.168.2.1-192.168.2.24</b></p>
<p><b>10.10.10.3:10.20.38.8</b> <br/> <b>10.10.10.5:10.20.38.37</b></p>
<p>Behaviour:</p>
<p>Any client having IP starting with <b>192.168.1</b>, if it wants to communicate with chunkserver with IP <b>10.10.10.3</b>, will instead do so using IP <b>10.20.30.7</b>, with chunkserver with IP <b>10.10.10.4</b> it will use IP <b>10.20.33.1</b>. Any client having IP starting with <b>192.168.2</b> and ending in <b>1</b> to <b>24</b>, if it wants to communicate with chunkserver with IP <b>10.10.10.3</b>, will instead do so using IP <b>10.20.38.8</b>, with chunkserver with IP <b>10.10.10.5</b> it will use IP <b>10.20.38.37</b>. Notice, that the same chunkserver (with IP <b>10.10.10.3</b>) will be presented to clients from different IP lists with different remapped IP.</p>
<p>Note: empty lines between sections are not necessary, they are used in the above examples only for ease of reading.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2026 Jakub Kruszona-Zawadzki, Saglabs SA</p>
<p>This file is part of MooseFS.</p>
<p>MooseFS is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, version 2 (only).</p>
<p>MooseFS is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, see &lt;https://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p><b>mfsmaster</b>(8), <b>mfsmaster.cfg</b>(5)</p>
