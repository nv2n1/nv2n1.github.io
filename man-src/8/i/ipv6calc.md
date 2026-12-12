---
title: "ipv6calc(8)"
name: "ipv6calc"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipv6calc/"
description: "ipv6calc – format and calculate IPv6/IPv4/MAC"
---

<p>ipv6calc &#8211; format and calculate IPv6/IPv4/MAC</p>
<h2>Synopsis</h2>
<p>ipv6calc [<i>OPTIONS</i>] [<code>&lt;input data&gt;</code>] </p>
<h2>Description</h2>
<p>This program formats and calculates IPv6/IPv4/MAC addresses and can do many more tricky things, e.g. includes a pipe filter capability.</p>
<h2>Options</h2>
<p>If no data is presented as command-line arguments, data is read from standard input. </p>
<p> General options:</p>
<dl>
<dt><code>[-d|--debug </code><i>DEBUGVALUE</i><code>]</code></dt>
<dd>debug value (bitwise like) can also be set by IPV6CALC_DEBUG environment value</dd>
<dt><code>[-v|--version [-v [-v]]]</code></dt>
<dd>version information (2 optional detail levels)</dd>
<dt><code>[-v|--version -h]</code></dt>
<dd>explanation of feature tokens</dd>
<dt><code>[-V|--verbose]</code></dt>
<dd>be more verbose</dd>
<dt><code>[-h|--help|-?]</code></dt>
<dd>this online help</dd></dl>
<p> External database options (depending on compiled-in suppport):</p>
<dl>
<dt><code>[--db-ip2location-disable]</code></dt>
<dd>IP2Location support disabled</dd>
<dt><code>[--db-ip2location-dir</code> <i>DIRECTORY</i><code>]</code></dt>
<dd>IP2Location database directory (default: /usr/share/IP2Location)</dd>
<dt><code>[--db-geoip-disable]</code></dt>
<dd>GeoIP support disabled</dd>
<dt><code>[--db-geoip-dir</code> <i>DIRECTORY</i><code>]</code></dt>
<dd>GeoIP database directory (default: /usr/share/GeoIP)</dd></dl>
<p> Special options:</p>
<dl>
<dt><code>[-q|--quiet]</code></dt>
<dd>be more quiet (auto-enabled in pipe mode)</dd>
<dt><code>[-f|--flush]</code></dt>
<dd>flush each line in pipe mode</dd></dl>
<p> Usage with new style options:</p>
<dl>
<dt><code>[--in|-I</code> <i>INPUT-TYPE</i><code>]</code></dt>
<dd>specify input type (default: autodetect)</dd>
<dt><code>[--out|-O</code> <i>OUTPUT-TYPE</i><code>]</code></dt>
<dd>specify output type (sometimes: autodetect)</dd>
<dt><code>[--action|-A</code> <i>ACTION</i><code>]</code></dt>
<dd>specify action (default: format conversion, sometimes: autodetect)</dd>
<dt><code>[&lt;format option&gt; &#8230;]</code></dt>
<dd>specify format options</dd>
<dt><code>&lt;input data&gt; [&#8230;]</code></dt>
<dd>input data</dd>
<dl>
<dl>
<dt>Available input types:</dt>
<dd><code>[-m] -I|--in -?|-h|--help</code></dd>
<dt>Available output types:</dt>
<dd><code>[-m] -O|--out -?|-h|--help</code></dd>
<dt>Available action types:</dt>
<dd><code>[-m] -A|--action -?|-h|--help</code></dd></dl>
</dl>
</dl>
<p>&nbsp;Other usage:</p>
<dl>
<dt><code>--showinfo|-i [--machine_readable|-m]</code></dt>
<dd>show information about input data</dd>
<dt><code>--showinfo|-i --show_types</code></dt>
<dd>show available types on &#8216;-m&#8217;</dd></dl>
<p> Usage with shortcut options: &lt;shortcut option&gt; [&lt;format option&gt; &#8230;] &lt;input data&gt; </p>
<p> For more information and available format options use: &lt;shortcut option&gt; -?|-h|&#8211;help </p>
<p> <code>-r|--addr2ip6_int</code> (-O revnibbles.int) </p>
<p> <code>-r|--addr_to_ip6int</code> (-O revnibbles.int) </p>
<p> <code>-a|--addr2ip6_arpa</code> (-O revnibbles.arpa) </p>
<p> <code>-a|--addr_to_ip6arpa</code> (-O revnibbles.arpa) </p>
<p> <code>-b|--addr_to_bitstring</code> (-O bitstring) </p>
<p> <code> --addr2compaddr</code> (&#8211;printcompressed) </p>
<p> <code> --addr_to_compressed</code> (&#8211;printcompressed) </p>
<p> <code> --addr2uncompaddr</code> (&#8211;printuncompressed) </p>
<p> <code> --addr_to_uncompressed</code> (&#8211;printuncompressed) </p>
<p> <code> --addr_to_base85</code> (-I ipv6addr -O base85) </p>
<p> <code> --base85_to_addr</code> (-I base85 -O ipv6addr) </p>
<p> <code> --mac_to_eui64</code> (-I mac -O eui64) </p>
<p> <code> --addr2fulluncompaddr</code> (&#8211;printfulluncompressed) </p>
<p> <code> --addr_to_fulluncompressed</code> (&#8211;printfulluncompressed) </p>
<p> <code> --addr2if_inet6</code> (-I ipv6addr -O ifinet6) </p>
<p> <code> --addr_to_ifinet6</code> (-I ipv6addr -O ifinet6) </p>
<p> <code> --if_inet62addr</code> (-I ifinet6 -O ipv6addr &#8211;printcompressed) </p>
<p> <code> --ifinet6_to_compressed</code> (-I ifinet6 -O ipv6addr &#8211;printcompressed) </p>
<p> <code> --eui64_to_privacy</code> (-I iid_token -O iid_token -A genprivacyiid) </p>
<p> <code> --ipv4_to_6to4addr</code> (-I ipv4 -O ipv6addr -A conv6to4) </p>
<p> See inline help or documentation for more.</p>
<h2>Reporting Bugs</h2>
<p>Report bugs to &lt;ipv6calc [at] lists.deepspace6.net&gt; or to the authors.<br/>
 Homepage: <a rel="nofollow" href="http://www.deepspace6.net/projects/ipv6calc.html">http://www.deepspace6.net/projects/ipv6calc.html</a></p>
<h2>Examples</h2>
<p>To run this program the standard way type: </p>
<p> ipv6calc &#8211;showinfo -i -m ::1 </p>
<p> ipv6calc &#8211;showinfo -m 127.0.0.1 </p>
<p> ipv6calc &#8211;showinfo &#8211;show_types </p>
<p> ipv6calc &#8211;ipv4_to_6to4addr 127.0.0.1 </p>
<p> ipv6calc &#8211;addr_to_uncompressed ::1 </p>
<p> Usage of filters in pipe mode:</p>
<dl>
<dd>cat &lt;Apache-Logfile&gt; | ipv6calc -E ipv6.db.cc=US,iid-random</dd></dl>
<h2>Copyright</h2>
<p>GPLv2</p>
<h2>Authors</h2>
<p>Peter Bieringer &lt;pb [at] bieringer.de&gt;</p>
