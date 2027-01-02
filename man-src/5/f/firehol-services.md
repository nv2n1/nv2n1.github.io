---
title: "firehol-services(5)"
name: "firehol-services"
section: "5"
letter: "f"
url: "/docs/linux/man/5-firehol-services/"
description: "firehol-services – FireHOL services list"
---

<p>firehol-services – FireHOL services list</p> <h2>SYNOPSIS</h2>
<p>AH all amanda any anystateless apcupsd apcupsdnis aptproxy asterisk</p><p>cups custom cvspserver</p><p>darkstat daytime dcc dcpp dhcp dhcprelay dhcpv6 dict distcc dns</p><p>echo emule eserver ESP</p><p>finger ftp</p><p>gift giftui gkrellmd GRE</p><p>h323 heartbeat http httpalt https hylafax</p><p>iax iax2 ICMP icmp ICMPV6 icmpv6 icp ident imap imaps ipsecnatt ipv6error ipv6mld ipv6neigh ipv6router irc isakmp</p><p>jabber jabberd</p><p>l2tp ldap ldaps lpd</p><p>microsoft_ds mms msn msnp ms_ds multicast mysql</p><p>netbackup netbios_dgm netbios_ns netbios_ssn nfs nis nntp nntps nrpe ntp nut nxserver</p><p>openvpn oracle OSPF</p><p>ping pop3 pop3s portmap postgres pptp privoxy</p><p>radius radiusold radiusoldproxy radiusproxy rdp rndc rsync rtp</p><p>samba sane sip smtp smtps snmp snmptrap socks squid ssh stun submission sunrpc swat syslog</p><p>telnet tftp time timestamp tomcat</p><p>upnp uucp</p><p>vmware vmwareauth vmwareweb vnc</p><p>webcache webmin whois</p><p>xbox xdmcp</p><h2>DESCRIPTION</h2> <h3>service: AH</h3>
<dl> 
<dt>IPSec Authentication Header (AH)</dt> 
<dd>Example:</dd>
<dd> <pre>  server AH accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>51/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-AH]</dd>
</dl>
<p>Notes</p> <p>For more information see this http://web.archive.org/web/20100918134143/http://www.freeswan.org/freeswan_trees/freeswan-1.99/doc/ipsec.html#AH.ipsec Archive of the FreeS/WAN documentation and <a href="http://www.ietf.org/rfc/rfc2402.txt">RFC 2402</a>. [WIKI-AH]: http://en.wikipedia.org/wiki/IPsec#Authentication_Header</p> <h3>service: all</h3>
<dl> 
<dt>Match all traffic</dt> 
<dd>Example:</dd>
<dd> <pre>  server all accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_ftp <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_FTP.html">CONFIG_NF_CONNTRACK_FTP</a></dd> 
<dt>•</dt> 
<dd>nf_conntrack_irc <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_IRC.html">CONFIG_NF_CONNTRACK_IRC</a></dd> 
<dt>•</dt> 
<dd>nf_conntrack_sip <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_SIP.html">CONFIG_NF_CONNTRACK_SIP</a></dd> 
<dt>•</dt> 
<dd>nf_conntrack_pptp <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_PPTP.html">CONFIG_NF_CONNTRACK_PPTP</a></dd> 
<dt>•</dt> 
<dd>nf_conntrack_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_CT_PROTO_GRE.html">CONFIG_NF_CT_PROTO_GRE</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_ftp <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_FTP.html">CONFIG_NF_NAT_FTP</a></dd> 
<dt>•</dt> 
<dd>nf_nat_irc <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_IRC.html">CONFIG_NF_NAT_IRC</a></dd> 
<dt>•</dt> 
<dd>nf_nat_sip <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_SIP.html">CONFIG_NF_NAT_SIP</a></dd> 
<dt>•</dt> 
<dd>nf_nat_pptp <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_PPTP.html">CONFIG_NF_NAT_PPTP</a></dd> 
<dt>•</dt> 
<dd>nf_nat_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_PROTO_GRE.html">CONFIG_NF_NAT_PROTO_GRE</a></dd>
</dl>
<p>Notes</p> <p>Matches all traffic (all protocols, ports, etc.). Note that to provide “connections in one direction with replies” semantics, the kernel connection tracker is still used: this will therefore still not match packets if they are not understood as part of a connection (e.g. some ICMPv6 packets, requests and replies taking different routes, complex protocols with no helper loaded).</p>
<p>This service may indirectly setup a set of other services, if they require kernel modules to be loaded. The following complex services are activated:</p> <h3>service: amanda</h3>
<dl> 
<dt>Advanced Maryland Automatic Network Disk Archiver</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/10080</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_amanda <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_AMANDA.html">CONFIG_NF_CONNTRACK_AMANDA</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_amanda <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_AMANDA.html">CONFIG_NF_NAT_AMANDA</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.amanda.org/">Homepage</a></dd> 
<dt>•</dt> 
<dd>http://en.wikipedia.org/wiki/Advanced_Maryland_Automatic_Network_Disk_Archiver Wikipedia</dd>
</dl> <h3>service: any</h3>
<dl> 
<dt>Match all traffic (without modules or indirect)</dt> 
<dd>Example:</dd>
<dd> <pre>  server any *myname* accept proto 47
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Notes</p> <p>Matches all traffic (all protocols, ports, etc), but does not care about kernel modules and does not activate any other service indirectly. In combination with the firehol-params(5) this service can match unusual traffic (e.g. GRE - protocol 47).</p>
<p>Note that you have to supply your own name in addition to “any”.</p> <h3>service: anystateless</h3>
<dl> 
<dt>Match all traffic statelessly</dt> 
<dd>Example:</dd>
<dd> <pre>  server anystateless *myname* accept proto 47
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>all</dd>
</dl>
<p>Notes</p> <p>Matches all traffic (all protocols, ports, etc), but does not care about kernel modules and does not activate any other service indirectly. In combination with the firehol-params(5) this service can match unusual traffic (e.g. GRE - protocol 47).</p>
<p>This service is identical to “any” but does not care about the state of traffic.</p>
<p>Note that you have to supply your own name in addition to “anystateless”.</p> <h3>service: apcupsd</h3>
<dl> 
<dt>APC UPS Daemon</dt> 
<dd>Example:</dd>
<dd> <pre>  server apcupsd accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/6544</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-apcupsd]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-apcupsd]</dd>
</dl>
<p>Notes</p> <p>This service must be defined as “server apcupsd accept” on all machines not directly connected to the UPS (i.e. slaves).</p>
<p>Note that the port defined here is not the default port (6666) used if you download and compile APCUPSD, since the default conflicts with IRC and many distributions (like Debian) have changed this to 6544.</p>
<p>You can define port 6544 in APCUPSD, by changing the value of NETPORT in its configuration file, or overwrite this FireHOL service definition using the procedures described in Adding Services in firehol.conf(5). [HOME-apcupsd]: http://www.apcupsd.com [WIKI-apcupsd]: http://en.wikipedia.org/wiki/Apcupsd</p> <h3>service: apcupsdnis</h3>
<dl> 
<dt>APC UPS Daemon Network Information Server</dt> 
<dd>Example:</dd>
<dd> <pre>  server apcupsdnis accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3551</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-apcupsdnis]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-apcupsdnis]</dd>
</dl>
<p>Notes</p> <p>This service allows the remote WEB interfaces of <a href="http://www.apcupsd.com/">APCUPSD</a>, to connect and get information from the server directly connected to the UPS device. [HOME-apcupsdnis]: http://www.apcupsd.com [WIKI-apcupsdnis]: http://en.wikipedia.org/wiki/Apcupsd</p> <h3>service: aptproxy</h3>
<dl> 
<dt>Advanced Packaging Tool Proxy</dt> 
<dd>Example:</dd>
<dd> <pre>  server aptproxy accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/9999</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Apt-proxy">Wikipedia</a></dd>
</dl> <h3>service: asterisk</h3>
<dl> 
<dt>Asterisk PABX</dt> 
<dd>Example:</dd>
<dd> <pre>  server asterisk accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5038</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-asterisk]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-asterisk]</dd>
</dl>
<p>Notes</p> <p>This service refers only to the manager interface of asterisk. You should normally enable sip, h323, rtp, etc. at the firewall level, if you enable the relative channel drivers of asterisk. [HOME-asterisk]: http://www.asterisk.org [WIKI-asterisk]: http://en.wikipedia.org/wiki/Asterisk_PBX</p> <h3>service: cups</h3>
<dl> 
<dt>Common UNIX Printing System</dt> 
<dd>Example:</dd>
<dd> <pre>  server cups accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/631 udp/631</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.cups.org">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Common_Unix_Printing_System">Wikipedia</a></dd>
</dl> <h3>service: custom</h3>
<dl> 
<dt>Custom definitions</dt> 
<dd>Example:</dd>
<dd> <pre>  server custom myimap tcp/143 default accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>custom</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Notes</p> <p>The full syntax is:</p>
<p><i>subcommand</i> custom <i>name</i> <i>svr-proto/ports</i> <i>cli-ports</i> <i>action</i> <i>params</i></p>
<p>This service is used by FireHOL to allow you create rules for services which do not have a definition.</p>
<p>subcommand, <i>action</i> and <i>params</i> have their usual meanings.</p>
<p>A <i>name</i> must be supplied along with server ports in the form <i>proto/range</i> and client ports which takes only a <i>range</i>.</p>
<p>To define services with the built-in extension mechanism to avoid the need for custom services, see Adding Services in firehol.conf(5).</p> <h3>service: cvspserver</h3>
<dl> 
<dt>Concurrent Versions System</dt> 
<dd>Example:</dd>
<dd> <pre>  server cvspserver accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/2401</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.nongnu.org/cvs/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Concurrent_Versions_System">Wikipedia</a></dd>
</dl> <h3>service: darkstat</h3>
<dl> 
<dt>Darkstat network traffic analyser</dt> 
<dd>Example:</dd>
<dd> <pre>  server darkstat accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/666</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="https://unix4lyfe.org/darkstat/">Homepage</a></dd>
</dl> <h3>service: daytime</h3>
<dl> 
<dt>Daytime Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server daytime accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/13</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Daytime_Protocol">Wikipedia</a></dd>
</dl> <h3>service: dcc</h3>
<dl> 
<dt>Distributed Checksum Clearinghouse</dt> 
<dd>Example:</dd>
<dd> <pre>  server dcc accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/6277</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dcc]</dd>
</dl>
<p>Notes</p> <p>See also this <a href="http://www.rhyolite.com/dcc/FAQ.html#firewall-ports">DCC FAQ</a>. [WIKI-dcc]: http://en.wikipedia.org/wiki/Distributed_Checksum_Clearinghouse</p> <h3>service: dcpp</h3>
<dl> 
<dt>Direct Connect++ P2P</dt> 
<dd>Example:</dd>
<dd> <pre>  server dcpp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1412 udp/1412</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://dcplusplus.sourceforge.net">Homepage</a></dd>
</dl> <h3>service: dhcp</h3>
<dl> 
<dt>Dynamic Host Configuration Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server dhcp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/67</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>68</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dhcp]</dd>
</dl>
<p>Notes</p> <p>The dhcp service is implemented as stateless rules.</p>
<p>DHCP clients broadcast to the network (src 0.0.0.0 dst 255.255.255.255) to find a DHCP server. If the DHCP service was stateful the iptables connection tracker would not match the packets and deny to send the reply.</p>
<p>Note that this change does not affect the security of either DHCP servers or clients, since only the specific ports are allowed (there is no random port at either the server or the client side).</p>
<p>Note also that the “server dhcp accept” or “client dhcp accept” commands should placed within interfaces that do not have src and / or dst defined (because of the initial broadcast).</p>
<p>You can overcome this problem by placing the DHCP service on a separate interface, without a src or dst but with a policy return. Place this interface before the one that defines the rest of the services.</p>
<p>For example:</p>
<p>interface eth0 dhcp</p>
<p>policy return</p>
<p>server dhcp accept</p>
<p>interface eth0 lan src &quot;$mylan&quot; dst &quot;$myip&quot;</p>
<p>client all accept</p>
<p>For example: interface eth0 dhcp policy return server dhcp accept interface eth0 lan src &quot;$mylan&quot; dst &quot;$myip&quot; client all accept</p>
<p>This service implicitly sets its client or server to ipv4 mode. [WIKI-dhcp]: http://en.wikipedia.org/wiki/Dhcp</p> <h3>service: dhcprelay</h3>
<dl> 
<dt>DHCP Relay</dt> 
<dd>Example:</dd>
<dd> <pre>  server dhcprelay accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/67</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>67</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dhcprelay]</dd>
</dl>
<p>Notes</p> <p>From RFC 1812 section 9.1.2:</p>
<p>In many cases, BOOTP clients and their associated BOOTP server(s) do not reside on the same IP (sub)network. In such cases, a third-party agent is required to transfer BOOTP messages between clients and servers. Such an agent was originally referred to as a BOOTP forwarding agent. However, to avoid confusion with the IP forwarding function of a router, the name BOOTP relay agent has been adopted instead.</p>
<p>For more information about DHCP Relay see section 9.1.2 of <a href="http://www.ietf.org/rfc/rfc1812.txt">RFC 1812</a> and section 4 of <a href="http://www.ietf.org/rfc/rfc1542.txt">RFC 1542</a> [WIKI-dhcprelay]: http://en.wikipedia.org/wiki/Dynamic_Host_Configuration_Protocol#DHCP_relaying</p> <h3>service: dhcpv6</h3>
<dl> 
<dt>Dynamic Host Configuration Protocol for IPv6</dt> 
<dd>Example:</dd>
<dd> <pre>  server dhcpv6 accept
  client dhcpv6 accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/547</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/546</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dhcpv6]</dd>
</dl>
<p>Notes</p> <p>The dhcp service is implemented as stateless rules. It cannot be stateful as the connection tracker will not match a unicast reply to a broadcast request. Further, if you wish to add src/dst rule parameters, you must account for both the broadcast and link-local network prefixes.</p>
<p>Clients broadcast from a link-local address to the multicast address ff02::1:2 on UDP port 547 to find a server. The server sends a unicast reply back to the client which listens on UDP port 546.</p>
<p>For a FireHOL interface, creating a client will allow sending to port 547 and receiving on port 546. Creating a server allows sending to port 546 and receiving on port 547.</p>
<p>Unlike DHCP for IPv4, the source ports to be used are not defined in DHCPv6 - see section 5.2 of <a href="http://www.ietf.org/rfc/rfc3315.txt">RFC3315</a>. Some servers are known to make use of this to send from arbitrary ports, so FireHOL does not assume a source port.</p>
<p>This service implicitly sets its client or server to ipv6 mode. [WIKI-dhcpv6]: https://en.wikipedia.org/wiki/DHCPv6</p> <h3>service: dict</h3>
<dl> 
<dt>Dictionary Server Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server dict accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/2628</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dict]</dd>
</dl>
<p>Notes</p> <p>See <a href="http://www.ietf.org/rfc/rfc2229.txt">RFC2229</a>. [WIKI-dict]: http://en.wikipedia.org/wiki/DICT</p> <h3>service: distcc</h3>
<dl> 
<dt>Distributed CC</dt> 
<dd>Example:</dd>
<dd> <pre>  server distcc accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3632</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-distcc]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-distcc]</dd>
</dl>
<p>Notes</p> <p>For distcc security, please check the <a href="http://distcc.googlecode.com/svn/trunk/doc/web/security.html">distcc security design</a>. [HOME-distcc]: https://code.google.com/p/distcc/ [WIKI-distcc]: http://en.wikipedia.org/wiki/Distcc</p> <h3>service: dns</h3>
<dl> 
<dt>Domain Name System</dt> 
<dd>Example:</dd>
<dd> <pre>  server dns accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/53 tcp/53</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-dns]</dd>
</dl>
<p>Notes</p> <p>On very busy DNS servers you may see a few dropped DNS packets in your logs. This is normal. The iptables connection tracker will timeout the session and lose unmatched DNS packets that arrive too late to be useful. [WIKI-dns]: http://en.wikipedia.org/wiki/Domain_Name_System</p> <h3>service: echo</h3>
<dl> 
<dt>Echo Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server echo accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/7</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Echo_Protocol">Wikipedia</a></dd>
</dl> <h3>service: emule</h3>
<dl> 
<dt>eMule (Donkey network client)</dt> 
<dd>Example:</dd>
<dd> <pre>  client emule accept src 192.0.2.1
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-emule]</dd>
</dl>
<p>Notes</p> <p>According to http://www.emule-project.net/home/perl/help.cgi?l=1&amp;rm=show_topic&amp;topic_id=122 eMule Port Definitions, FireHOL defines:</p>
<dl> 
<dt>•</dt> 
<dd>Accept from any client port to the server at tcp/4661</dd> 
<dt>•</dt> 
<dd>Accept from any client port to the server at tcp/4662</dd> 
<dt>•</dt> 
<dd>Accept from any client port to the server at udp/4665</dd> 
<dt>•</dt> 
<dd>Accept from any client port to the server at udp/4672</dd> 
<dt>•</dt> 
<dd>Accept from any server port to the client at tcp/4662</dd> 
<dt>•</dt> 
<dd>Accept from any server port to the client at udp/4672</dd>
</dl>
<p>Use the FireHOL firehol-client(5) command to match the eMule client.</p>
<p>Please note that the eMule client is an HTTP client also. [HOME-emule]: http://www.emule-project.com</p> <h3>service: eserver</h3>
<dl> 
<dt>eDonkey network server</dt> 
<dd>Example:</dd>
<dd> <pre>  server eserver accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/4661 udp/4661 udp/4665</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Eserver">Wikipedia</a></dd>
</dl> <h3>service: ESP</h3>
<dl> 
<dt>IPSec Encapsulated Security Payload (ESP)</dt> 
<dd>Example:</dd>
<dd> <pre>  server ESP accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>50/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ESP]</dd>
</dl>
<p>Notes</p> <p>For more information see this http://web.archive.org/web/20100918134143/http://www.freeswan.org/freeswan_trees/freeswan-1.99/doc/ipsec.html#ESP.ipsec Archive of the FreeS/WAN documentation <a href="http://www.ietf.org/rfc/rfc2406.txt">RFC 2406</a>. [WIKI-ESP]: http://en.wikipedia.org/wiki/IPsec#Encapsulating_Security_Payload</p> <h3>service: finger</h3>
<dl> 
<dt>Finger Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server finger accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/79</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Finger_protocol">Wikipedia</a></dd>
</dl> <h3>service: ftp</h3>
<dl> 
<dt>File Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ftp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/21</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_ftp <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_FTP.html">CONFIG_NF_CONNTRACK_FTP</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_ftp <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_FTP.html">CONFIG_NF_NAT_FTP</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ftp]</dd>
</dl>
<p>Notes</p> <p>The FTP service matches both active and passive FTP connections. [WIKI-ftp]: http://en.wikipedia.org/wiki/Ftp</p> <h3>service: gift</h3>
<dl> 
<dt>giFT Internet File Transfer</dt> 
<dd>Example:</dd>
<dd> <pre>  server gift accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/4302 tcp/1214 tcp/2182 tcp/2472</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-gift]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-gift]</dd>
</dl>
<p>Notes</p> <p>The gift FireHOL service supports:</p>
<dl> 
<dt>•</dt> 
<dd>Gnutella listening at tcp/4302</dd> 
<dt>•</dt> 
<dd>FastTrack listening at tcp/1214</dd> 
<dt>•</dt> 
<dd>OpenFT listening at tcp/2182 and tcp/2472</dd>
</dl>
<p>The above ports are the defaults given for the corresponding giFT modules.</p>
<p>To allow access to the user interface ports of giFT, use the giftui. [HOME-gift]: http://gift.sourceforge.net [WIKI-gift]: http://en.wikipedia.org/wiki/GiFT</p> <h3>service: giftui</h3>
<dl> 
<dt>giFT Internet File Transfer User Interface</dt> 
<dd>Example:</dd>
<dd> <pre>  server giftui accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1213</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-giftui]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-giftui]</dd>
</dl>
<p>Notes</p> <p>This service refers only to the user interface ports offered by giFT. To allow gift accept P2P requests, use the gift. [HOME-giftui]: http://gift.sourceforge.net [WIKI-giftui]: http://en.wikipedia.org/wiki/GiFT</p> <h3>service: gkrellmd</h3>
<dl> 
<dt>GKrellM Daemon</dt> 
<dd>Example:</dd>
<dd> <pre>  server gkrellmd accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/19150</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://gkrellm.net/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Gkrellm">Wikipedia</a></dd>
</dl> <h3>service: GRE</h3>
<dl> 
<dt>Generic Routing Encapsulation</dt> 
<dd>Example:</dd>
<dd> <pre>  server GRE accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>47/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_CT_PROTO_GRE.html">CONFIG_NF_CT_PROTO_GRE</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_PROTO_GRE.html">CONFIG_NF_NAT_PROTO_GRE</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-GRE]</dd>
</dl>
<p>Notes</p> <p>Protocol No 47.</p>
<p>For more information see RFC <a href="http://www.ietf.org/rfc/rfc2784.txt">RFC 2784</a>. [WIKI-GRE]: http://en.wikipedia.org/wiki/Generic_Routing_Encapsulation</p> <h3>service: h323</h3>
<dl> 
<dt>H.323 VoIP</dt> 
<dd>Example:</dd>
<dd> <pre>  server h323 accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1720 tcp/1720</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_h323 <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_H323.html">CONFIG_NF_CONNTRACK_H323</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_h323 <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_H323.html">CONFIG_NF_NAT_H323</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/H323">Wikipedia</a></dd>
</dl> <h3>service: heartbeat</h3>
<dl> 
<dt>HeartBeat</dt> 
<dd>Example:</dd>
<dd> <pre>  server heartbeat accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/690:699</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-heartbeat]</dd>
</dl>
<p>Notes</p> <p>This FireHOL service has been designed such a way that it will allow multiple heartbeat clusters on the same LAN. [HOME-heartbeat]: http://www.linux-ha.org/</p> <h3>service: http</h3>
<dl> 
<dt>Hypertext Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server http accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/80</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Http">Wikipedia</a></dd>
</dl> <h3>service: httpalt</h3>
<dl> 
<dt>HTTP alternate port</dt> 
<dd>Example:</dd>
<dd> <pre>  server httpalt accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/8080</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-httpalt]</dd>
</dl>
<p>Notes</p> <p>This port is commonly used by web servers, web proxies and caches where the standard http port is not available or can or should not be used. [WIKI-httpalt]: http://en.wikipedia.org/wiki/Http</p> <h3>service: https</h3>
<dl> 
<dt>Secure Hypertext Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server https accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/443</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Https">Wikipedia</a></dd>
</dl> <h3>service: hylafax</h3>
<dl> 
<dt>HylaFAX</dt> 
<dd>Example:</dd>
<dd> <pre>  server hylafax accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-hylafax]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-hylafax]</dd>
</dl>
<p>Notes</p> <p>This service allows incoming requests to server port tcp/4559 and outgoing from server port tcp/4558.</p>
<p>The correct operation of this service has not been verified.</p>
<p>USE THIS WITH CARE. A HYLAFAX CLIENT MAY OPEN ALL TCP UNPRIVILEGED PORTS TO ANYONE (from port tcp/4558). [HOME-hylafax]: http://www.hylafax.org/ [WIKI-hylafax]: http://en.wikipedia.org/wiki/Hylafax</p> <h3>service: iax</h3>
<dl> 
<dt>Inter-Asterisk eXchange</dt> 
<dd>Example:</dd>
<dd> <pre>  server iax accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/5036</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-iax]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-iax]</dd>
</dl>
<p>Notes</p> <p>This service refers to IAX version 1. There is also iax2. [HOME-iax]: http://www.asterisk.org [WIKI-iax]: http://en.wikipedia.org/wiki/Iax</p> <h3>service: iax2</h3>
<dl> 
<dt>Inter-Asterisk eXchange v2</dt> 
<dd>Example:</dd>
<dd> <pre>  server iax2 accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/5469 udp/4569</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-iax2]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-iax2]</dd>
</dl>
<p>Notes</p> <p>This service refers to IAX version 2. There is also iax. [HOME-iax2]: http://www.asterisk.org [WIKI-iax2]: http://en.wikipedia.org/wiki/Iax</p> <h3>service: ICMP</h3>
<dl> 
<dt>Internet Control Message Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ICMP accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>icmp/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Internet_Control_Message_Protocol">Wikipedia</a></dd>
</dl> <h3>service: icmp</h3>
<dl> 
<dt>Internet Control Message Protocol</dt> 
<dd>Alias for ICMP</dd>
</dl> <h3>service: ICMPV6</h3>
<dl> 
<dt>Internet Control Message Protocol v6</dt> 
<dd>Example:</dd>
<dd> <pre>  server ICMPV6 accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>icmpv6/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/ICMPv6">Wikipedia</a></dd>
</dl> <h3>service: icmpv6</h3>
<dl> 
<dt>Internet Control Message Protocol v6</dt> 
<dd>Alias for ICMPV6</dd>
</dl> <h3>service: icp</h3>
<dl> 
<dt>Internet Cache Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server icp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/3130</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>3130</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Internet_Cache_Protocol">Wikipedia</a></dd>
</dl> <h3>service: ident</h3>
<dl> 
<dt>Identification Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ident reject with tcp-reset
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/113</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Ident_protocol">Wikipedia</a></dd>
</dl> <h3>service: imap</h3>
<dl> 
<dt>Internet Message Access Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server imap accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/143</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Imap">Wikipedia</a></dd>
</dl> <h3>service: imaps</h3>
<dl> 
<dt>Secure Internet Message Access Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server imaps accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/993</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Imap">Wikipedia</a></dd>
</dl> <h3>service: ipsecnatt</h3>
<dl> 
<dt>NAT traversal and IPsec</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/4500</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>http://en.wikipedia.org/wiki/NAT_traversal#IPsec_traversal_across_NAT Wikipedia</dd>
</dl> <h3>service: ipv6error</h3>
<dl> 
<dt>ICMPv6 Error Handling</dt> 
<dd>Example:</dd>
<dd> <pre>  server ipv6error accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Notes</p> <p>This service is not needed from 3.0.0. It will do nothing but issue a warning from 3.1.0; it will be removed in 4.0.0.</p>
<p>The linux connection tracker ensures that ICMPv6 errors are marked as RELATED. Since 3.0.0, these are automatically accepted by FireHOL, making a separate command redundant.</p> <h3>service: ipv6mld</h3>
<dl> 
<dt>IPv6 Multicast Listener Discovery for IPv6</dt> 
<dd>Example:</dd>
<dd> <pre>  client ipv6mld accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ipv6mld]</dd>
</dl>
<p>Notes</p> <p>IPv6 uses Multicast Listener Discovery to discover multicast listeners and what they are listening for.</p>
<p>In practice all IPv6 nodes are multicast listeners since multicast is used in the neighbour discovery protocol which replaces ARP in IPv4.</p>
<p>These rules are stateless since reports can happen automatically as well as on query.</p>
<p>Unless multicast snooping is disabled across the network, MLD should be enabled for any clients:</p>
<p>client ipv6mld accept</p>
<p>MLD should also be enabled as a server on any hosts acting as a router:</p>
<p>server ipv6mld accept</p>
<p>The rules should generally not be used to pass packets across a firewall (e.g. in a router definition) unless the firewall is for a bridge.</p>
<p>This service implicitly sets its client or server to ipv6 mode. [WIKI-ipv6mld]: https://en.wikipedia.org/wiki/Multicast_Listener_Discovery</p> <h3>service: ipv6neigh</h3>
<dl> 
<dt>IPv6 Neighbour discovery</dt> 
<dd>Example:</dd>
<dd> <pre>  client ipv6neigh accept
  server ipv6neigh accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ipv6neigh]</dd>
</dl>
<p>Notes</p> <p>IPv6 uses the Neighbour Discovery Protocol to do automatic configuration of routes and to replace ARP. To allow this functionality the network neighbour and router solicitation/advertisement messages should be enabled on each interface.</p>
<p>These rules are stateless since advertisement can happen automatically as well as on solicitation.</p>
<p>Neighbour discovery (incoming) should always be enabled:</p>
<p>server ipv6neigh accept</p>
<p>Neighbour advertisement (outgoing) should always be enabled:</p>
<p>client ipv6neigh accept</p>
<p>The rules should not be used to pass packets across a firewall (e.g. in a router definition) unless the firewall is for a bridge.</p>
<p>This service implicitly sets its client or server to ipv6 mode. [WIKI-ipv6neigh]: https://en.wikipedia.org/wiki/Neighbor_Discovery_Protocol</p> <h3>service: ipv6router</h3>
<dl> 
<dt>IPv6 Router discovery</dt> 
<dd>Example:</dd>
<dd> <pre>  client ipv6router accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ipv6router]</dd>
</dl>
<p>Notes</p> <p>IPv6 uses the Neighbour Discovery Protocol to do automatic configuration of routes and to replace ARP. To allow this functionality the network neighbour and router solicitation/advertisement messages should be enabled on each interface.</p>
<p>These rules are stateless since advertisement can happen automatically as well as on solicitation.</p>
<p>Router discovery (incoming) should always be enabled:</p>
<p>client ipv6router accept</p>
<p>Router advertisement (outgoing) should be enabled on a host that routes:</p>
<p>server ipv6router accept</p>
<p>The rules should not be used to pass packets across a firewall (e.g. in a router definition) unless the firewall is for a bridge.</p>
<p>This service implicitly sets its client or server to ipv6 mode. [WIKI-ipv6router]: https://en.wikipedia.org/wiki/Neighbor_Discovery_Protocol</p> <h3>service: irc</h3>
<dl> 
<dt>Internet Relay Chat</dt> 
<dd>Example:</dd>
<dd> <pre>  server irc accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/6667</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_irc <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_IRC.html">CONFIG_NF_CONNTRACK_IRC</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_irc <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_IRC.html">CONFIG_NF_NAT_IRC</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Internet_Relay_Chat">Wikipedia</a></dd>
</dl> <h3>service: isakmp</h3>
<dl> 
<dt>Internet Security Association and Key Management Protocol (IKE)</dt> 
<dd>Example:</dd>
<dd> <pre>  server isakmp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/500</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-isakmp]</dd>
</dl>
<p>Notes</p> <p>For more information see the http://web.archive.org/web/20100918134143/http://www.freeswan.org/freeswan_trees/freeswan-1.99/doc/ipsec.html#IKE.ipsec Archive of the FreeS/WAN documentation [WIKI-isakmp]: http://en.wikipedia.org/wiki/ISAKMP</p> <h3>service: jabber</h3>
<dl> 
<dt>Extensible Messaging and Presence Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server jabber accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5222 tcp/5223</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-jabber]</dd>
</dl>
<p>Notes</p> <p>Allows clear and SSL client-to-server connections. [WIKI-jabber]: http://en.wikipedia.org/wiki/Jabber</p> <h3>service: jabberd</h3>
<dl> 
<dt>Extensible Messaging and Presence Protocol (Server)</dt> 
<dd>Example:</dd>
<dd> <pre>  server jabberd accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5222 tcp/5223 tcp/5269</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-jabberd]</dd>
</dl>
<p>Notes</p> <p>Allows clear and SSL client-to-server and server-to-server connections.</p>
<p>Use this service for a jabberd server. In all other cases, use the jabber. [WIKI-jabberd]: http://en.wikipedia.org/wiki/Jabber</p> <h3>service: l2tp</h3>
<dl> 
<dt>Layer 2 Tunneling Protocol</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1701</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/L2tp">Wikipedia</a></dd>
</dl> <h3>service: ldap</h3>
<dl> 
<dt>Lightweight Directory Access Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ldap accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/389</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Ldap">Wikipedia</a></dd>
</dl> <h3>service: ldaps</h3>
<dl> 
<dt>Secure Lightweight Directory Access Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ldaps accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/636</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Ldap">Wikipedia</a></dd>
</dl> <h3>service: lpd</h3>
<dl> 
<dt>Line Printer Daemon Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server lpd accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/515</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-lpd]</dd>
</dl>
<p>Notes</p> <p>LPD is documented in <a href="http://www.ietf.org/rfc/rfc1179.txt">RFC 1179</a>.</p>
<p>Since many operating systems incorrectly use the non-default client ports for LPD access, this definition allows any client port to access the service (in addition to the RFC defined 721 to 731 inclusive). [WIKI-lpd]: http://en.wikipedia.org/wiki/Line_Printer_Daemon_protocol</p> <h3>service: microsoft_ds</h3>
<dl> 
<dt>Direct Hosted (NETBIOS-less) SMB</dt> 
<dd>Example:</dd>
<dd> <pre>  server microsoft_ds accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/445</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Notes</p> <p>Direct Hosted (i.e. NETBIOS-less SMB)</p>
<p>This is another NETBIOS Session Service with minor differences with netbios_ssn. It is supported only by Windows 2000 and Windows XP and it offers the advantage of being independent of WINS for name resolution.</p>
<p>It seems that samba supports transparently this protocol on the netbios_ssn ports, so that either direct hosted or traditional SMB can be served simultaneously.</p>
<p>Please refer to the netbios_ssn for more information.</p> <h3>service: mms</h3>
<dl> 
<dt>Microsoft Media Server</dt> 
<dd>Example:</dd>
<dd> <pre>  server mms accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1755 udp/1755</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>See http://www.netfilter.org/documentation/HOWTO/netfilter-extensions-HOWTO-5.html#ss5.5 here.</dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>See http://www.netfilter.org/documentation/HOWTO/netfilter-extensions-HOWTO-5.html#ss5.5 here.</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-mms]</dd>
</dl>
<p>Notes</p> <p>Microsoft’s proprietary network streaming protocol used to transfer unicast data in Windows Media Services (previously called NetShow Services). [WIKI-mms]: http://en.wikipedia.org/wiki/Microsoft_Media_Server</p> <h3>service: msn</h3>
<dl> 
<dt>Microsoft MSN Messenger Service</dt> 
<dd>Example:</dd>
<dd> <pre>  server msn accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1863 udp/1863</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl> <h3>service: msnp</h3>
<dl> 
<dt>msnp</dt> 
<dd>Example:</dd>
<dd> <pre>  server msnp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/6891</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl> <h3>service: ms_ds</h3>
<dl> 
<dt>Direct Hosted (NETBIOS-less) SMB</dt> 
<dd>Alias for microsoft_ds</dd>
</dl> <h3>service: multicast</h3>
<dl> 
<dt>Multicast</dt> 
<dd>Example:</dd>
<dd> <pre>  server multicast reject with proto-unreach
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-multicast]</dd>
</dl>
<p>Notes</p> <p>The multicast service matches all packets sent to the $MULTICAST_IPS addresses using IGMP or UDP. For IPv4 that means 224.0.0.0/4 and for IPv6 FF00::/16. [WIKI-multicast]: http://en.wikipedia.org/wiki/Multicast</p> <h3>service: mysql</h3>
<dl> 
<dt>MySQL</dt> 
<dd>Example:</dd>
<dd> <pre>  server mysql accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3306</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.mysql.com/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Mysql">Wikipedia</a></dd>
</dl> <h3>service: netbackup</h3>
<dl> 
<dt>Veritas NetBackup service</dt> 
<dd>Example:</dd>
<dd> <pre>  server netbackup accept
  client netbackup accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/13701 tcp/13711 tcp/13720 tcp/13721 tcp/13724 tcp/13782 tcp/13783</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-netbackup]</dd>
</dl>
<p>Notes</p> <p>To use this service you must define it as both client and server in NetBackup clients and NetBackup servers. [WIKI-netbackup]: http://en.wikipedia.org/wiki/Netbackup</p> <h3>service: netbios_dgm</h3>
<dl> 
<dt>NETBIOS Datagram Distribution Service</dt> 
<dd>Example:</dd>
<dd> <pre>  server netbios_dgm accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/138</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-netbios_dgm]</dd>
</dl>
<p>Notes</p> <p>See also the samba.</p>
<p>Keep in mind that this service broadcasts (to the broadcast address of your LAN) UDP packets. If you place this service within an interface that has a dst parameter, remember to include (in the dst parameter) the broadcast address of your LAN too. [WIKI-netbios_dgm]: http://en.wikipedia.org/wiki/Netbios#Datagram_distribution_service</p> <h3>service: netbios_ns</h3>
<dl> 
<dt>NETBIOS Name Service</dt> 
<dd>Example:</dd>
<dd> <pre>  server netbios_ns accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/137</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-netbios_ns]</dd>
</dl>
<p>Notes</p> <p>See also the samba. [WIKI-netbios_ns]: http://en.wikipedia.org/wiki/Netbios#Name_service</p> <h3>service: netbios_ssn</h3>
<dl> 
<dt>NETBIOS Session Service</dt> 
<dd>Example:</dd>
<dd> <pre>  server netbios_ssn accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/139</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-netbios_ssn]</dd>
</dl>
<p>Notes</p> <p>See also the samba.</p>
<p>Please keep in mind that newer NETBIOS clients prefer to use port 445 (microsoft_ds) for the NETBIOS session service, and when this is not available they fall back to port 139 (netbios_ssn). Versions of samba above 3.x bind automatically to ports 139 and 445.</p>
<p>If you have an older samba version and your policy on an interface or router is DROP, clients trying to access port 445 will have to timeout before falling back to port 139. This timeout can be up to several minutes.</p>
<p>To overcome this problem you can explicitly REJECT the microsoft_ds with a tcp-reset message:</p>
<p>server microsoft_ds reject with tcp-reset [WIKI-netbios_ssn]: http://en.wikipedia.org/wiki/Netbios#Session_service</p> <h3>service: nfs</h3>
<dl> 
<dt>Network File System</dt> 
<dd>Example:</dd>
<dd> <pre>  client nfs accept dst 192.0.2.1
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Network_File_System_%28protocol%29">Wikipedia</a></dd>
</dl>
<p>Notes</p> <p>The NFS service queries the RPC service on the NFS server host to find out the ports nfsd, mountd, lockd and rquotad are listening. Then, according to these ports it sets up rules on all the supported protocols (as reported by RPC) in order the clients to be able to reach the server.</p>
<p>For this reason, the NFS service requires that:</p>
<dl> 
<dt>•</dt> 
<dd>the firewall is restarted if the NFS server is restarted</dd> 
<dt>•</dt> 
<dd>the NFS server must be specified on all nfs statements (only if it is not the localhost)</dd>
</dl>
<p>Since NFS queries the remote RPC server, it is required to also be allowed to do so, by allowing the portmap too. Take care that this is allowed by the running firewall when FireHOL tries to query the RPC server. So you might have to setup NFS in two steps: First add the portmap service and activate the firewall, then add the NFS service and restart the firewall.</p>
<p>To avoid this you can setup your NFS server to listen on pre-defined ports, as documented in <a href="http://nfs.sourceforge.net/nfs-howto/ar01s06.html#nfs_firewalls">NFS Howto</a>. If you do this then you will have to define the the ports using the procedure described in Adding Services in firehol.conf(5).</p> <h3>service: nis</h3>
<dl> 
<dt>Network Information Service</dt> 
<dd>Example:</dd>
<dd> <pre>  client nis accept dst 192.0.2.1
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-nis]</dd>
</dl>
<p>Notes</p> <p>The nis service queries the RPC service on the nis server host to find out the ports ypserv and yppasswdd are listening. Then, according to these ports it sets up rules on all the supported protocols (as reported by RPC) in order the clients to be able to reach the server.</p>
<p>For this reason, the nis service requires that:</p>
<dl> 
<dt>•</dt> 
<dd>the firewall is restarted if the nis server is restarted</dd> 
<dt>•</dt> 
<dd>the nis server must be specified on all nis statements (only if it is not the localhost)</dd>
</dl>
<p>Since nis queries the remote RPC server, it is required to also be allowed to do so, by allowing the portmap too. Take care that this is allowed by the running firewall when FireHOL tries to query the RPC server. So you might have to setup nis in two steps: First add the portmap service and activate the firewall, then add the nis service and restart the firewall.</p>
<p>This service was added to FireHOL by <a href="http://sourceforge.net/p/firehol/feature-requests/20/">Carlos Rodrigues</a>. His comments regarding this implementation, are:</p>
<p>These rules work for client access only!</p>
<p>Pushing changes to slave servers won’t work if these rules are active somewhere between the master and its slaves, because it is impossible to predict the ports where yppush will be listening on each push.</p>
<p>Pulling changes directly on the slaves will work, and could be improved performance-wise if these rules are modified to open fypxfrd. This wasn’t done because it doesn’t make that much sense since pushing changes on the master server is the most common, and recommended, way to replicate maps. [WIKI-nis]: http://en.wikipedia.org/wiki/Network_Information_Service</p> <h3>service: nntp</h3>
<dl> 
<dt>Network News Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server nntp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/119</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Nntp">Wikipedia</a></dd>
</dl> <h3>service: nntps</h3>
<dl> 
<dt>Secure Network News Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server nntps accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/563</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Nntp">Wikipedia</a></dd>
</dl> <h3>service: nrpe</h3>
<dl> 
<dt>Nagios NRPE</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5666</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Nagios#NRPE">Wikipedia</a></dd>
</dl> <h3>service: ntp</h3>
<dl> 
<dt>Network Time Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ntp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/123 tcp/123</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Network_Time_Protocol">Wikipedia</a></dd>
</dl> <h3>service: nut</h3>
<dl> 
<dt>Network UPS Tools</dt> 
<dd>Example:</dd>
<dd> <pre>  server nut accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3493 udp/3493</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.networkupstools.org/">Homepage</a></dd>
</dl> <h3>service: nxserver</h3>
<dl> 
<dt>NoMachine NX Server</dt> 
<dd>Example:</dd>
<dd> <pre>  server nxserver accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5000:5200</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-nxserver]</dd>
</dl>
<p>Notes</p> <p>Default ports used by NX server for connections without encryption.</p>
<p>Note that nxserver also needs the ssh to be enabled.</p>
<p>This information has been extracted from this The TCP ports used by nxserver are 4000 + DISPLAY_BASE to 4000 + DISPLAY_BASE + DISPLAY_LIMIT. DISPLAY_BASE and DISPLAY_LIMIT are set in /usr/NX/etc/node.conf and the defaults are DISPLAY_BASE=1000 and DISPLAY_LIMIT=200.</p>
<p>For encrypted nxserver sessions, only ssh is needed. [WIKI-nxserver]: http://en.wikipedia.org/wiki/NX_Server</p> <h3>service: openvpn</h3>
<dl> 
<dt>OpenVPN</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1194 udp/1194</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://openvpn.net/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/OpenVPN">Wikipedia</a></dd>
</dl> <h3>service: oracle</h3>
<dl> 
<dt>Oracle Database</dt> 
<dd>Example:</dd>
<dd> <pre>  server oracle accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1521</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Oracle_db">Wikipedia</a></dd>
</dl> <h3>service: OSPF</h3>
<dl> 
<dt>Open Shortest Path First</dt> 
<dd>Example:</dd>
<dd> <pre>  server OSPF accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>89/any</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Ospf">Wikipedia</a></dd>
</dl> <h3>service: ping</h3>
<dl> 
<dt>Ping (ICMP echo)</dt> 
<dd>Example:</dd>
<dd> <pre>  server ping accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-ping]</dd>
</dl>
<p>Notes</p> <p>This services matches requests of protocol ICMP and type echo-request (TYPE=8) and their replies of type echo-reply (TYPE=0).</p>
<p>The ping service is stateful. [WIKI-ping]: http://en.wikipedia.org/wiki/Ping</p> <h3>service: pop3</h3>
<dl> 
<dt>Post Office Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server pop3 accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/110</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Pop3">Wikipedia</a></dd>
</dl> <h3>service: pop3s</h3>
<dl> 
<dt>Secure Post Office Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server pop3s accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/995</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Pop3">Wikipedia</a></dd>
</dl> <h3>service: portmap</h3>
<dl> 
<dt>Open Network Computing Remote Procedure Call - Port Mapper</dt> 
<dd>Example:</dd>
<dd> <pre>  server portmap accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/111 tcp/111</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Portmap">Wikipedia</a></dd>
</dl> <h3>service: postgres</h3>
<dl> 
<dt>PostgreSQL</dt> 
<dd>Example:</dd>
<dd> <pre>  server postgres accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5432</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Postgres">Wikipedia</a></dd>
</dl> <h3>service: pptp</h3>
<dl> 
<dt>Point-to-Point Tunneling Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server pptp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1723</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_pptp <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_PPTP.html">CONFIG_NF_CONNTRACK_PPTP</a></dd> 
<dt>•</dt> 
<dd>nf_conntrack_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_CT_PROTO_GRE.html">CONFIG_NF_CT_PROTO_GRE</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_pptp <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_PPTP.html">CONFIG_NF_NAT_PPTP</a></dd> 
<dt>•</dt> 
<dd>nf_nat_proto_gre <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_PROTO_GRE.html">CONFIG_NF_NAT_PROTO_GRE</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Pptp">Wikipedia</a></dd>
</dl> <h3>service: privoxy</h3>
<dl> 
<dt>Privacy Proxy</dt> 
<dd>Example:</dd>
<dd> <pre>  server privoxy accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/8118</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.privoxy.org/">Homepage</a></dd>
</dl> <h3>service: radius</h3>
<dl> 
<dt>Remote Authentication Dial In User Service (RADIUS)</dt> 
<dd>Example:</dd>
<dd> <pre>  server radius accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1812 udp/1813</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/RADIUS">Wikipedia</a></dd>
</dl> <h3>service: radiusold</h3>
<dl> 
<dt>Remote Authentication Dial In User Service (RADIUS)</dt> 
<dd>Example:</dd>
<dd> <pre>  server radiusold accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1645 udp/1646</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/RADIUS">Wikipedia</a></dd>
</dl> <h3>service: radiusoldproxy</h3>
<dl> 
<dt>Remote Authentication Dial In User Service (RADIUS)</dt> 
<dd>Example:</dd>
<dd> <pre>  server radiusoldproxy accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1647</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/RADIUS">Wikipedia</a></dd>
</dl> <h3>service: radiusproxy</h3>
<dl> 
<dt>Remote Authentication Dial In User Service (RADIUS)</dt> 
<dd>Example:</dd>
<dd> <pre>  server radiusproxy accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1814</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/RADIUS">Wikipedia</a></dd>
</dl> <h3>service: rdp</h3>
<dl> 
<dt>Remote Desktop Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server rdp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3389</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-rdp]</dd>
</dl>
<p>Notes</p> <p>Remote Desktop Protocol is also known also as Terminal Services. [WIKI-rdp]: http://en.wikipedia.org/wiki/Remote_Desktop_Protocol</p> <h3>service: rndc</h3>
<dl> 
<dt>Remote Name Daemon Control</dt> 
<dd>Example:</dd>
<dd> <pre>  server rndc accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/953</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Rndc">Wikipedia</a></dd>
</dl> <h3>service: rsync</h3>
<dl> 
<dt>rsync protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server rsync accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/873 udp/873</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://rsync.samba.org/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Rsync">Wikipedia</a></dd>
</dl> <h3>service: rtp</h3>
<dl> 
<dt>Real-time Transport Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server rtp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/10000:20000</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-rtp]</dd>
</dl>
<p>Notes</p> <p>RTP ports are generally all the UDP ports. This definition narrows down RTP ports to UDP 10000 to 20000. [WIKI-rtp]: http://en.wikipedia.org/wiki/Real-time_Transport_Protocol</p> <h3>service: samba</h3>
<dl> 
<dt>Samba</dt> 
<dd>Example:</dd>
<dd> <pre>  server samba accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-samba]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-samba]</dd>
</dl>
<p>Notes</p> <p>The samba service automatically sets all the rules for netbios_ns, netbios_dgm, netbios_ssn and microsoft_ds.</p>
<p>Please refer to the notes of the above services for more information.</p>
<p>NETBIOS initiates based on the broadcast address of an interface (request goes to broadcast address) but the server responds from its own IP address. This makes the “server samba accept” statement drop the server reply, because of the way the iptables connection tracker works.</p>
<p>This service definition includes a hack, that allows a Linux samba server to respond correctly in such situations, by allowing new outgoing connections from the well known netbios_ns port to the clients high ports.</p>
<p>However, for clients and routers this hack is not applied because it would open all unprivileged ports to the samba server. The only solution to overcome the problem in such cases (routers or clients) is to build a trust relationship between the samba servers and clients. [HOME-samba]: http://www.samba.org/ [WIKI-samba]: http://en.wikipedia.org/wiki/Samba_(software)</p> <h3>service: sane</h3>
<dl> 
<dt>SANE Scanner service</dt> 
<dd>Service Type:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/6566</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_sane <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_SANE.html">CONFIG_NF_CONNTRACK_SANE</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.sane-project.org/">Homepage</a></dd>
</dl> <h3>service: sip</h3>
<dl> 
<dt>Session Initiation Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server sip accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5060 udp/5060</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>5060 default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_sip <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_SIP.html">CONFIG_NF_CONNTRACK_SIP</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_sip <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_SIP.html">CONFIG_NF_NAT_SIP</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-sip]</dd>
</dl>
<p>Notes</p> <p><a href="http://www.voip-info.org/wiki/view/SIP">SIP</a> is an IETF standard protocol (RFC 2543) for initiating interactive user sessions involving multimedia elements such as video, voice, chat, gaming, etc. SIP works in the application layer of the OSI communications model. [WIKI-sip]: http://en.wikipedia.org/wiki/Session_Initiation_Protocol</p> <h3>service: smtp</h3>
<dl> 
<dt>Simple Mail Transport Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server smtp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/25</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol">Wikipedia</a></dd>
</dl> <h3>service: smtps</h3>
<dl> 
<dt>Secure Simple Mail Transport Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server smtps accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/465</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/SMTPS">Wikipedia</a></dd>
</dl> <h3>service: snmp</h3>
<dl> 
<dt>Simple Network Management Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server snmp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/161</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Simple_Network_Management_Protocol">Wikipedia</a></dd>
</dl> <h3>service: snmptrap</h3>
<dl> 
<dt>SNMP Trap</dt> 
<dd>Example:</dd>
<dd> <pre>  server snmptrap accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/162</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-snmptrap]</dd>
</dl>
<p>Notes</p> <p>An SNMP trap is a notification from an agent to a manager. [WIKI-snmptrap]: http://en.wikipedia.org/wiki/Simple_Network_Management_Protocol#Trap</p> <h3>service: socks</h3>
<dl> 
<dt>SOCKet Secure</dt> 
<dd>Example:</dd>
<dd> <pre>  server socks accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/1080 udp/1080</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-socks]</dd>
</dl>
<p>Notes</p> <p>See also <a href="http://www.ietf.org/rfc/rfc1928.txt">RFC 1928</a>. [WIKI-socks]: http://en.wikipedia.org/wiki/SOCKS</p> <h3>service: squid</h3>
<dl> 
<dt>Squid Web Cache</dt> 
<dd>Example:</dd>
<dd> <pre>  server squid accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/3128</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.squid-cache.org/">Homepage</a></dd> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Squid_(software)">Wikipedia</a></dd>
</dl> <h3>service: ssh</h3>
<dl> 
<dt>Secure Shell Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server ssh accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/22</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Secure_Shell">Wikipedia</a></dd>
</dl> <h3>service: stun</h3>
<dl> 
<dt>Session Traversal Utilities for NAT</dt> 
<dd>Example:</dd>
<dd> <pre>  server stun accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/3478 udp/3479</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>any</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-stun]</dd>
</dl>
<p>Notes</p> <p><a href="http://www.voip-info.org/wiki/view/STUN">STUN</a> is a protocol for assisting devices behind a NAT firewall or router with their packet routing. [WIKI-stun]: http://en.wikipedia.org/wiki/STUN</p> <h3>service: submission</h3>
<dl> 
<dt>SMTP over SSL/TLS submission</dt> 
<dd>Example:</dd>
<dd> <pre>  server submission accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/587</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-submission]</dd>
</dl>
<p>Notes</p> <p>Submission is essentially normal SMTP with an SSL/TLS negotiation. [WIKI-submission]: http://en.wikipedia.org/wiki/Simple_Mail_Transfer_Protocol</p> <h3>service: sunrpc</h3>
<dl> 
<dt>Open Network Computing Remote Procedure Call - Port Mapper</dt> 
<dd>Alias for portmap</dd>
</dl> <h3>service: swat</h3>
<dl> 
<dt>Samba Web Administration Tool</dt> 
<dd>Example:</dd>
<dd> <pre>  server swat accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/901</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.samba.org/samba/docs/man/Samba-HOWTO-Collection/SWAT.html">Homepage</a></dd>
</dl> <h3>service: syslog</h3>
<dl> 
<dt>Syslog Remote Logging Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server syslog accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/514</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>514 default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Syslog">Wikipedia</a></dd>
</dl> <h3>service: telnet</h3>
<dl> 
<dt>Telnet</dt> 
<dd>Example:</dd>
<dd> <pre>  server telnet accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/23</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Telnet">Wikipedia</a></dd>
</dl> <h3>service: tftp</h3>
<dl> 
<dt>Trivial File Transfer Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server tftp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/69</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Netfilter Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_conntrack_tftp <a href="http://cateee.net/lkddb/web-lkddb/NF_CONNTRACK_TFTP.html">CONFIG_NF_CONNTRACK_TFTP</a></dd>
</dl>
<p>Netfilter NAT Modules</p>
<dl> 
<dt>•</dt> 
<dd>nf_nat_tftp <a href="http://cateee.net/lkddb/web-lkddb/NF_NAT_TFTP.html">CONFIG_NF_NAT_TFTP</a></dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Trivial_File_Transfer_Protocol">Wikipedia</a></dd>
</dl> <h3>service: time</h3>
<dl> 
<dt>Time Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server time accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/37 udp/37</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Time_Protocol">Wikipedia</a></dd>
</dl> <h3>service: timestamp</h3>
<dl> 
<dt>ICMP Timestamp</dt> 
<dd>Example:</dd>
<dd> <pre>  server timestamp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>N/A</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-timestamp]</dd>
</dl>
<p>Notes</p> <p>This services matches requests of protocol ICMP and type timestamp-request (TYPE=13) and their replies of type timestamp-reply (TYPE=14).</p>
<p>The timestamp service is stateful. [WIKI-timestamp]: http://en.wikipedia.org/wiki/Internet_Control_Message_Protocol#Timestamp</p> <h3>service: tomcat</h3>
<dl> 
<dt>HTTP alternate port</dt> 
<dd>Alias for httpalt</dd>
</dl> <h3>service: upnp</h3>
<dl> 
<dt>Universal Plug and Play</dt> 
<dd>Example:</dd>
<dd> <pre>  server upnp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/1900 tcp/2869</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Homepage][HOME-upnp]</dd> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-upnp]</dd>
</dl>
<p>Notes</p> <p>For a Linux implementation see: <a href="http://linux-igd.sourceforge.net/">Linux IGD</a>. [HOME-upnp]: http://upnp.sourceforge.net/ [WIKI-upnp]: http://en.wikipedia.org/wiki/Universal_Plug_and_Play</p> <h3>service: uucp</h3>
<dl> 
<dt>Unix-to-Unix Copy</dt> 
<dd>Example:</dd>
<dd> <pre>  server uucp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/540</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/UUCP">Wikipedia</a></dd>
</dl> <h3>service: vmware</h3>
<dl> 
<dt>vmware</dt> 
<dd>Example:</dd>
<dd> <pre>  server vmware accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/902</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Notes</p> <p>Used from VMWare 1 and up. See the http://kb.vmware.com/selfservice/microsites/search.do?language=en_US&amp;cmd=displayKC&amp;externalId=1012382 VMWare KnowledgeBase.</p> <h3>service: vmwareauth</h3>
<dl> 
<dt>vmwareauth</dt> 
<dd>Example:</dd>
<dd> <pre>  server vmwareauth accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/903</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Notes</p> <p>Used from VMWare 1 and up. See the http://kb.vmware.com/selfservice/microsites/search.do?language=en_US&amp;cmd=displayKC&amp;externalId=1012382 VMWare KnowledgeBase.</p> <h3>service: vmwareweb</h3>
<dl> 
<dt>vmwareweb</dt> 
<dd>Example:</dd>
<dd> <pre>  server vmwareweb accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/8222 tcp/8333</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Notes</p> <p>Used from VMWare 2 and up. See http://www.vmware.com/support/server2/doc/releasenotes_vmserver2.html VMWare Server 2.0 release notes and the http://kb.vmware.com/selfservice/microsites/search.do?language=en_US&amp;cmd=displayKC&amp;externalId=1012382 VMWare KnowledgeBase.</p> <h3>service: vnc</h3>
<dl> 
<dt>Virtual Network Computing</dt> 
<dd>Example:</dd>
<dd> <pre>  server vnc accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/5900:5903</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-vnc]</dd>
</dl>
<p>Notes</p> <p>VNC is a graphical desktop sharing protocol. [WIKI-vnc]: http://en.wikipedia.org/wiki/Virtual_Network_Computing</p> <h3>service: webcache</h3>
<dl> 
<dt>HTTP alternate port</dt> 
<dd>Alias for httpalt</dd>
</dl> <h3>service: webmin</h3>
<dl> 
<dt>Webmin Administration System</dt> 
<dd>Example:</dd>
<dd> <pre>  server webmin accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/10000</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://www.webmin.com/">Homepage</a></dd>
</dl> <h3>service: whois</h3>
<dl> 
<dt>WHOIS Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server whois accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>tcp/43</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd><a href="http://en.wikipedia.org/wiki/Whois">Wikipedia</a></dd>
</dl> <h3>service: xbox</h3>
<dl> 
<dt>Xbox Live</dt> 
<dd>Example:</dd>
<dd> <pre>  client xbox accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>complex</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>many</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Notes</p> <p>Definition for the Xbox live service.</p>
<p>See program source for contributor details.</p> <h3>service: xdmcp</h3>
<dl> 
<dt>X Display Manager Control Protocol</dt> 
<dd>Example:</dd>
<dd> <pre>  server xdmcp accept
    </pre> </dd></dl>
<p>Service Type:</p>
<dl> 
<dt>•</dt> 
<dd>simple</dd>
</dl>
<p>Server Ports:</p>
<dl> 
<dt>•</dt> 
<dd>udp/177</dd>
</dl>
<p>Client Ports:</p>
<dl> 
<dt>•</dt> 
<dd>default</dd>
</dl>
<p>Links</p>
<dl> 
<dt>•</dt> 
<dd>[Wikipedia][WIKI-xdmcp]</dd>
</dl>
<p>Notes</p> <p>See <a href="http://www.jirka.org/gdm-documentation/x70.html">Gnome Display Manager</a> for a discussion about XDMCP and firewalls (Gnome Display Manager is a replacement for XDM). [WIKI-xdmcp]: http://en.wikipedia.org/wiki/X_display_manager_(program_type)#X_Display_Manager_Control_Protocol</p> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
