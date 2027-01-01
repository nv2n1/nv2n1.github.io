---
title: "shorewall-addresses(5)"
name: "shorewall-addresses"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-addresses/"
description: "addresses – Specifying addresses within a Shorewall configuration"
---

<p>addresses – Specifying addresses within a Shorewall configuration</p> <h2>DESCRIPTION</h2>
<p>In both Shorewall and Shorewall6, there are two basic types of addresses:</p>
<p>Host Address</p>
<p>This address type refers to a single host.</p><p>In IPv4, the format is <i>i.j.k.l</i> where <i>i</i> through <i>l</i> are decimal numbers between 1 and 255.</p>
<p>In IPv6, the format is <i>a:b:c:d:e:f:g:h</i> where <i>a</i> through <i>h</i> consist of 1 to 4 hexadecimal digits (leading zeros may be omitted). a single series of 0 addresses may be omitted. For example 2001:227:e857:1:0:0:0:0:1 may be written 2001:227:e857:1::1.</p> <p>Network Address</p>
<p>A network address refers to 1 or more hosts and consists of a host address followed by a slash (&quot;/&quot;) and a Variable Length Subnet Mask (VLSM). This is known as Classless Internet Domain Routing (CIDR) notation.</p><p>The VLSM is a decimal number. For IPv4, it is in the range 0 through 32. For IPv6, the range is 0 through 128. The number represents the number of leading bits in the address that represent the network address; the remainder of the bits are a host address and are generally given as zero.</p>
<p>Examples:</p>
<p>IPv4: 192.168.1.0/24</p>
<p>IPv6: 2001:227:e857:1:0:0:0:0:1/64</p> <p>In the Shorewall documentation and manpages, we have tried to make it clear which type of address is accepted in each specific case.</p>
<p>Because Shorewall uses a colon (&quot;:&quot;) as a separator in many contexts, IPv6 addresses are best written using the standard convention in which the address itself is enclosed in square brackets:</p>
<p>[2001:227:e857:1::1]</p>
<p>[2001:227:e857:1::]/64</p> <h2>SPECIFYING SOURCE AND DEST</h2>
<p>Entries in Shorewall configuration files often deal with the source (SOURCE) and destination (DEST) of connections and Shorewall implements a uniform way for specifying them.</p>
<p>A SOURCE or DEST consists of one to three parts separated by colons (&quot;:&quot;):</p>

<p>1.ZONE — The name of a zone declared in /etc/shorewall/zones or /etc/shorewall6/zones. This part is only available in the rules file (/etc/shorewall/rules, /etc/shorewall/blrules,/etc/shorewall6/rules and /etc/shorewall6/blrules).</p>

<p>2.INTERFACE — The name of an interface that matches an entry in /etc/shorewall/interfaces (/etc/shorewall6/interfaces).</p><p>Beginning with Shorweall 5.2.1, the <i>interface</i> may be preceded with '!' which matches all interfaces except the one specified.</p> 
<p>3.ADDRESS LIST — A list of one or more addresses (host or network) or address ranges, separated by commas. In an IPv6 configuration, this list must be included in square or angled brackets (&quot;[...]&quot; or &quot;&lt;...&gt;&quot;). The list may have exclusion.</p>
<p>Examples.</p>

<p>1.All hosts in the <b>net</b> zone — <b>net</b></p>

<p>2.Subnet 192.168.1.0/29 in the <b>loc</b> zone — <b>loc:192.168.1.0/29</b></p>

<p>3.All hosts in the net zone connecting through ppp0 — <b>net:ppp0</b></p>

<p>4.All hosts interfaced by eth3 — <b>eth3</b></p>

<p>5.Subnet 10.0.1.0/24 interfacing through eth2 — <b>eth2:10.0.1.0/24</b></p>

<p>6.Host 2002:ce7c:92b4:1:a00:27ff:feb1:46a9 in the <b>loc</b> zone — <b>loc:[2002:ce7c:92b4:1:a00:27ff:feb1:46a9]</b></p>

<p>7.The primary IP address of eth0 in the $FW zone - <b>$FW:&amp;eth0</b></p>

<p>8.All hosts in Vatican City - <b>net:^VA</b> (Requires the <i>GeoIP Match</i> capability).</p> <h2>IP ADDRESS RANGES</h2>
<p>If you kernel and iptables have <i>IP Range match support</i>, you may use IP address ranges in Shorewall configuration file entries; IP address ranges have the syntax &lt;<i>low IP address</i>&gt;-&lt;<i>high IP address</i>&gt;.</p>
<p>Example: 192.168.1.5-192.168.1.12.</p> <h2></h2> <h2>SEE ALSO</h2>
<p>For more information about addressing, see the<b>Setup Guide</b>[1].</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Setup Guide</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall_setup_guide.htm#Addressing</p>
