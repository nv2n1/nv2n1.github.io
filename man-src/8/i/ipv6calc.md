---
title: "ipv6calc(8)"
name: "ipv6calc"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipv6calc/"
description: "ipv6calc – format, calculate, show information, filter IPv6/IPv4/MAC addresses"
---

<p>ipv6calc – format, calculate, show information, filter IPv6/IPv4/MAC addresses</p> <h2>SYNOPSIS</h2>
<pre><code>ipv6calc [OPTIONS] [&lt;input data&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This program formats and calculates IPv6/IPv4/MAC addresses and can do many more tricky things, e.g. includes a pipe filter capability.</p> <h2>OPTIONS</h2>
<p>If no data is presented as command-line arguments, data is read from standard input.</p>
<p>General options:</p>
<dl> 
<dt><b>[-d|--debug </b><i>DEBUGVALUE</i><b>]</b></dt> 
<dd>debug value (bitwise like) can also be set by IPV6CALC_DEBUG environment value</dd> 
<dt><b>[-v|--version [-v [-v]]]</b></dt> 
<dd>version information (2 optional detail levels)</dd> 
<dt><b>[-v|--version -h]</b></dt> 
<dd>explanation of feature tokens</dd> 
<dt><b>[-V|--verbose]</b></dt> 
<dd>be more verbose</dd> 
<dt><b>[-h|--help|-?]</b></dt> 
<dd>this online help</dd>
</dl>
<p>External database options (depending on compiled-in suppport):</p>
<dl> 
<dt><b>[--db-ip2location-disable]</b></dt> 
<dd>IP2Location support disabled</dd> 
<dt><b>[--db-ip2location-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>IP2Location database directory (default: /usr/share/IP2Location)</dd> 
<dt><b>[--db-geoip-disable]</b></dt> 
<dd>GeoIP support disabled</dd> 
<dt><b>[--db-geoip-dir</b> <i>DIRECTORY</i><b>]</b></dt> 
<dd>GeoIP database directory (default: /usr/share/GeoIP)</dd>
</dl>
<p>Special options:</p>
<dl> 
<dt><b>[-q|--quiet]</b></dt> 
<dd>be more quiet (auto-enabled in pipe mode)</dd> 
<dt><b>[-f|--flush]</b></dt> 
<dd>flush each line in pipe mode</dd>
</dl>
<p>Usage with new style options:</p>
<dl> 
<dt><b>[--in|-I</b> <i>INPUT-TYPE</i><b>]</b></dt> 
<dd>specify input type (default: autodetect)</dd> 
<dt><b>[--out|-O</b> <i>OUTPUT-TYPE</i><b>]</b></dt> 
<dd>specify output type (sometimes: autodetect)</dd> 
<dt><b>[--action|-A</b> <i>ACTION</i><b>]</b></dt> 
<dd>specify action (default: format conversion, sometimes: autodetect)</dd> 
<dt><b>[&lt;format option&gt; ...]</b></dt> 
<dd>specify format options</dd> 
<dt><b>&lt;input data&gt; [...]</b></dt> 
<dd>input data</dd>
</dl> <dl> 
<dt>Available input types:</dt> 
<dd><b>[-m] -I|--in -?|-h|--help</b></dd> 
<dt>Available output types:</dt> 
<dd><b>[-m] -O|--out -?|-h|--help</b></dd> 
<dt>Available action types:</dt> 
<dd><b>[-m] -A|--action -?|-h|--help</b></dd>
</dl> <p> <br/> Other usage:</p>
<dl> 
<dt><b>--showinfo|-i [--machine_readable|-m]</b></dt> 
<dd>show information about input data</dd> 
<dt><b>--showinfo|-i --show_types</b></dt> 
<dd>show available types on '-m'</dd>
</dl>
<p>Usage with shortcut options: &lt;shortcut option&gt; [&lt;format option&gt; ...] &lt;input data&gt;</p>
<p>For more information and available format options use: &lt;shortcut option&gt; -?|-h|--help</p>
<p><b>-r|--addr2ip6_int</b> (-O revnibbles.int)</p>
<p><b>-r|--addr_to_ip6int</b> (-O revnibbles.int)</p>
<p><b>-a|--addr2ip6_arpa</b> (-O revnibbles.arpa)</p>
<p><b>-a|--addr_to_ip6arpa</b> (-O revnibbles.arpa)</p>
<p><b>-b|--addr_to_bitstring</b> (-O bitstring)</p>
<p><b> --addr2compaddr</b> (--printcompressed)</p>
<p><b> --addr_to_compressed</b> (--printcompressed)</p>
<p><b> --addr2uncompaddr</b> (--printuncompressed)</p>
<p><b> --addr_to_uncompressed</b> (--printuncompressed)</p>
<p><b> --addr_to_base85</b> (-I ipv6addr -O base85)</p>
<p><b> --base85_to_addr</b> (-I base85 -O ipv6addr)</p>
<p><b> --mac_to_eui64</b> (-I mac -O eui64)</p>
<p><b> --addr2fulluncompaddr</b> (--printfulluncompressed)</p>
<p><b> --addr_to_fulluncompressed</b> (--printfulluncompressed)</p>
<p><b> --addr2if_inet6</b> (-I ipv6addr -O ifinet6)</p>
<p><b> --addr_to_ifinet6</b> (-I ipv6addr -O ifinet6)</p>
<p><b> --if_inet62addr</b> (-I ifinet6 -O ipv6addr --printcompressed)</p>
<p><b> --ifinet6_to_compressed</b> (-I ifinet6 -O ipv6addr --printcompressed)</p>
<p><b> --eui64_to_privacy</b> (-I iid_token -O iid_token -A genprivacyiid)</p>
<p><b> --ipv4_to_6to4addr</b> (-I ipv4 -O ipv6addr -A conv6to4)</p>
<p>See inline help or documentation for more.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs via GitHub: <a href="https://github.com/pbiering/ipv6calc/issues"> <br/> https://github.com/pbiering/ipv6calc/issues</a></p>
<p>Homepage: <a href="http://www.deepspace6.net/projects/ipv6calc.html">http://www.deepspace6.net/projects/ipv6calc.html</a></p> <h2>EXAMPLES</h2>
<p>To run this program the standard way type:</p>
<p>ipv6calc --showinfo -i -m ::1</p>
<p>ipv6calc --showinfo -m 127.0.0.1</p>
<p>ipv6calc --showinfo --show_types</p>
<p>ipv6calc --ipv4_to_6to4addr 127.0.0.1</p>
<p>ipv6calc --addr_to_uncompressed ::1</p>
<p>Usage of filters in pipe mode:</p>
<p>cat &lt;Apache-Logfile&gt; | ipv6calc -E ipv6.db.cc=US,iid-random</p> <h2>COPYRIGHT</h2>
<p>GPLv2</p> <h2>AUTHORS</h2>
<p>Peter Bieringer &lt;pb@bieringer.de&gt;</p>
