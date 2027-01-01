---

title: "knsec3hash(1)"
name: "knsec3hash"
section: "1"
letter: "k"
url: "/docs/linux/man/1-knsec3hash/"
description: "knsec3hash – Simple utility to compute NSEC3 hash"
---

<p>knsec3hash – Simple utility to compute NSEC3 hash</p> <h2>SYNOPSIS</h2>
<p>knsec3hash salt algorithm iterations name</p><p>knsec3hash algorithm flags iterations salt name</p><p>knsec3hash [-h] [-V]</p><h2>DESCRIPTION</h2>
<p>This utility generates an NSEC3 hash for a given domain name and parameters of NSEC3 hash.</p> <h3>Parameters</h3> <dl> 
<dt><b><i>salt</i></b></dt> 
<dd>Specifies a binary salt encoded as a hexadecimal string.</dd> 
<dt><b><i>algorithm</i></b></dt> 
<dd>Specifies a hashing algorithm by number. Currently, the only supported algorithm is SHA-1 (number 1).</dd> 
<dt><b><i>iterations</i></b></dt> 
<dd>Specifies the number of additional iterations of the hashing algorithm.</dd> 
<dt><b><i>name</i></b></dt> 
<dd>Specifies the domain name to be hashed.</dd> 
<dt><b><i>flags</i></b></dt> 
<dd>Specifies NSEC3 flags as an unsigned integer.</dd>
</dl><h3>Options</h3> <dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print the program help.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print the program version. The option <b>-VV</b> makes the program print the compile time configuration summary.</dd>
</dl><h2>EXIT VALUES</h2>
<p>Exit status of 0 means successful operation. Any other exit status indicates an error.</p> <h2>EXAMPLES</h2> 
<pre>$ knsec3hash 1 0 10 c01dcafe knot-dns.cz
7PTVGE7QV67EM61ROS9238P5RAKR2DM7 (salt=c01dcafe, hash=1, iterations=10)
</pre>

<pre>$ knsec3hash - 1 0 net
A1RT98BS5QGC9NFI51S9HCI47ULJG6JH (salt=-, hash=1, iterations=0)
</pre>
<h2>SEE ALSO</h2>
<p><i>RFC 5155</i> – DNS Security (DNSSEC) Hashed Authenticated Denial of Existence.</p>
<p><b><a href="/docs/linux/man/8-knotc/">knotc</a>(8)</b>, <b><a href="/docs/linux/man/8-knotd/">knotd</a>(8)</b>.</p> <h2>AUTHOR</h2>
<p>CZ.NIC, z.s.p.o. and contributors &lt;https://www.knot-dns.cz/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) CZ.NIC, z.s.p.o. and contributors</p>
