---

title: "shorewall6-hosts(5)"
name: "shorewall6-hosts"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-hosts/"
description: "hosts – Shorewall file"
---

<p>hosts – Shorewall file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/hosts</code></pre><h2>DESCRIPTION</h2>
<p>This file is used to define zones in terms of subnets and/or individual IP addresses. Most simple setups don't need to (should not) place anything in this file.</p>
<p>The order of entries in this file is not significant in determining zone composition. Rather, the order that the zones are declared in <b>shorewall-zones</b>[1](5) determines the order in which the records in this file are interpreted.</p>

<p><br/>
<b>Warning</b>
</p><p>The only time that you need this file is when you have more than one zone connected through a single interface.</p>
 
<p><br/>
<b>Warning</b>
</p><p>If you have an entry for a zone and interface in <b>shorewall-interfaces</b>[2](5) then do not include any entries in this file for that same (zone, interface) pair.</p>
 <p>The columns in the file are as follows.</p>
<p><b>ZONE</b> - <i>zone-name</i></p>
<p>The name of a zone declared in <b>shorewall-zones</b>[1](5). You may not list the firewall zone in this column.</p>
<p><b>HOST(S)</b> - <i>interface</i>:{[{<i>address-or-range</i>[<b>,</b><i>address-or-range</i>]...|<b>+</b><i>ipset</i>|<b>dynamic</b>}[<i>exclusion</i>]</p>
<p>The name of an interface defined in the <b>shorewall-interfaces</b>[2](5) file followed by a colon (&quot;:&quot;) and a comma-separated list whose elements are either:</p>
<p>1.The IP <i>address</i> of a host.</p>

<p>2.A network in CIDR format.</p>

<p>3.An IP address range of the form <i>low.address</i>-<i>high.address</i>. Your kernel and iptables must have iprange match support.</p>

<p>4.The name of an <i>ipset</i>.</p>

<p>5.The word <b>dynamic</b> which makes the zone dynamic in that you can use the <b>shorewall add</b> and <b>shorewall delete</b> commands to change to composition of the zone.</p>
<p>You may also exclude certain hosts through use of an <i>exclusion</i> (see <b>shorewall-exclusion</b>[3](5).</p> <p><b>OPTIONS</b> (Optional) - [<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>A comma-separated list of options from the following list. The order in which you list the options is not significant but the list must have no embedded white-space.</p><p><b>blacklist</b></p>
<p>Check packets arriving on this port against the <b>shorewall-blacklist</b>[4](5) file.</p>
<p><b>broadcast</b></p>
<p>Used when you want to include limited broadcasts (destination IP address 255.255.255.255) from the firewall to this zone. Only necessary when:</p>
<p>1.The network specified in the HOST(S) column does not include 255.255.255.255.</p>

<p>2.The zone does not have an entry for this interface in <b>shorewall-interfaces</b>[2](5).</p> <p><b>destonly</b></p>
<p>Normally used with the Multi-cast IP address range (224.0.0.0/4). Specifies that traffic will be sent to the specified net(s) but that no traffic will be received from the net(s).</p>
<p><b>ipsec</b></p>
<p>The zone is accessed via a kernel 2.6 ipsec SA. Note that if the zone named in the ZONE column is specified as an IPSEC zone in the <b>shorewall-zones</b>[1](5) file then you do NOT need to specify the 'ipsec' option here.</p>
<p><b>maclist</b></p>
<p>Connection requests from these hosts are compared against the contents of <b>shorewall-maclist</b>[5](5). If this option is specified, the interface must be an Ethernet NIC or equivalent and must be up before Shorewall is started.</p>
<p><b>mss</b>=<i>mss</i></p>
<p>Added in Shorewall 4.5.2. When present, causes the TCP mss for new connections to/from the hosts given in the HOST(S) column to be clamped at the specified <i>mss</i>.</p>
<p><b>nosmurfs</b></p>
<p>This option only makes sense for ports on a bridge.</p><p>Filter packets for smurfs (packets with a broadcast address as the source).</p>
<p>Smurfs will be optionally logged based on the setting of SMURF_LOG_LEVEL in <b>shorewall.conf</b>[6](5). After logging, the packets are dropped.</p> <p><b>routeback</b></p>
<p>Shorewall should set up the infrastructure to pass packets from this/these address(es) back to themselves. This is necessary if hosts in this group use the services of a transparent proxy that is a member of the group or if DNAT is used to send requests originating from this group to a server in the group.</p>
<p><b>tcpflags</b></p>
<p>Packets arriving from these hosts are checked for certain illegal combinations of TCP flags. Packets found to have such a combination of flags are handled according to the setting of TCP_FLAGS_DISPOSITION after having been logged according to the setting of TCP_FLAGS_LOG_LEVEL.</p> <h2>EXAMPLES</h2>
<p>Example 1</p>
<p>The firewall runs a PPTP server which creates a ppp interface for each remote client. The clients are assigned IP addresses in the network 192.168.3.0/24 and in a zone named 'vpn'.</p> <pre>#ZONE       HOST(S)               OPTIONS
vpn         ppp+:192.168.3.0/24</pre> <h2>FILES</h2>
<p>/etc/shorewall/hosts</p>
<p>/etc/shorewall6/hosts</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[7]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 2.</dt> 
<dd>shorewall-interfaces</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-interfaces.html</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-exclusion</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-exclusion.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall-blacklist</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-blacklist.html</p>
<dl> 
<dt> 5.</dt> 
<dd>shorewall-maclist</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-maclist.html</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 7.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
