---
title: "ettercap(8)"
name: "ettercap"
section: "8"
letter: "e"
url: "/docs/linux/man/8-ettercap/"
description: "ettercap – multipurpose sniffer/content filter for man in the middle attacks"
---

<p>ettercap – multipurpose sniffer/content filter for man in the middle attacks</p>
 <h2>***** IMPORTANT NOTE ******</h2>
<p>Since ettercap NG (formerly 0.7.0), all the options have been changed. Even the target specification has been changed. <i>Please read carefully this man page.</i></p>
 <h2>SYNOPSIS</h2>
<p>ettercap [OPTIONS] [TARGET1] [TARGET2]</p><pre><code>If IPv6 is enabled:
TARGET is in the form MAC/IPs/IPv6/PORTs
Otherwise,
TARGET is in the form MAC/IPs/PORTs
where IPs and PORTs can be ranges (e.g. /192.168.0.1-30,40,50/20,22,25)</code></pre><h2>DESCRIPTION</h2>
<p>Ettercap was born as a sniffer for switched LAN (and obviously even &quot;hubbed&quot; ones), but during the development process it has gained more and more features that have changed it to a powerful and flexible tool for man-in-the-middle attacks. It supports active and passive dissection of many protocols (even ciphered ones) and includes many features for network and host analysis (such as OS fingerprint).</p>
<p>It has two main sniffing options:</p>
<p><i>UNIFIED</i>, this method sniffs all the packets that pass on the cable. You can choose to put or not the interface in promisc mode (-p option). The packet not directed to the host running ettercap will be forwarded automatically using layer 3 routing. So you can use a mitm attack launched from a different tool and let ettercap modify the packets and forward them for you. <br/> The kernel ip_forwarding is always disabled by ettercap. This is done to prevent a forward of a packet twice (one by ettercap and one by the kernel). This is an invasive behaviour on gateways. So we recommend you to use ettercap on the gateways ONLY with the UNOFFENSIVE MODE ENABLED. Since ettercap listens only on one network interface, launching it on the gateway in offensive mode will not allow packets to be rerouted back from the second interface.</p>
<p><i>BRIDGED</i>, it uses two network interfaces and forward the traffic from one to the other while performing sniffing and content filtering. This sniffing method is totally stealthy since there is no way to find that someone is in the middle on the cable. You can look at this method as a mitm attack at layer 1. You will be in the middle of the cable between two entities. Don't use it on gateways or it will transform your gateway into a bridge. HINT: you can use the content filtering engine to drop packets that should not pass. This way ettercap will work as an inline IPS ;)</p>
<p>You can also perform man in the middle attacks while using the unified sniffing. You can choose the mitm attack that you prefer. The mitm attack module is independent from the sniffing and filtering process, so you can launch several attacks at the same time or use your own tool for the attack. The crucial point is that the packets have to arrive to ettercap with the correct mac address and a different ip address (only these packets will be forwarded).</p>
<p>The most relevant ettercap features are:</p>
<p><b>SSH1 support :</b> you can sniff User and Pass, and even the data of an SSH1 connection. ettercap is the first software capable to sniff an SSH connection in FULL-DUPLEX</p>
<p><b>SSL support :</b> you can sniff SSL secured data... a fake certificate is presented to the client and the session is decrypted.</p>
<p><b>Characters injection in an established connection :</b> you can inject characters to the server (emulating commands) or to the client (emulating replies) maintaining the connection alive !!</p>
<p><b>Packet filtering/dropping:</b> You can set up a filter script that searches for a particular string (even hex) in the TCP or UDP payload and replace it with yours or drop the entire packet. The filtering engine can match any field of the network protocols and modify whatever you want (see <a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8)).</p>
<p><b>Remote traffic sniffing through tunnels and route mangling:</b> You can play with linux cooked interfaces or use the integrated plugin to sniff tunneled or route-mangled remote connections and perform mitm attacks on them.</p>
<p><b>Plug-ins support :</b> You can create your own plugin using the ettercap's API.</p>
<p><b>Password collector for :</b> TELNET, FTP, POP, RLOGIN, SSH1, ICQ, SMB, MySQL, HTTP, NNTP, X11, NAPSTER, IRC, RIP, BGP, SOCKS 5, IMAP 4, VNC, LDAP, NFS, SNMP, HALF LIFE, QUAKE 3, MSN, YMSG (other protocols coming soon...)</p>
<p><b>Passive OS fingerprint:</b> you scan passively the lan (without sending any packet) and gather detailed info about the hosts in the LAN: Operating System, running services, open ports, IP, mac address and network adapter vendor.</p>
<p><b>Kill a connection:</b> from the connections list you can kill all the connections you want</p>

 <h2>TARGET SPECIFICATION</h2>
<p>There is no concept of SOURCE nor DEST. The purpose of the two targets is to tell Ettercap which packets to focus on for traffic coming from one to the other and vice-versa (since the connection is bidirectional).</p>
<p><i>TARGET</i> is in the form <i>MAC/IPs/PORTs</i>. <br/> <b>NOTE:</b> If IPv6 is enabled, <i>TARGET</i> is in the form <i>MAC/IPs/IPv6/PORTs</i>.</p>
<p>If you want you can omit any of its parts and this will represent an ANY in that part. <br/> e.g. <br/> &quot;//80&quot; means ANY mac address, ANY ip and ONLY port 80 <br/> &quot;/10.0.0.1/&quot; means ANY mac address, ONLY ip 10.0.0.1 and ANY port</p>
<p><i>MAC</i> must be unique and in the form 00:11:22:33:44:55</p>
<p><i>IPs</i> is a range of IP in dotted notation. You can specify range with the - (hyphen) and single ip with , (comma). You can also use ; (semicolon) to indicate different ip addresses. <br/> e.g. <br/> &quot;10.0.0.1-5;10.0.1.33&quot; expands into ip 10.0.0.1, 2, 3, 4, 5 and 10.0.1.33</p>
<p><i>PORTs</i> is a range of PORTS. You can specify range with the - (hyphen) and single port with , (comma). <br/> e.g. <br/> &quot;20-25,80,110&quot; expands into ports 20, 21, 22, 23, 24, 25, 80 and 110</p>
<p><b>NOTE:</b> <br/> you can reverse the matching of the TARGET by adding the -R option to the command line. So if you want to sniff ALL the traffic BUT the one coming or going to 10.0.0.1 you can specify &quot;./ettercap -R /10.0.0.1/&quot;</p>
<p><b>NOTE:</b> <br/> TARGETs are also responsible for the initial scan of the LAN. You can use them to limit the scan to a subset of the hosts in the netmask. The combined result of the two targets will be scanned. Remember that not specifying a target means &quot;no target&quot;, but specifying &quot;//&quot; means &quot;all the hosts in the subnet&quot;.</p>

 <h2>PRIVILEGES DROPPING</h2>
<p>ettercap needs root privileges to open the Link Layer sockets. After the initialization phase, the root privs are not needed anymore, so ettercap drops them to UID = 65535 (nobody). Since ettercap has to write (create) log files, it must be executed in a directory with the right permissions (e.g. /tmp/). If you want to drop privs to a different uid, you can export the environment variable EC_UID with the value of the uid you want to drop the privs to (e.g. export EC_UID=500) or set the correct parameter in the etter.conf file.</p>

 <h2>SSL MITM ATTACK</h2>
<p>SSL mitm attack is dependent on TCP traffic redirection to a custom listener port of ettercap. The redir_command_on and redir_command_off configuration variables take care of this (see &quot;etter.conf(5)&quot;). <br/> However, when ettercap starts, traffic for any source and any destination targeted for the redirectable services will be redirected to ettercap and the SSL stream will be intercepted. <br/> This may not be the desired behaviour. Therefore you can adjust the redirect rules after ettercap has been started using the selected user interface.</p>
<p>While performing the SSL mitm attack, ettercap substitutes the real ssl certificate with its own. The fake certificate is created on the fly and all the fields are filled according to the real cert presented by the server. Only the issuer is modified and signed with the private key contained in the 'etter.ssl.crt' file. If you want to use a different private key you have to regenerate this file. To regenerate the cert file use the following commands:</p>
<p>openssl genrsa -out etter.ssl.crt 1024 <br/> openssl req -new -key etter.ssl.crt -out tmp.csr <br/> openssl x509 -req -days 1825 -in tmp.csr -signkey etter.ssl.crt -out tmp.new <br/> cat tmp.new &gt;&gt; etter.ssl.crt <br/> rm -f tmp.new tmp.csr</p>
<p>NOTE: SSL mitm is not available (for now) in bridged mode.</p>
<p>NOTE: You can use the --certificate/--private-key long options if you want to specify a different file rather than the etter.ssl.crt file.</p>

 <h2>OPTIONS</h2>
<p>Options that make sense together can generally be combined. ettercap will warn the user about unsupported option combinations.</p>
<dl> 
<dt><b>SNIFFING AND ATTACK OPTIONS</b></dt> 

</dl>
<p>ettercap NG has a new unified sniffing method. This implies that ip_forwarding in the kernel is always disabled and the forwarding is done by ettercap. Every packet with destination mac address equal to the host's mac address and destination ip address different for the one bound to the iface will be forwarded by ettercap. Before forwarding them, ettercap can content filter, sniff, log or drop them. It does not matter how these packets are hijacked, ettercap will process them. You can even use external programs to hijack packet. <br/> You have full control of what ettercap should receive. You can use the internal mitm attacks, set the interface in promisc mode, use plugins or use every method you want.</p>
<p>IMPORTANT NOTE: if you run ettercap on a gateway, remember to re-enable the ip_forwarding after you have killed ettercap. Since ettercap drops its privileges, it cannot restore the ip_forwarding for you.</p>
<dl> 
<dt><b>-M</b>, <b>--mitm &lt;METHOD:ARGS&gt;</b></dt> 
<dd>MITM attack <br/> This option will activate the man in the middle attack. The mitm attack is totally independent from the sniffing. The aim of the attack is to hijack packets and redirect them to ettercap. The sniffing engine will forward them if necessary. <br/> You can choose the mitm attack that you prefer and also combine some of them to perform different attacks at the same time. <br/> If a mitm method requires some parameters you can specify them after the colon. (e.g. -M dhcp:ip_pool,netmask,etc ) <p>The following mitm attacks are available:</p> </dd>
</dl> <dl> 
<dt><b>arp</b> ([remote],[oneway])</dt> 
<dd>This method implements the ARP poisoning mitm attack. ARP requests/replies are sent to the victims to poison their ARP cache. Once the cache has been poisoned the victims will send all packets to the attacker which, in turn, can modify and forward them to the real destination. <p>In silent mode (-z option) only the first target is selected, if you want to poison multiple target in silent mode use the -j option to load a list from a file.</p> <p>You can select empty targets and they will be expanded as 'ANY' (all the hosts in the LAN). The target list is joined with the hosts list (created by the arp scan) and the result is used to determine the victims of the attack.</p> <p>The parameter &quot;remote&quot; is optional and you have to specify it if you want to sniff remote ip address poisoning a gateway. Indeed if you specify a victim and the gw in the TARGETS, ettercap will sniff only connection between them, but to enable ettercap to sniff connections that pass thru the gw, you have to use this parameter.</p> <p>The parameter &quot;oneway&quot; will force ettercap to poison only from TARGET1 to TARGET2. Useful if you want to poison only the client and not the router (where an arp watcher can be in place).</p> <p>Example:</p> <p>the targets are: /10.0.0.1-5/ /10.0.0.15-20/ <br/> and the host list is: 10.0.0.1 10.0.0.3 10.0.0.16 10.0.0.18</p> <p>the associations between the victims will be: <br/> 1 and 16, 1 and 18, 3 and 16, 3 and 18</p> <p>if the targets overlap each other, the association with identical ip address will be skipped.</p> <p>NOTE: if you manage to poison a client, you have to set correct routing table in the kernel specifying the GW. If your routing table is incorrect, the poisoned clients will not be able to navigate the Internet.</p>   </dd> 
<dt><b>icmp</b> (MAC/IP)</dt> 
<dd>This attack implements ICMP redirection. It sends a spoofed icmp redirect message to the hosts in the lan pretending to be a better route for internet. All connections to internet will be redirected to the attacker which, in turn, will forward them to the real gateway. The resulting attack is a HALF-DUPLEX mitm. Only the client is redirected, since the gateway will not accept redirect messages for a directly connected network. BE SURE TO NOT USE FILTERS THAT MODIFY THE PAYLOAD LENGTH. you can use a filter to modify packets, but the length must be the same since the tcp sequences cannot be updated in both ways. <br/> You have to pass as argument the MAC and the IP address of the real gateway for the lan. <br/> Obviously you have to be able to sniff all the traffic. If you are on a switch you have to use a different mitm attack such as arp poisoning. <p>NOTE: to restrict the redirection to a given target, specify it as a TARGET</p> <p>Example:</p> <p>-M icmp:00:11:22:33:44:55/10.0.0.1</p> <p>will redirect all the connections that pass thru that gateway.</p>   </dd> 
<dt><b>dhcp</b> (ip_pool/netmask/dns)</dt> 
<dd>This attack implements DHCP spoofing. It pretends to be a DHCP server and tries to win the race condition with the real one to force the client to accept the attacker's reply. This way ettercap is able to manipulate the GW parameter and hijack all the outgoing traffic generated by the clients. <br/> The resulting attack is a HALF-DUPLEX mitm. So be sure to use appropriate filters (see above in the ICMP section). <p>You have to pass the ip pool to be used, the netmask and the ip of the dns server. Since ettercap tries to win the race with the real server, it DOES NOT CHECK if the ip is already assigned. You have to specify an ip pool of FREE addresses to be used. The ip pool has the same form of the target specification.</p> <p>If the client sends a dhcp request (suggesting an ip address) ettercap will ack on that ip and modify only the gw option. If the client makes a dhcp discovery, ettercap will use the first unused ip address of the list you have specified on command line. Every discovery consumes an ip address. When the list is over, ettercap stops offering new ip addresses and will reply only to dhcp requests. <br/> If you don't want to offer any ip address, but only change the router information of dhcp request/ack, you can specify an empty ip_pool.</p> <p>BIG WARNING: if you specify a list of ip that are in use, you will mess your network! In general, use this attack carefully. It can really mess things up! When you stop the attack, all the victims will be still convinced that ettercap is the gateway until the lease expires...</p> <p>Example:</p> <p>-M dhcp:192.168.0.30,35,50-60/255.255.255.0/192.168.0.1 <br/> reply to DHCP offer and request.</p> <p>-M dhcp:/255.255.255.0/192.168.0.1 <br/> reply only to DHCP request.</p>  </dd> 
<dt><b>port</b> ([remote],[tree])</dt> 
<dd>This attack implements Port Stealing. This technique is useful to sniff in a switched environment when ARP poisoning is not effective (for example where static mapped ARPs are used). <p>It floods the LAN (based on port_steal_delay option in etter.conf) with ARP packets. If you don't specify the &quot;tree&quot; option, the destination MAC address of each &quot;stealing&quot; packet is the same as the attacker's one (other NICs won't see these packets), the source MAC address will be one of the MACs in the host list. This process &quot;steals&quot; the switch port of each victim host in the host list. Using low delays, packets destined to &quot;stolen&quot; MAC addresses will be received by the attacker, winning the race condition with the real port owner. When the attacker receives packets for &quot;stolen&quot; hosts, it stops the flooding process and performs an ARP request for the real destination of the packet. When it receives the ARP reply it's sure that the victim has &quot;taken back&quot; his port, so ettercap can re-send the packet to the destination as is. Now we can re-start the flooding process waiting for new packets.</p> <p>If you use the &quot;tree&quot; option, the destination MAC address of each stealing packet will be a bogus one, so these packets will be propagated to other switches (not only the directly connected one). This way you will be able to steal ports on other switches in the tree (if any), but you will generate a huge amount of traffic (according to port_steal_delay). The &quot;remote&quot; option has the same meaning as in &quot;arp&quot; mitm method.</p> <p>When you stop the attack, ettercap will send an ARP request to each stolen host giving back their switch ports. <br/> You can perform either HALF or FULL DUPLEX mitm according to target selection.</p> <p>NOTE: Use this mitm method only on ethernet switches. Use it carefully, it could produce performances loss or general havoc.</p> <p>NOTE: You can NOT use this method in only-mitm mode (-o flag), because it hooks the sniffing engine, and you can't use interactive data injection.</p> <p>NOTE: It could be dangerous to use it in conjunction with other mitm methods.</p> <p>NOTE: This mitm method doesn't work on Solaris and Windows because of the lipcap and libnet design and the lack of certain ioctl(). (We will feature this method on these OSes if someone will request it...)</p> <p>Example:</p> <p>The targets are: /10.0.0.1/ /10.0.0.15/ <br/> You will intercept and visualize traffic between 10.0.0.1 and 10.0.0.15, but you will receive all the traffic for 10.0.0.1 and 10.0.0.15 too.</p> <p>The target is: /10.0.0.1/ <br/> You will intercept and visualize all the traffic for 10.0.0.1.</p>     </dd> 
<dt><b>ndp</b> ([remote],[oneway])</dt> 
<dd><b>NOTE:</b> This MITM method is only supported if IPv6 support has been enabled. <p>This method implements the NDP poisoning attack which is used for MITM of IPv6 connections. ND requests/replies are sent to the victims to poison their neighbor cache. Once the cache has been poisoned the victims will send all IPv6 packets to the attacker which, in turn, can modify and forward them to the real destination.</p> <p>In silent mode (-z option) only the first target is selected, if you want to poison multiple target in silent mode use the -j option to load a list from a file.</p> <p>You can select empty targets and they will be expanded as 'ANY' (all the hosts in the LAN). The target list is joined with the hosts list (created by the arp scan) and the result is used to determine the victims of the attack.</p> <p>The parameter &quot;remote&quot; is optional and you have to specify it if you want to sniff remote ip address poisoning a gateway. Indeed if you specify a victim and the gw in the TARGETS, ettercap will sniff only connection between them, but to enable ettercap to sniff connections that pass thru the gw, you have to use this parameter.</p> <p>The parameter &quot;oneway&quot; will force ettercap to poison only from TARGET1 to TARGET2. Useful if you want to poison only the client and not the router (where an arp watcher can be in place).</p> <p>Example:</p> <p>Targets are: //fe80::260d:afff:fe6e:f378/ //2001:db8::2:1/ <br/> Ranges of IPv6 addresses are not yet supported.</p> <p>NOTE: if you manage to poison a client, you have to set correct routing table in the kernel specifying the GW. If your routing table is incorrect, the poisoned clients will not be able to navigate the Internet.</p> <p>NOTE: in IPv6 usually the link-local address of the router is being used as the gateway address. Therefore you need to set the link-local address of the router as one target and the global-unicast address of the victim as the other in order to set up a successful IPv6 MITM attack using NDP poisoning.</p> </dd>
</dl> 
<dl> 
<dt><b>-o</b>, <b>--only-mitm</b></dt> 
<dd>This options disables the sniffing thread and enables only the mitm attack. Useful if you want to use ettercap to perform mitm attacks and another sniffer (such as wireshark) to sniff the traffic. Keep in mind that the packets are not forwarded by ettercap. The kernel will be responsible for the forwarding. Remember to activate the &quot;ip forwarding&quot; feature in your kernel.  </dd> 
<dt><b>-f</b>, <b>--pcapfilter &lt;FILTER&gt;</b></dt> 
<dd>Set a capturing filter in the pcap library. The format is the same as tcpdump(1). Remember that this kind of filter will not sniff packets out of the wire, so if you want to perform a mitm attack, ettercap will not be able to forward hijacked packets. <br/> These filters are useful to decrease the network load impact into ettercap decoding module.  </dd> 
<dt><b>-B</b>, <b>--bridge &lt;IFACE&gt;</b></dt> 
<dd>BRIDGED sniffing <br/> You need two network interfaces. ettercap will forward form one to the other all the traffic it sees. It is useful for man in the middle at the physical layer. It is totally stealthy since it is passive and there is no way for an user to see the attacker. <br/> You can content filter all the traffic as you were a transparent proxy for the &quot;cable&quot;.   </dd> 
<dt><b>OFF LINE SNIFFING</b></dt> 
 
<dt><b>-r</b>, <b>--read &lt;FILE&gt;</b></dt> 
<dd>OFF LINE sniffing <br/> With this option enabled, ettercap will sniff packets from a pcap compatible file instead of capturing from the wire. <br/> This is useful if you have a file dumped from tcpdump or wireshark and you want to make an analysis (search for passwords or passive fingerprint) on it. <br/> Obviously you cannot use &quot;active&quot; sniffing (arp poisoning or bridging) while sniffing from a file.</dd> 
<dt><b>-w</b>, <b>--write &lt;FILE&gt;</b></dt> 
<dd>WRITE packet to a pcap file <br/> This is useful if you have to use &quot;active&quot; sniffing (arp poison) on a switched LAN but you want to analyze the packets with tcpdump or wireshark. You can use this option to dump the packets to a file and then load it into your favourite application. <p>NOTE: dump file collect ALL the packets disregarding the TARGET. This is done because you may want to log even protocols not supported by ettercap, so you can analyze them with other tools.</p> <p>TIP: you can use the -w option in conjunction with the -r one. This way you will be able to filter the payload of the dumped packets or decrypt WEP-encrypted WiFi traffic and dump them to another file.</p>   </dd> 
<dt><b>USER INTERFACES OPTIONS</b></dt> 
 
<dt><b>-T</b>, <b>--text</b></dt> 
<dd>The text only interface, only printf ;) <br/> It is quite interactive, press 'h' in every moment to get help on what you can do.  </dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode. It can be used only in conjunction with the console interface. It does not print packet content. It is useful if you want to convert pcap file to ettercap log files. <p>example:</p> <p>ettercap -Tq -L dumpfile -r pcapfile</p>  </dd> 
<dt><b>-s</b>, <b>--script &lt;COMMANDS&gt;</b></dt> 
<dd>With this option you can feed ettercap with command as they were typed on the keyboard by the user. This way you can use ettercap within your favourite scripts. There is a special command you can issue thru this command: s(x). this command will sleep for x seconds. <p>example:</p> <p>ettercap -T -s 'lq' will print the list of the hosts and exit <br/> ettercap -T -s 's(300)olqq' will collect the infos for 5 minutes, print the list of the local profiles and exit</p>   </dd> 
<dt><b>-C</b>, <b>--curses</b></dt> 
<dd>Ncurses based GUI. See <a href="/docs/linux/man/8-ettercap_curses/">ettercap_curses</a>(8) for a full description.   </dd> 
<dt><b>-G</b>, <b>--gtk</b></dt> 
<dd>The nice GTK2 interface (thanks Daten...).   </dd> 
<dt><b>-D</b>, <b>--daemonize</b></dt> 
<dd>Daemonize ettercap. This option will detach ettercap from the current controlling terminal and set it as a daemon. You can combine this feature with the &quot;log&quot; option to log all the traffic in the background. If the daemon fails for any reason, it will create the file &quot;./ettercap_daemonized.log&quot; in which the error caught by ettercap will be reported. Furthermore, if you want to have a complete debug of the daemon process, you are encouraged to recompile ettercap in debug mode.    </dd> 
<dt><b>GENERAL OPTIONS</b></dt> 
 
<dt><b>-b</b>, <b>--broadcast</b></dt> 
<dd>Tells Ettercap to process packets coming from Broadcast address.  </dd> 
<dt><b>-i</b>, <b>--iface &lt;IFACE&gt;</b></dt> 
<dd>Use this &lt;IFACE&gt; instead of the default one. The interface can be unconfigured (requires libnet &gt;= 1.1.2), but in this case you cannot use MITM attacks and you should set the unoffensive flag.  </dd> 
<dt><b>-I</b>, <b>--iflist</b></dt> 
<dd>This option will print the list of all available network interfaces that can be used within ettercap. The option is particularly useful under windows where the name of the interface is not so obvious as under *nix.  </dd> 
<dt><b>-Y</b>, <b>--secondary &lt;interface list&gt;</b></dt> 
<dd>Specify a list of (or single) secondary interfaces to capture packets from.  </dd> 
<dt><b>-A</b>, <b>--address &lt;ADDRESS&gt;</b></dt> 
<dd>Use this &lt;ADDRESS&gt; instead of the one autodetected for the current iface. This option is useful if you have an interface with multiple ip addresses.  </dd> 
<dt><b>-n</b>, <b>--netmask &lt;NETMASK&gt;</b></dt> 
<dd>Use this &lt;NETMASK&gt; instead of the one associated with the current iface. This option is useful if you have the NIC with an associated netmask of class B and you want to scan (with the arp scan) only a class C.  </dd> 
<dt><b>-R</b>, <b>--reversed</b></dt> 
<dd>Reverse the matching in the TARGET selection. It means not(TARGET). All but the selected TARGET.  </dd> 
<dt><b>-t</b>, <b>--proto &lt;PROTO&gt;</b></dt> 
<dd>Sniff only PROTO packets (default is TCP + UDP). <br/> This is useful if you want to select a port via the TARGET specification but you want to differentiate between tcp or udp. <br/> PROTO can be &quot;tcp&quot;, &quot;udp&quot; or &quot;all&quot; for both.  </dd> 
<dt><b>-6</b>, <b>--ip6scan</b></dt> 
<dd>Send ICMPv6 probes to discover active IPv6 nodes on the link. This options sends a ping request to the all-nodes address to motivate active IPv6 hosts to respond. You should not use this option if you try to hide yourself. Therefore this option is optional. <p>NOTE: This option is only available if IPv6 support has been enabled.</p>  </dd> 
<dt><b>-z</b>, <b>--silent</b></dt> 
<dd>Do not perform the initial ARP scan of the LAN. <p>NOTE: you will not have the hosts list, so you can't use the multipoison feature. you can only select two hosts for an ARP poisoning attack, specifying them through the TARGETs</p>  </dd> 
<dt><b>-p</b>, <b>--nopromisc</b></dt> 
<dd>Usually, ettercap will put the interface in promisc mode to sniff all the traffic on the wire. If you want to sniff only your connections, use this flag to NOT enable the promisc mode.  </dd> 
<dt><b>-S</b>, <b>--nosslmitm</b></dt> 
<dd>Usually, ettercap forges SSL certificates in order to intercept https traffic. This option disables that behavior.  </dd> 
<dt><b>-u</b>, <b>--unoffensive</b></dt> 
<dd>Every time ettercap starts, it disables ip forwarding in the kernel and begins to forward packets itself. This option prevent to do that, so the responsibility of ip forwarding is left to the kernel. <br/> This options is useful if you want to run multiple ettercap instances. You will have one instance (the one without the -u option) forwarding the packets, and all the other instances doing their work without forwarding them. Otherwise you will get packet duplicates. <br/> It also disables the internal creation of the sessions for each connection. It increases performances, but you will not be able to modify packets on the fly. <br/> If you want to use a mitm attack you have to use a separate instance. <br/> You have to use this option if the interface is unconfigured (without an ip address.) <br/> This is also useful if you want to run ettercap on the gateway. It will not disable the forwarding and the gateway will correctly route the packets.  </dd> 
<dt><b>-j</b>, <b>--load-hosts &lt;FILENAME&gt;</b></dt> 
<dd>It can be used to load a hosts list from a file created by the -k option. (see below)  </dd> 
<dt><b>-k</b>, <b>--save-hosts &lt;FILENAME&gt;</b></dt> 
<dd>Saves the hosts list to a file. Useful when you have many hosts and you don't want to do an ARP storm at startup any time you use ettercap. Simply use this options and dump the list to a file, then to load the information from it use the -j &lt;filename&gt; option.  </dd> 
<dt><b>-P</b>, <b>--plugin &lt;PLUGIN&gt;</b></dt> 
<dd>Run the selected PLUGIN. Many plugins need target specification, use TARGET as always. Use multiple occurrences of this parameter to select multiple plugins. <br/> In console mode (-C option), standalone plugins are executed and then the application exits. Hook plugins are activated and the normal sniffing is performed. <br/> To have a list of the available external plugins use &quot;list&quot; (without quotes) as plugin name (e.g. ./ettercap -P list). <p>NOTE: you can also activate plugins directly from the interfaces (always press &quot;h&quot; to get the inline help)</p> <p>More detailed info about plugins and about how to write your own are found in the man page <a href="/docs/linux/man/8-ettercap_plugins/">ettercap_plugins</a>(8)</p>  </dd> 
<dt><b>--plugin-list &lt;PLUGIN1&gt;[,&lt;PLUGIN2&gt;,...]</b></dt> 
<dd>Instead of providing multiple occurrences of -P plugin, --plugin-list can be used followed by a comma sepaparated list without any spaces. (e.g. ./ettercap --plugin-list plugin1,plugin2).  </dd> 
<dt><b>-F</b>, <b>--filter &lt;FILE&gt;</b></dt> 
<dd>Load the filter from the file &lt;FILE&gt;. The filter must be compiled with <a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8). The utility will compile the filter script and produce an ettercap-compliant binary filter file. Read the <a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8) man page for the list of functions you can use inside a filter script. Any number of filters can be loaded by specifying the option multiple times; packets are passed through each filter in the order specified on the command line. You can also load a script without enabling it by appending :0 to the filename. <br/> NOTE: these filters are different from those set with --pcapfilter. An ettercap filter is a content filter and can modify the payload of a packet before forwarding it. Pcap filter are used to capture only certain packets. <br/> NOTE: you can use filters on pcapfile to modify them and save to another file, but in this case you have to pay attention on what you are doing, since ettercap will not recalculate checksums, nor split packets exceeding the mtu (snaplen) nor anything like that.  </dd> 
<dt><b>-W</b>, <b>--wifi-key &lt;KEY&gt;</b></dt> 
<dd>You can specify a key to decrypt WiFi packets (WEP or WPA). Only the packets decrypted successfully will be passed to the decoders stack, the others will be skipped with a message. <br/> The parameter has the following syntax: type:bits:t:string. Where 'type' can be: wep, wpa-pws or wpa-psk, 'bits' is the bit length of the key (64, 128 or 256), 't' is the type of the string ('s' for string and 'p' for passphrase). 'string' can be a string or an escaped hex sequences. <p>example: <br/> --wifi-key wep:128:p:secret <br/> --wifi-key wep:128:s:ettercapwep0 <br/> --wifi-key 'wep:64:s:\x01\x02\x03\x04\x05' <br/> --wifi-key wpa:pwd:ettercapwpa:ssid <br/> --wifi-key wpa:psk: <br/> 663eb260e87cf389c6bd7331b28d82f5203b0cae4e315f9cbb7602f3236708a6</p>   </dd> 
<dt><b>-a</b>, <b>--config &lt;CONFIG&gt;</b></dt> 
<dd>Loads an alternative config file instead of the default in /etc/etter.conf. This is useful if you have many preconfigured files for different situations.</dd> 
<dt><b>--certificate &lt;FILE&gt;</b></dt> 
<dd>Tells Ettercap to use the specified certificate file for the SSL MiTM attack.  </dd> 
<dt><b>--private-key &lt;FILE&gt;</b></dt> 
<dd>Tells Ettercap to use the specified private key file for the SSL MiTM attack.   </dd> 
<dt><b>VISUALIZATION OPTIONS</b></dt> 
 
<dt><b>-e</b>, <b>--regex &lt;REGEX&gt;</b></dt> 
<dd>Handle only packets that match the regex. <br/> This option is useful in conjunction with -L. It logs only packets that match the posix regex REGEX. <br/> It impacts even the visualization of the sniffed packets. If it is set only packets matching the regex will be displayed.  </dd> 
<dt><b>-V</b>, <b>--visual &lt;FORMAT&gt;</b></dt> 
<dd>Use this option to set the visualization method for the packets to be displayed. <p>FORMAT may be one of the following:</p>   </dd>
</dl> <dl> 
<dt><b>hex</b></dt> 
<dd>Print the packets in hex format. <p>example:</p> <p>the string &quot;HTTP/1.1 304 Not Modified&quot; becomes:</p> <p>0000: 4854 5450 2f31 2e31 2033 3034 204e 6f74 HTTP/1.1 304 Not <br/> 0010: 204d 6f64 6966 6965 64 Modified</p>  </dd> 
<dt><b>ascii</b></dt> 
<dd>Print only &quot;printable&quot; characters, the others are displayed as dots '.'  </dd> 
<dt><b>text</b></dt> 
<dd>Print only the &quot;printable&quot; characters and skip the others.  </dd> 
<dt><b>ebcdic</b></dt> 
<dd>Convert an EBCDIC text to ASCII.  </dd> 
<dt><b>html</b></dt> 
<dd>Strip all the html tags from the text. A tag is every string between &lt; and &gt;. <p>example:</p> <p>&lt;title&gt;This is the title&lt;/title&gt;, but the following &lt;string&gt; will not be displayed.</p> <p>This is the title, but the following will not be displayed.</p>  </dd> 
<dt><b>utf8</b></dt> 
<dd>Print the packets in UTF-8 format. The encoding used while performing the conversion is declared in the etter.conf(5) file.  </dd>
</dl> 

<dl> 
<dt><b>-d</b>, <b>--dns</b></dt> 
<dd>Resolve ip addresses into hostnames. <p>NOTE: this may seriously slow down ettercap while logging passive information. Every time a new host is found, a query to the dns is performed. Ettercap keeps a cache for already resolved host to increase the speed, but new hosts need a new query and the dns may take up to 2 or 3 seconds to respond for an unknown host.</p> <p>HINT: ettercap collects the dns replies it sniffs in the resolution table, so even if you specify to not resolve the hostnames, some of them will be resolved because the reply was previously sniffed. think about it as a passive dns resolution for free... ;)</p>  </dd> 
<dt><b>-E</b>, <b>--ext-headers</b></dt> 
<dd>Print extended headers for every displayed packet. (e.g. mac addresses)  </dd> 
<dt><b>-Q</b>, <b>--superquiet</b></dt> 
<dd>Super quiet mode. Do not print users and passwords as they are collected. Only store them in the profiles. It can be useful to run ettercap in text only mode but you don't want to be flooded with dissectors messages. Useful when using plugins because the sniffing process is always active, it will print all the collected infos, with this option you can suppress these messages. <br/> NOTE: this options automatically sets the -q option. <p>example:</p> <p>ettercap -TzQP finger /192.168.0.1/22</p>     </dd> 
<dt><b>LOGGING OPTIONS</b></dt> 
 
<dt><b>-L</b>, <b>--log &lt;LOGFILE&gt;</b></dt> 
<dd>Log all the packets to binary files. These files can be parsed by <a href="/docs/linux/man/8-etterlog/">etterlog</a>(8) to extract human readable data. With this option, all packets sniffed by ettercap will be logged, together with all the passive info (host info + user &amp; pass) it can collect. Given a LOGFILE, ettercap will create LOGFILE.ecp (for packets) and LOGFILE.eci (for the infos). <p>NOTE: if you specify this option on command line you don't have to take care of privileges since the log file is opened in the startup phase (with high privs). But if you enable the log option while ettercap is already started, you have to be in a directory where uid = 65535 or uid = EC_UID can write.</p> <p>NOTE: the logfiles can be compressed with the deflate algorithm using the -c option.</p>  </dd> 
<dt><b>-l</b>, <b>--log-info &lt;LOGFILE&gt;</b></dt> 
<dd>Very similar to -L but it logs only passive information + users and passwords for each host. The file will be named LOGFILE.eci  </dd> 
<dt><b>-m</b>, <b>--log-msg &lt;LOGFILE&gt;</b></dt> 
<dd>It stores in &lt;LOGFILE&gt; all the user messages printed by ettercap. This can be useful when you are using ettercap in daemon mode or if you want to track down all the messages. Indeed, some dissectors print messages but their information is not stored anywhere, so this is the only way to keep track of them.  </dd> 
<dt><b>-c</b>, <b>--compress</b></dt> 
<dd>Compress the logfile with the gzip algorithm while it is dumped. <a href="/docs/linux/man/8-etterlog/">etterlog</a>(8) is capable of handling both compressed and uncompressed log files.  </dd> 
<dt><b>-o</b>, <b>--only-local</b></dt> 
<dd>Stores profiles information belonging only to the LAN hosts. <p>NOTE: this option is effective only against the profiles collected in memory. While logging to a file ALL the hosts are logged. If you want to split them, use the related <a href="/docs/linux/man/8-etterlog/">etterlog</a>(8) option.</p>  </dd> 
<dt><b>-O</b>, <b>--only-remote</b></dt> 
<dd>Stores profiles information belonging only to remote hosts.     </dd> 
<dt><b>STANDARD OPTIONS</b></dt> 
 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version and exit.  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>prints the help screen with a short summary of the available options.     </dd>
</dl> <h2>EXAMPLES</h2>
<p>Here are some examples of using ettercap.</p>
<dl> 
<dt><b>ettercap -Tp</b></dt> 
<dd> <p>Use the console interface and do not put the interface in promisc mode. You will see only your traffic.</p>  </dd> 
<dt><b>ettercap -Tzq</b></dt> 
<dd> <p>Use the console interface, do not ARP scan the net and be quiet. The packet content will not be displayed, but user and passwords, as well as other messages, will be displayed.</p>  </dd> 
<dt><b>ettercap -T -j /tmp/victims -M arp /10.0.0.1-7/ /10.0.0.10-20/</b></dt> 
<dd> <p>Will load the hosts list from /tmp/victims and perform an ARP poisoning attack against the two target. The list will be joined with the target and the resulting list is used for ARP poisoning.</p>  </dd> 
<dt><b>ettercap -T -M arp // //</b></dt> 
<dd> <p>Perform the ARP poisoning attack against all the hosts in the LAN. BE CAREFUL !!</p>  </dd> 
<dt><b>ettercap -T -M arp:remote /192.168.1.1/ /192.168.1.2-10/</b></dt> 
<dd> <p>Perform the ARP poisoning against the gateway and the host in the lan between 2 and 10. The 'remote' option is needed to be able to sniff the remote traffic the hosts make through the gateway.</p>  </dd> 
<dt><b>ettercap -Tzq //110</b></dt> 
<dd> <p>Sniff only the pop3 protocol from every hosts.</p>  </dd> 
<dt><b>ettercap -Tzq /10.0.0.1/21,22,23</b></dt> 
<dd> <p>Sniff telnet, ftp and ssh connections to 10.0.0.1.</p>  </dd> 
<dt><b>ettercap -P list</b></dt> 
<dd> <p>Prints the list of all available plugins</p>   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>~/.config/ettercap_gtk</b></dt> 
<dd> <p>Stores persistent information (e.g., window placement) between sessions.</p>   </dd>
</dl> <h2>ORIGINAL AUTHORS</h2>
<p>Alberto Ornaghi (ALoR) &lt;alor@users.sf.net&gt; <br/> Marco Valleri (NaGA) &lt;naga@antifork.org&gt;</p> <h2>PROJECT STEWARDS</h2>
<p>Emilio Escobar (exfil) &lt;eescobar@gmail.com&gt; <br/> Eric Milam (Brav0Hax) &lt;jbrav.hax@gmail.com&gt;</p> <h2>OFFICIAL DEVELOPERS</h2>
<p>Mike Ryan (justfalter) &lt;falter@gmail.com&gt; <br/> Gianfranco Costamagna (LocutusOfBorg) &lt;costamagnagianfranco@yahoo.it&gt; <br/> Antonio Collarino (sniper) &lt;anto.collarino@gmail.com&gt; <br/> Ryan Linn &lt;sussuro@happypacket.net&gt; <br/> Jacob Baines &lt;baines.jacob@gmail.com&gt;</p> <h2>CONTRIBUTORS</h2>
<p>Dhiru Kholia (kholia) &lt;dhiru@openwall.com&gt; <br/> Alexander Koeppe (koeppea) &lt;format_c@online.de&gt; <br/> Martin Bos (PureHate) &lt;purehate@backtrack.com&gt; <br/> Enrique Sanchez <br/> Gisle Vanem &lt;giva@bgnett.no&gt; <br/> Johannes Bauer &lt;JohannesBauer@gmx.de&gt; <br/> Daten (Bryan Schneiders) &lt;daten@dnetc.org&gt;</p>

 <h2>SEE ALSO</h2>
<p><i>etter.conf(5)</i> <i><a href="/docs/linux/man/8-ettercap_curses/">ettercap_curses</a>(8)</i> <i><a href="/docs/linux/man/8-ettercap_plugins/">ettercap_plugins</a>(8)</i> <i><a href="/docs/linux/man/8-etterlog/">etterlog</a>(8)</i> <i><a href="/docs/linux/man/8-etterfilter/">etterfilter</a>(8)</i> <i>ettercap-pkexec(8)</i></p>

 <h2>AVAILABILITY</h2>
<p>https://github.com/Ettercap/ettercap/downloads</p>
 <h2>GIT</h2>
<p>git clone git://github.com/Ettercap/ettercap.git <br/> or <br/> git clone https://github.com/Ettercap/ettercap.git</p>
 <h2>BUGS</h2>
<p>Our software never has bugs. <br/> It just develops random features. ;)</p>
<p><b>KNOWN-BUGS</b></p>
<p>- ettercap doesn't handle fragmented packets... only the first segment will be displayed by the sniffer. However all the fragments are correctly forwarded.</p>
<p>+ please send bug-report, patches or suggestions to &lt;ettercap-betatesting@lists.sourceforge.net&gt; or visit https://github.com/Ettercap/ettercap/issues.</p>
<p>+ to report a bug, follow the instructions in the README.BUGS file</p>

 <h2>PHILOLOGICAL HISTORY</h2>
<p>&quot;Even if blessed with a feeble intelligence, they are cruel and smart...&quot; this is the description of Ettercap, a monster of the RPG Advanced Dungeons &amp; Dragon.</p>
<p>The name &quot;ettercap&quot; was chosen because it has an assonance with &quot;ethercap&quot; which means &quot;ethernet capture&quot; (what ettercap actually does) and also because such monsters have a powerful poison... and you know, arp poisoning... ;)</p>

 <h2>The Lord Of The (Token)Ring</h2>
<p>(the fellowship of the packet)</p>
<p>&quot;One Ring to link them all, One Ring to ping them, <br/> one Ring to bring them all and in the darkness sniff them.&quot;</p>

 <h2>Last words</h2>
<p>&quot;Programming today is a race between software engineers striving to build bigger and better idiot-proof programs, and the Universe trying to produce bigger and better idiots. So far, the Universe is winning.&quot; - Rich Cook</p>
