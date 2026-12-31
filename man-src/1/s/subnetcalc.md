---

title: "subnetcalc(1)"
name: "subnetcalc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-subnetcalc/"
description: "subnetcalc – IPv4/IPv6 Subnet Calculator"
---

<p><code>subnetcalc</code> – IPv4/IPv6 Subnet Calculator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>subnetcalc <var>address/prefix</var></code></td> <td>| <var>address/netmask</var> | <var>address</var> <var>prefix</var> | <var>address</var> <var>netmask</var> <br/> [<code>-u</code> | <code>--uniquelocal</code>] [<code>-U</code> | <code>--uniquelocalhq</code>] <br/> [<code>-n</code> | <code>--noreverselookup</code>] <br/> [<code>-g</code> | <code>--nogeoiplookup</code>] <br/> [<code>-c</code> | <code>--nocolour</code> | <code>--nocolor</code>]</td> </tr>
</table><table> <tr> <td><code>subnetcalc</code></td> <td>[<code>-h</code> | <code>--help</code>]</td> </tr>
</table><table> <tr> <td><code>subnetcalc</code></td> <td>[<code>-v</code> | <code>--version</code>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>subnetcalc</code> is an IPv4/IPv6 subnet address calculator. For a given IPv4 or IPv6 address and netmask or prefix length, it calculates network address, broadcast address, maximum number of hosts and host address range. Also, it prints the addresses in binary format for better understandability. Furthermore, it prints useful information on specific address types (e.g., type, scope, interface ID, etc.).</p> <h2>ARGUMENTS</h2>
<p>The following arguments may be provided:</p>
<dl> 
<dt><var>address</var></dt> 
<dd>The IP address. If a hostname is provided here, the program attempts to resolve the hostname via a DNS server, and the first returned address is used. Internationalized Domain Names (IDN) are supported.</dd> 
<dt><var>netmask</var></dt> 
<dd>The netmask.</dd> 
<dt><var>prefix</var></dt> 
<dd>The prefix length (0-32 for IPv4; 0-128 for IPv6).</dd> 
<dt><code>-u</code> | <code>--uniquelocal</code></dt> 
<dd>Given an IPv6 address, the first 48 bits of the address are replaced by a randomly chosen IPv6 Unique Local prefix in fc00::/7 (see also RFC 4193). Under Linux and FreeBSD, /dev/urandom is used for random number generation.</dd> 
<dt><code>-U</code> | <code>--uniquelocalhq</code></dt> 
<dd>Like --uniquelocal, but using /dev/random instead on Linux and FreeBSD systems for highest-quality random number generation. On other systems, this option is equal to --uniquelocal. Note that reading from /dev/random may take some time. You can speed up this process by delivering random input, e.g., by pressing keys or moving the mouse.</dd> 
<dt><code>-n</code> | <code>--noreverselookup</code></dt> 
<dd>Turns reverse DNS lookup off.</dd> 
<dt><code>-g</code> | <code>--nogeoiplookup</code></dt> 
<dd>Turns GeoIP lookup off.</dd> 
<dt><code>-c</code> | <code>--nocolour</code> | <code>--nocolor</code></dt> 
<dd>Turns colourised output off.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Prints command-line parameters.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Prints program version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>subnetcalc</code> tool exits with 0 on success, and &gt;0 in case of an error.</p> <h2>EXAMPLES</h2>
<ul> <li>subnetcalc -v</li> <li>subnetcalc 132.252.250.0 255.255.255.0</li> <li>subnetcalc 132.252.250.0/255.255.255.0 --nocolor</li> <li>subnetcalc 132.252.250.0 24</li> <li>subnetcalc 132.252.250.0/24 --nocolour</li> <li>subnetcalc fe80::2f0b:a04e:15c2:bc68 64</li> <li>subnetcalc fe80::2f0b:a04e:15c2:bc68%wlp4s0 64</li> <li>subnetcalc fec0:2345:6789:1111:221:6aff:fe0b:2674 56</li> <li>subnetcalc 2a00:1450:8007::69 64</li> <li>subnetcalc ff08::1:2:3</li> <li>subnetcalc 131.220.6.5/24</li> <li>subnetcalc 132.252.181.87 -n</li> <li>subnetcalc www.iem.uni-due.de 24</li> <li>subnetcalc www.six.heise.de</li> <li>subnetcalc fd00:: 64 --uniquelocal</li> <li>subnetcalc fd00::9876:256:7bff:fe1b:3255 56 --uniquelocalhq</li> <li>subnetcalc düsseldorf.de 28</li> <li>subnetcalc www.köln.de</li> <li>subnetcalc räksmörgås.josefsson.org 24</li> <li>subnetcalc xn--smrgstrta-82ac2r.xn--domne-ira.example 26</li> <li>subnetcalc smörgåstårta.domäne.example 255.255.255.240</li>
</ul> <h2>NOTES</h2>
<p>The latest version of SubNetCalc can be found on the SubNetCalc Homepage at <a href="https://www.nntb.no/~dreibh/subnetcalc/">SubNetCalc Homepage</a>.</p> <h2>AUTHORS</h2>
<p>Thomas Dreibholz, <a href="https://www.nntb.no/~dreibh">Homepage</a></p>
