---
title: "shorewall6-interfaces(5)"
name: "shorewall6-interfaces"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall6-interfaces/"
description: "interfaces – Shorewall interfaces file"
---

<p>interfaces – Shorewall interfaces file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall[6]/interfaces</code></pre><h2>DESCRIPTION</h2>
<p>The interfaces file serves to define the firewall's network interfaces to Shorewall. The order of entries in this file is not significant in determining zone composition.</p>
<p>Beginning with Shorewall 4.5.3, the interfaces file supports two different formats:</p>
<p>FORMAT 1 (default - deprecated)</p>
<p>There is a BROADCAST column which can be used to specify the broadcast address associated with the interface.</p>
<p>FORMAT 2</p>
<p>The BROADCAST column is omitted.</p>
<p>The format is specified by a line as follows:</p>
<p><b>?FORMAT {1|2}</b></p>
<p>The columns in the file are as follows.</p>
<p><b>ZONE</b> - <i>zone-name</i></p>
<p>Zone for this interface. Must match the name of a zone declared in /etc/shorewall/zones. You may not list the firewall zone in this column.</p><p>If the interface serves multiple zones that will be defined in the <b>shorewall-hosts</b>[1](5) file, you should place &quot;-&quot; in this column.</p>
<p>If there are multiple interfaces to the same zone, you must list them in separate entries.</p>
<p>Example:</p>
 <pre>#ZONE   INTERFACE       BROADCAST
loc     eth1            -
loc     eth2            -</pre> <p><b>INTERFACE</b> - <i>interface</i><b>[:</b><i>port</i><b>]</b></p>
<p>Logical name of interface. Each interface may be listed only once in this file. You may NOT specify the name of a &quot;virtual&quot; interface (e.g., eth0:0) here; see <b>https://shorewall.org/FAQ.htm#faq18</b>[2]. If the <b>physical</b> option is not specified, then the logical name is also the name of the actual interface.</p><p>You may use wildcards here by specifying a prefix followed by the plus sign (&quot;+&quot;). For example, if you want to make an entry that applies to all PPP interfaces, use 'ppp+'; that would match ppp0, ppp1, ppp2, ...</p>
<p>When using Shorewall versions before 4.1.4, care must be exercised when using wildcards where there is another zone that uses a matching specific interface. See <b>shorewall-nesting</b>[3](5) for a discussion of this problem.</p>
<p>Shorewall allows '+' as an interface name, but that usage is deprecated. A better approach is to specify '<b>physical</b>=+' in the OPTIONS column (see below).</p>
<p>There is no need to define the loopback interface (lo) in this file.</p>
<p>If a <i>port</i> is given, then the <i>interface</i> must have been defined previously with the <b>bridge</b> option. The OPTIONS column may not contain the following options when a <i>port</i> is given.</p>
<p>arp_filter</p>
<p>arp_ignore</p>
<p>bridge</p>
<p>log_martians</p>
<p>mss</p>
<p>optional</p>
<p>proxyarp</p>
<p>required</p>
<p>routefilter</p>
<p>sourceroute</p>
<p>upnp</p>
<p>wait</p><p>Beginning with Shorewall 4.5.17, if you specify a zone for the 'lo' interface, then that zone must be defined as type <b>local</b> in <b>shorewall6-zones</b>[4](5).</p>
<p><b>BROADCAST</b> (Optional) - {<b>-</b>|<b>detect</b>|<i>address</i>[,<i>address</i>]...}</p>
<p>Only available if FORMAT 1.</p><p>If you use the special value <b>detect</b>, Shorewall will detect the broadcast address(es) for you if your iptables and kernel include Address Type Match support.</p>
<p>If your iptables and/or kernel lack Address Type Match support then you may list the broadcast address(es) for the network(s) to which the interface belongs. For P-T-P interfaces, this column is left blank. If the interface has multiple addresses on multiple subnets then list the broadcast addresses as a comma-separated list.</p>
<p>If you don't want to give a value for this column but you want to enter a value in the OPTIONS column, enter <b>-</b> in this column.</p> <p><b>OPTIONS</b> (Optional) - [<i>option</i>[<b>,</b><i>option</i>]...]</p>
<p>A comma-separated list of options from the following list. The order in which you list the options is not significant but the list should have no embedded white-space.</p><p><b>accept_ra</b>[={0|1|2}]</p>
<p>IPv6 only; added in Shorewall 4.5.16. Values are:</p><p>0</p>
<p>Do not accept Router Advertisements.</p>
<p>1</p>
<p>Accept Route Advertisements if forwarding is disabled.</p>
<p>2</p>
<p>Overrule forwarding behavior. Accept Route Advertisements even if forwarding is enabled.</p>
<p>If the option is specified without a value, then the value 1 is assumed.</p>

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p> <p><b>arp_filter[={0|1}]</b></p>
<p>IPv4 only. If specified, this interface will only respond to ARP who-has requests for IP addresses configured on the interface. If not specified, the interface can respond to ARP who-has requests for IP addresses on any of the firewall's interface. The interface must be up when Shorewall is started.</p><p>Only those interfaces with the <b>arp_filter</b> option will have their setting changed; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p> <p><b>arp_ignore</b>[=<i>number</i>]</p>
<p>IPv4 only. If specified, this interface will respond to arp requests based on the value of <i>number</i> (defaults to 1).</p><p>1 - reply only if the target IP address is local address configured on the incoming interface</p>
<p>2 - reply only if the target IP address is local address configured on the incoming interface and the sender's IP address is part from same subnet on this interface's address</p>
<p>3 - do not reply for local addresses configured with scope host, only resolutions for global and link</p>
<p>4-7 - reserved</p>
<p>8 - do not reply for all local addresses</p>

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p> 
<p><br/>
<b>Warning</b>
<br/>
Do not specify <b>arp_ignore</b> for any interface involved in <b>Proxy ARP</b>[5].</p> <p><b>blacklist</b></p>
<p>Checks packets arriving on this interface against the <b>shorewall-blacklist</b>[6](5) file.</p><p>Beginning with Shorewall 4.4.13:</p>

<p>•If a <i>zone</i> is given in the ZONES column, then the behavior is as if <b>blacklist</b> had been specified in the IN_OPTIONS column of <b>shorewall-zones</b>[4](5).</p>

<p>•Otherwise, the option is ignored with a warning: <b>WARNING: The 'blacklist' option is ignored on multi-zone interfaces</b></p> <p><b>bridge</b></p>
<p>Designates the interface as a bridge. Beginning with Shorewall 4.4.7, setting this option also sets <b>routeback</b>.</p>
<p><br/>
<b>Note</b>
<br/>
If you have a bridge that you don't intend to define bport zones on, then it is best to omit this option and simply specify <b>routeback</b>.</p> <p><b>dbl={none|src|dst|src-dst}</b></p>
<p>Added in Shorewall 5.0.10. This option defined whether or not dynamic blacklisting is applied to packets entering the firewall through this interface and whether the source address and/or destination address is to be compared against the ipset-based dynamic blacklist (DYNAMIC_BLACKLIST=ipset... in <b><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</b>[7]). The default is determine by the setting of DYNAMIC_BLACKLIST:</p><p>DYNAMIC_BLACKLIST=No</p>
<p>Default is <b>none</b> (e.g., no dynamic blacklist checking).</p>
<p>DYNAMIC_BLACKLIST=Yes</p>
<p>Default is <b>src</b> (e.g., the source IP address is checked).</p>
<p>DYNAMIC_BLACKLIST=ipset[-only]</p>
<p>Default is <b>src</b>.</p>
<p>DYNAMIC_BLACKLIST=ipset[-only],src-dst...</p>
<p>Default is <b>src-dst</b> (e.g., the source IP addresses in checked against the ipset on input and the destination IP address is checked against the ipset on packets originating from the firewall and leaving through this interface).</p>
<p>The normal setting for this option will be <b>dst</b> or <b>none</b> for internal interfaces and <b>src</b> or <b>src-dst</b> for Internet-facing interfaces.</p> <p><b>destonly</b></p>
<p>Added in Shorewall 4.5.17. Causes the compiler to omit rules to handle traffic from this interface.</p>
<p><b>dhcp</b></p>
<p>Specify this option when any of the following are true:</p>
<p>1.the interface gets its IP address via DHCP</p>

<p>2.the interface is used by a DHCP server running on the firewall</p>

<p>3.the interface has a static IP but is on a LAN segment with lots of DHCP clients.</p>

<p>4.the interface is a <b>simple bridge</b>[8] with a DHCP server on one port and DHCP clients on another port.</p>
<p><br/>
<b>Note</b>
<br/>
If you use <b>Shorewall-perl for firewall/bridging</b>[9], then you need to include DHCP-specific rules in <b>shorewall-rules</b>[10](5). DHCP uses UDP ports 67 and 68.</p> <p>This option allows DHCP datagrams to enter and leave the interface.</p> <p><b>forward</b>[={0|1}]</p>
<p>IPv6 only Sets the /proc/sys/net/ipv6/conf/interface/forwarding option to the specified value. If no value is supplied, then 1 is assumed.</p>
<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p> <p><b>ignore[=1]</b></p>
<p>When specified, causes the generated script to ignore up/down events from Shorewall-init for this device. Additionally, the option exempts the interface from hairpin filtering. When '=1' is omitted, the ZONE column must contain '-' and <b>ignore</b> must be the only OPTION.</p><p>Beginning with Shorewall 4.5.5, may be specified as '<b>ignore=1</b>' which only causes the generated script to ignore up/down events from Shorewall-init; hairpin filtering is still applied. In this case, the above restrictions on the ZONE and OPTIONS columns are lifted.</p> <p><b>loopback</b></p>
<p>Added in Shorewall 4.6.6. Designates the interface as the loopback interface. This option is assumed if the interface's physical name is 'lo'. Only one interface man have the <b>loopback</b> option specified.</p>
<p><b>logmartians[={0|1}]</b></p>
<p>IPv4 only. Turn on kernel martian logging (logging of packets with impossible source addresses. It is strongly suggested that if you set <b>routefilter</b> on an interface that you also set <b>logmartians</b>. Even if you do not specify the <b>routefilter</b> option, it is a good idea to specify <b>logmartians</b> because your distribution may have enabled route filtering without you knowing it.</p><p>Only those interfaces with the <b>logmartians</b> option will have their setting changed; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>
<p>To find out if route filtering is set on a given <i>interface</i>, check the contents of /proc/sys/net/ipv4/conf/<i>interface</i>/rp_filter - a non-zero value indicates that route filtering is enabled.</p>
<p>Example:</p>
 <pre>        teastep@lists:~$ <b>cat /proc/sys/net/ipv4/conf/eth0/rp_filter </b>
        1
        teastep@lists:~$ </pre> 

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p>
<p>This option may also be enabled globally in the <b>shorewall.conf</b>[7](5) file.</p>
<p><b>maclist</b></p>
<p>Connection requests from this interface are compared against the contents of <b>shorewall-maclist</b>[11](5). If this option is specified, the interface must be an Ethernet NIC and must be up before Shorewall is started.</p>
<p><b></b><b>mss</b><b>=</b><i>number</i></p>
<p>Added in Shorewall 4.0.3. Causes forwarded TCP SYN packets entering or leaving on this interface to have their MSS field set to the specified <i>number</i>.</p>
<p><b>nets=(</b><b></b><i>net</i><b>[,...])</b></p>
<p>Limit the zone named in the ZONE column to only the listed networks. The parentheses may be omitted if only a single <i>net</i> is given (e.g., nets=192.168.1.0/24). Limited broadcast to the zone is supported. Beginning with Shorewall 4.4.1, multicast traffic to the zone is also supported.</p>
<p><b>nets=dynamic</b></p>
<p>Defines the zone as dynamic. Requires ipset match support in your iptables and kernel. See <b>https://shorewall.org/Dynamic.html</b>[12] for further information.</p>
<p><b>nodbl</b></p>
<p>Added in Shorewall 5.0.8. When specified, dynamic blacklisting is disabled on the interface. Beginning with Shorewall 5.0.10, <b>nodbl</b> is equivalent to <b>dbl=none</b>.</p>
<p><b>nosmurfs</b></p>
<p>IPv4 only. Filter packets for smurfs (packets with a broadcast address as the source).</p><p>Smurfs will be optionally logged based on the setting of SMURF_LOG_LEVEL in <b>shorewall.conf</b>[7](5). After logging, the packets are dropped.</p> <p>omitanycast</p>
<p>IPv6 only. Added in Shorewall 5.2.8.</p><p>Shorewall6 has traditionally generated rules for IPv6 <i>anycast</i> addresses. These rules include:</p>

<p>1.Packets with these destination IP addresses are dropped by REJECT rules.</p>

<p>2.Packets with these source IP addresses are dropped by the 'nosmurfs' interface option and by the 'dropSmurfs' action.</p>

<p>3.Packets with these destination IP addresses are not logged during policy enforcement.</p>

<p>4.Packets with these destination IP addresses are processes by the 'Broadcast' action.</p>
<p>This can be inhibited for individual interfaces by specifying <b>noanycast</b> for those interfaces.</p>

<p><br/>
<b>Note</b>
<br/>
RFC 2526 describes IPv6 subnet anycast addresses. The RFC makes a distinction between subnets with &quot;IPv6 address types required to have 64-bit interface identifiers in EUI-64 format&quot; and all other subnets. When generating these anycast addresses, the Shorewall compiler does not make this distinction and unconditionally assumes that the last 128 addresses in the subnet are reserved as anycast addresses.</p> <p><b>optional</b></p>
<p>This option indicates that the firewall should be able to start, even if the interface is not usable for handling traffic. It allows use of the <b>enable</b> and <b>disable</b> commands on the interface.</p><p>When <b>optional</b> is specified for an interface, Shorewall will be silent when:</p>

<p>•a /proc/sys/net/ipv[46]/conf/ entry for the interface cannot be modified (including for proxy ARP or proxy NDP).</p>

<p>•The first address of the interface cannot be obtained.</p>

<p>•The gateway of the interface can not be obtained (provider interface).</p>

<p>•The interface has been disabled using the <b>disable</b> command.</p>
<p>May not be specified with <b>required</b>.</p> <p><b>physical</b>=<b></b><i>name</i></p>
<p>Added in Shorewall 4.4.4. When specified, the interface or port name in the INTERFACE column is a logical name that refers to the name given in this option. It is useful when you want to specify the same wildcard port name on two or more bridges. See <b>https://shorewall.org/bridge-Shorewall-perl.html#Multiple</b>[13].</p><p>If the <i>interface</i> name is a wildcard name (ends with '+'), then the physical <i>name</i> must also end in '+'. The physical <i>name</i> may end in '+' (or be exactly '+') when the <i>interface</i> name is not a wildcard name.</p>
<p>If <b>physical</b> is not specified, then it's value defaults to the <i>interface</i> name.</p> <p><b>proxyarp[={0|1}]</b></p>
<p>IPv4 only. Sets /proc/sys/net/ipv4/conf/<i>interface</i>/proxy_arp. Do NOT use this option if you are employing Proxy ARP through entries in <b>shorewall-proxyarp</b>[14](5). This option is intended solely for use with Proxy ARP sub-networking as described at: <b>http://tldp.org/HOWTO/Proxy-ARP-Subnet/index.html.</b>[15]</p>
<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p>
<p>Only those interfaces with the <b>proxyarp</b> option will have their setting changed; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>
<p><b>proxyndp</b>[={0|1}]</p>
<p>IPv6 only. Sets /proc/sys/net/ipv6/conf/<i>interface</i>/proxy_ndp.</p>
<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p>
<p>Only those interfaces with the <b>proxyndp</b> option will have their setting changed; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>
<p><b>required</b></p>
<p>Added in Shorewall 4.4.10. If this option is set, the firewall will fail to start if the interface is not usable. May not be specified together with <b>optional</b>.</p>
<p><b>routeback[={0|1}]</b></p>
<p>If specified, indicates that Shorewall should include rules that allow traffic arriving on this interface to be routed back out that same interface. This option is also required when you have used a wildcard in the INTERFACE column if you want to allow traffic between the interfaces that match the wildcard.</p><p>Beginning with Shorewall 4.4.20, if you specify this option, then you should also specify either <b>sfilter</b> (see below) or <b>routefilter</b> on all interfaces (see below).</p>
<p>Beginning with Shorewall 4.5.18, you may specify this option to explicitly reset (e.g., <b>routeback=0</b>). This can be used to override Shorewall's default setting for bridge devices which is <b>routeback=1</b>.</p> <p><b>routefilter[={0|1|2}]</b></p>
<p>IPv4 only. Turn on kernel route filtering for this interface (anti-spoofing measure).</p><p>Only those interfaces with the <b>routefilter</b> option will have their setting changes; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>
<p>The value 2 is only available with Shorewall 4.4.5.1 and later when the kernel version is 2.6.31 or later. It specifies a loose form of reverse path filtering.</p>

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p>
<p>This option can also be enabled globally via the ROUTE_FILTER option in the <b>shorewall.conf</b>[7](5) file.</p>
<p><br/>
<b>Important</b>
<br/>
If ROUTE_FILTER=Yes in <b>shorewall.conf</b>[7](5), or if your distribution sets net.ipv4.conf.all.rp_filter=1 in /etc/sysctl.conf, then setting <b>routefilter</b>=0 in an <i>interface</i> entry will not disable route filtering on that <i>interface</i>! The effective setting for an <i>interface</i> is the maximum of the contents of /proc/sys/net/ipv4/conf/all/rp_filter and the routefilter setting specified in this file (/proc/sys/net/ipv4/conf/<i>interface</i>/rp_filter).</p> 
<p><br/>
<b>Note</b>
<br/>
There are certain cases where <b>routefilter</b> cannot be used on an interface:</p>
<p>•If USE_DEFAULT_RT=Yes in <b>shorewall.conf</b>[7](5) and the interface is listed in <b>shorewall-providers</b>[16](5).</p>

<p>•If there is an entry for the interface in <b>shorewall-providers</b>[16](5) that doesn't specify the <b>balance</b> option.</p>

<p>•If IPSEC is used to allow a road-warrior to have a local address, then any interface through which the road-warrior might connect cannot specify <b>routefilter</b>.</p>

<p>Beginning with Shorewall 5.1.1, when <b>routefilter</b> is set to a non-zero value, the <b>logmartians</b> option is also implicitly set. If you actually want route filtering without logging, then you must also specify <b>logmartians=0</b> after <b>routefilter</b>.</p>
<p><b>rpfilter</b></p>
<p>Added in Shorewall 4.5.7. This is an anti-spoofing measure that requires the 'RPFilter Match' capability in your iptables and kernel. It provides a more efficient alternative to the <b>sfilter</b> option below. It performs a function similar to <b>routefilter</b> (see above) but works with Multi-ISP configurations that do not use balanced routes.</p>
<p><b>sfilter=(</b><b></b><i>net</i><b>[,...])</b></p>
<p>Added in Shorewall 4.4.20. This option provides an anti-spoofing alternative to <b>routefilter</b> on interfaces where that option cannot be used, but where the <b>routeback</b> option is required (on a bridge, for example). On these interfaces, <b>sfilter</b> should list those local networks that are connected to the firewall through other interfaces.</p>
<p><b>sourceroute[={0|1}]</b></p>
<p>If this option is not specified for an interface, then source-routed packets will not be accepted from that interface unless it has been explicitly enabled via sysconf. Only set this option to 1 (enable source routing) if you know what you are doing. This might represent a security risk and is usually unneeded.</p><p>Only those interfaces with the <b>sourceroute</b> option will have their setting changed; the value assigned to the setting will be the value specified (if any) or 1 if no value is given.</p>

<p><br/>
<b>Note</b>
<br/>
This option does not work with a wild-card <b>physical</b> name (e.g., eth0.+). Beginning with Shorewall 5.1.10, If this option is specified, a warning is issued and the option is ignored.</p> <p><b>tcpflags[={0|1}]</b></p>
<p>Packets arriving on this interface are checked for certain illegal combinations of TCP flags. Packets found to have such a combination of flags are handled according to the setting of TCP_FLAGS_DISPOSITION after having been logged according to the setting of TCP_FLAGS_LOG_LEVEL.</p><p>Beginning with Shorewall 4.6.0, tcpflags=1 is the default. To disable this option, specify tcpflags=0.</p> <p><b>unmanaged</b></p>
<p>Added in Shorewall 4.5.18. Causes all traffic between the firewall and hosts on the interface to be accepted. When this option is given:</p>
<p>•The ZONE column must contain '-'.</p>

<p>•Only the following other options are allowed with <b>unmanaged</b>:</p><p><b>arp_filter</b></p>
<p><b>arp_ignore</b></p>
<p><b>ignore</b></p>
<p><b>routefilter</b></p>
<p><b>optional</b></p>
<p><b>physical</b></p>
<p><b>routefilter</b></p>
<p><b>proxyarp</b></p>
<p><b>proxyudp</b></p>
<p><b>sourceroute</b></p> <p><b>upnp</b></p>
<p>Incoming requests from this interface may be remapped via UPNP (upnpd). See <b>https://shorewall.org/UPnP.html</b>[17]. Supported in IPv4 and in IPv6 in Shorewall 5.1.4 and later.</p>
<p><b>upnpclient</b></p>
<p>This option is intended for laptop users who always run Shorewall on their system yet need to run UPnP-enabled client apps such as Transmission (BitTorrent client). The option causes Shorewall to detect the default gateway through the interface and to accept UDP packets from that gateway. Note that, like all aspects of UPnP, this is a security hole so use this option at your own risk. Supported in IPv4 and in IPv6 in Shorewall 5.1.4 and later.</p>
<p><b>wait</b>=<i>seconds</i></p>
<p>Added in Shorewall 4.4.10. Causes the generated script to wait up to <i>seconds</i> seconds for the interface to become usable before applying the <b>required</b> or <b>optional</b> options.</p> <h2>EXAMPLE</h2>
<p>IPv4 Example 1:</p>
<p>Suppose you have eth0 connected to a DSL modem and eth1 connected to your local network and that your local subnet is 192.168.1.0/24. The interface gets its IP address via DHCP from subnet 206.191.149.192/27. You have a DMZ with subnet 192.168.2.0/24 using eth2. Your iptables and/or kernel do not support &quot;Address Type Match&quot; and you prefer to specify broadcast addresses explicitly rather than having Shorewall detect them.</p><p>Your entries for this setup would look like:</p>
 <pre>?FORMAT 1
#ZONE   INTERFACE BROADCAST        OPTIONS
net     eth0      206.191.149.223  dhcp
loc     eth1      192.168.1.255
dmz     eth2      192.168.2.255</pre> <p>Example 2:</p>
<p>The same configuration without specifying broadcast addresses is:</p> <pre>?FORMAT 2
#ZONE   INTERFACE OPTIONS
net     eth0      dhcp
loc     eth1      
dmz     eth2</pre> <p>Example 3:</p>
<p>You have a simple dial-in system with no Ethernet connections.</p> <pre>?FORMAT 2
#ZONE   INTERFACE OPTIONS
net     ppp0      -</pre> <p>Example 4 (Shorewall 4.4.9 and later):</p>
<p>You have a bridge with no IP address and you want to allow traffic through the bridge.</p> <pre>?FORMAT 2
#ZONE   INTERFACE OPTIONS
-       br0       bridge</pre> <h2>FILES</h2>
<p>/etc/shorewall/interfaces</p>
<p>/etc/shorewall6/interfaces</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[18]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall-hosts</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-hosts.html</p>
<dl> 
<dt> 2.</dt> 
<dd>https://shorewall.org/FAQ.htm#faq18</dd>
</dl>
<p>https://shorewall.org/FAQ.htm#faq18</p>
<dl> 
<dt> 3.</dt> 
<dd>shorewall-nesting</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-nesting.html</p>
<dl> 
<dt> 4.</dt> 
<dd>shorewall6-zones</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-zones.html</p>
<dl> 
<dt> 5.</dt> 
<dd>Proxy ARP</dd>
</dl>
<p>https://shorewall.org/ProxyARP.htm</p>
<dl> 
<dt> 6.</dt> 
<dd>shorewall-blacklist</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-blacklist.html</p>
<dl> 
<dt> 7.</dt> 
<dd><a href="/docs/linux/man/5-shorewall-conf/">shorewall.conf</a>(5)</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
<dl> 
<dt> 8.</dt> 
<dd>simple bridge</dd>
</dl>
<p>https://shorewall.org/SimpleBridge.html</p>
<dl> 
<dt> 9.</dt> 
<dd>Shorewall-perl for firewall/bridging</dd>
</dl>
<p>https://shorewall.org/bridge-Shorewall-perl.html</p>
<dl> 
<dt>10.</dt> 
<dd>shorewall-rules</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-rules.html</p>
<dl> 
<dt>11.</dt> 
<dd>shorewall-maclist</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-maclist.html</p>
<dl> 
<dt>12.</dt> 
<dd>https://shorewall.org/Dynamic.html</dd>
</dl>
<p>https://shorewall.org/Dynamic.html</p>
<dl> 
<dt>13.</dt> 
<dd>https://shorewall.org/bridge-Shorewall-perl.html#Multiple</dd>
</dl>
<p>https://shorewall.org/bridge-Shorewall-perl.html#Multiple</p>
<dl> 
<dt>14.</dt> 
<dd>shorewall-proxyarp</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-proxyarp.html</p>
<dl> 
<dt>15.</dt> 
<dd>http://tldp.org/HOWTO/Proxy-ARP-Subnet/index.html.</dd>
</dl>
<p>http://tldp.org/HOWTO/Proxy-ARP-Subnet/index.html</p>
<dl> 
<dt>16.</dt> 
<dd>shorewall-providers</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall-providers.html</p>
<dl> 
<dt>17.</dt> 
<dd>https://shorewall.org/UPnP.html</dd>
</dl>
<p>https://shorewall.org/UPnP.html</p>
<dl> 
<dt>18.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
