---

title: "netmask(1)"
name: "netmask"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netmask/"
description: "netmask – a netmask generation and conversion program"
---

<p>netmask – a netmask generation and conversion program</p> <h2>SYNOPSIS</h2>
<pre><code>netmask [ options ] spec [ spec ... ]</code></pre><h2>DESCRIPTION</h2>
<p>This program accepts and produces a variety of common network address and netmask formats. Not only can it convert address and netmask notations, but it will optimize the masks to generate the smallest list of rules. This is very handy if you've ever configured a firewall or router and some nasty network administrator before you decided that base 10 numbers were good places to start and end groups of machines.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print a summary of the options</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version number</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Print status/progress information</dd> 
<dt><b>-s</b>, <b>--standard</b></dt> 
<dd>Output address/netmask pairs</dd> 
<dt><b>-c</b>, <b>--cidr</b></dt> 
<dd>Output CIDR format address lists</dd> 
<dt><b>-i</b>, <b>--cisco</b></dt> 
<dd>Output Cisco style address lists</dd> 
<dt><b>-r</b>, <b>--range</b></dt> 
<dd>Output ip address ranges</dd> 
<dt><b>-x</b>, <b>--hex</b></dt> 
<dd>Output address/netmask pairs in hex</dd> 
<dt><b>-o</b>, <b>--octal</b></dt> 
<dd>Output address/netmask pairs in octal</dd> 
<dt><b>-b</b>, <b>--binary</b></dt> 
<dd>Output address/netmask pairs in binary</dd> 
<dt><b>-n</b>, <b>--nodns</b></dt> 
<dd>Disable DNS lookups for addresses</dd>
</dl> <h2>DEFINITIONS</h2>
<p>A <i>spec</i> is an address specification, it can look like:</p>
<dl> 
<dt><i>address</i></dt> 
<dd>One address.</dd> 
<dt><i>address1</i>:<i>address2</i></dt> 
<dd>All addresses from <i>address1</i> to <i>address2</i>.</dd> 
<dt><i>address1</i>:+<i>address2</i></dt> 
<dd>All addresses from <i>address1</i> to <i>address1</i>+<i>address2</i>.</dd> 
<dt><i>address</i>/<i>mask</i></dt> 
<dd>A group starting at <i>address</i> spanning <i>mask</i>.</dd>
</dl>
<p>An <i>address</i> is an internet network address, it can look like:</p>
<dl> 
<dt><i>ftp.gnu.org</i></dt> 
<dd>An internet hostname.</dd> 
<dt><i>209.81.8.252</i></dt> 
<dd>A standard dotted quad internet address notation.</dd> 
<dt><i>100</i></dt> 
<dd>A decimal number (100 in this case).</dd> 
<dt><i>0100</i></dt> 
<dd>An octal number preceded by &quot;0&quot; (64 in this case).</dd> 
<dt><i>0x100</i></dt> 
<dd>A hexadecimal number preceded by &quot;0x&quot; (256 in this case).</dd>
</dl>
<p>A <i>mask</i> is a network mask, it can look like:</p>
<dl> 
<dt><i>255.255.224.0</i></dt> 
<dd>A dotted quad netmask (<b>netmask</b> will complain if it is not a valid netmask).</dd> 
<dt><i>0.0.31.255</i></dt> 
<dd>A Cisco style inverse netmask (with the same checks).</dd> 
<dt><i>8</i></dt> 
<dd>The number of bits set to one from the left (CIDR notation).</dd> 
<dt><i>010</i></dt> 
<dd>The number of bits set to one from the left in octal.</dd> 
<dt><i>0x10</i></dt> 
<dd>The number of bits set to one from the left in hexadecimal.</dd>
</dl> <h2>AUTHOR</h2>
<p><i>netmask</i> was written by Robert Stone. Some algorithm design and optimization was provided by Tom Lear. This manual page was written by Robert Stone.</p> <h2>BUGS</h2>
<p>Let me know if you find any. This man page is a bit more simplistic than I'd like, but I've forgotten most of the groff I once knew.</p> <h2>SEE ALSO</h2>
<p><b>ipchains</b>(1), <b>ipfwadm</b>(8), <b><a href="/docs/linux/man/8-netstat/">netstat</a></b>(8), <b><a href="/docs/linux/man/8-route/">route</a></b>(8), <b>routed</b>(8), <b>gated</b>(8), <b><a href="/docs/linux/man/8-tcpd/">tcpd</a></b>(8)</p>
