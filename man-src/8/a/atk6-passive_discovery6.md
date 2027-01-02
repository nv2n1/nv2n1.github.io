---
title: "atk6-passive_discovery6(8)"
name: "atk6-passive_discovery6"
section: "8"
letter: "a"
url: "/docs/linux/man/8-atk6-passive_discovery6/"
description: "The Hacker Choice's IPv6 Attack Toolkit (aka thc-ipv6)"
---

<p>The Hacker Choice's IPv6 Attack Toolkit (aka thc-ipv6)</p> <h2>SYNOPSIS</h2>
<pre><code>tool [options] ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents each of the <b>attack-toolkit6</b> tools. Not all options are listed here, to see the full list of options of each tool please invoke them with <b>-h.</b></p>
<dl> 
 
<dd>Note that on Debian (if you read this on Debian) command names are prefixed with <i>atk6-</i> , so for example the tool <b>alive6</b> should be invoked as <i>atk6-alive6.</i> This is a Debian-only modification.</dd>
</dl>
<dl> 
<dt><b>address6 &lt;mac-address/ipv4-address/ipv6-address&gt; [ipv6-prefix]</b></dt> 
<dd>Converts a mac or ipv4 address to an ipv6 address (link local if no prefix is given as 2nd option) or, when given an ipv6 address, prints the mac or ipv4 address. Prints all possible variations. Returns -1 on errors or the number of variations found.</dd> 
<dt><b>alive6 &lt;interface&gt; [unicast-or-multicast-address [remote-router]]</b></dt> 
<dd>Shows alive addresses in the segment. If you specify a remote router, the packets are sent with a routing header prefixed by fragmentation.</dd> 
<dt><b>covert_send6 &lt;interface&gt; &lt;target&gt; &lt;file&gt; [port]</b></dt> 
<dd>Sends the content of FILE covertly to the target.</dd> 
<dt><b>covert_send6d &lt;interface&gt; &lt;file&gt;</b></dt> 
<dd>Writes received covertly content to FILE.</dd> 
<dt><b>denial6 &lt;interface&gt; &lt;destination&gt; &lt;test-case-number&gt;</b></dt> 
<dd>Performs various denial of service attacks on a target.</dd> 
<dt><b>detect_sniffer6 &lt;interface&gt; [target-ip]</b></dt> 
<dd>Tests if systems on the local LAN are sniffing. Works against Windows, Linux, OS/X and *BSD systems.</dd> 
<dt><b>dnssecwalk [-e46] &lt;dns-server&gt; &lt;domain&gt;</b></dt> 
<dd>Performs DNSSEC NSEC walking.</dd> 
<dt><b>dos_mld &lt;interface&gt;</b></dt> 
<dd>This tools prevents new ipv6 interfaces to come up, by sending answers to duplicate ip6 checks (DAD). This results in a DOS for new ipv6 devices.</dd> 
<dt><b>dos-new-ip6 &lt;interface&gt;</b></dt> 
<dd>This tools prevents new ipv6 interfaces to come up, by sending answers to duplicate ip6 checks (DAD). This results in a DOS for new ipv6 devices.</dd> 
<dt><b>detect-new-ip6 &lt;interface&gt; [scriptname]</b></dt> 
<dd>This tools detects new ipv6 addresses joining the local network. If scriptname is supplied, it is executed with the detected IPv6 address as option.</dd> 
<dt><b>dnsdict6 [-t THREADS] &lt;domain&gt; [dictionary-file]</b></dt> 
<dd>Enumerates a domain for DNS entries, it uses a dictionary file if supplied or a built-in list otherwise.</dd> 
<dt><b>dnsrevenum6 &lt;dns-server&gt; &lt;ipv6-address&gt;</b></dt> 
<dd>Performs a fast reverse DNS enumeration.</dd> 
<dt><b>dump_router6 &lt;interface&gt;</b></dt> 
<dd>Dumps all local routers and their information.</dd> 
<dt><b>dump_dhcp6 &lt;interface&gt;</b></dt> 
<dd>Dumps all DHCPv6 servers and their information</dd> 
<dt><b>exploit6 &lt;interface&gt; &lt;destination&gt; [test-case-number]</b></dt> 
<dd>Performs exploits of various CVE known IPv6 vulnerabilities on the destination.</dd> 
<dt><b>extract_hosts6 &lt;file&gt;</b></dt> 
<dd>Prints the host parts of ipv6 addresses in file.</dd> 
<dt><b>extract_networks6 &lt;interface&gt;</b></dt> 
<dd>Prints the networks found in file.</dd> 
<dt><b>fake_advertise6 &lt;interface&gt; &lt;ip-address&gt; [target-address [own-mac-address]]</b></dt> 
<dd>Advertise ipv6 address on the network (with own mac if not defined) sending it to the all-nodes multicast address if no target specified.</dd> 
<dt><b>fake_dhcps6 &lt;interface&gt; &lt;network-address/prefix-length&gt; &lt;dns-server&gt;</b></dt> 
<dd>Fake DHCPv6 server. Used to configure an address and set a DNS server.</dd> 
<dt><b>fake_dns6d &lt;interface&gt; &lt;ipv6-address&gt;</b></dt> 
<dd>Fake DNS server that serves the same IPv6 address to any lookup request.</dd> 
<dt><b>fake_dnsupdate6 &lt;dns-server&gt; &lt;fqdn&gt; &lt;ipv6-address&gt;</b></dt> 
<dd>Send false DNS update requests.</dd> 
<dt><b>fake_mipv6 &lt;interface&gt; &lt;home-address&gt; &lt;home-agent-address&gt; &lt;care-of-address&gt;</b></dt> 
<dd>If the mobile IPv6 home-agent is mis-configured to accept MIPV6 updates without IPSEC, this will redirect all packets for home-address to care-of-address.</dd> 
<dt><b>fake_mld6 &lt;interface&gt; &lt;multicast-address&gt; [[target-address] [[ttl] [[own-ip] [own-mac-address]]]]</b></dt> 
<dd>Advertise yourself in a multicast group of your choice.</dd> 
<dt><b>fake_mld26 [-l] &lt;interface&gt; &lt;add|delete|query&gt; [multicast-address [target-address [ttl [own-ip [own-mac-address [destination-mac-address]]]]]]</b></dt> 
<dd>This uses the MLDv2 protocol. Only a subset of what the protocol is able to do is possible to implement via a command line.</dd> 
<dt><b>fake_mldrouter6 [-l] &lt;interface&gt; &lt;advertise|solicitate|terminate&gt; [own-ip [own-mac-address]]</b></dt> 
<dd>Announce, delete or solicitate MLD router - yourself or others.</dd> 
<dt><b>fake_pim6 [-t ttl] [-s src6] [-d dst6] &lt;interface&gt; {&lt;hello&gt; [dr_priority]|{join|prune} &lt;neighbor6&gt; &lt;multicast6&gt; &lt;target6&gt;}</b></dt> 
<dd>The hello command takes optionally the DR priority (default: 0).</dd> 
<dt><b>fake_router6 &lt;interface&gt; &lt;router-ip-link-local</b></dt> 
<dd>network-address/prefix-length&gt; &lt;mtu&gt; [mac-address] Announce yourself as a router and try to become the default router. If a non-existing mac-address is supplied, this results in a DOS.</dd> 
<dt><b>fake_router26 &lt;interface&gt;</b></dt> 
<dd>Like <b>fake_router6</b> with more options available.</dd> 
<dt><b>fake_solicitate6 &lt;interface&gt; &lt;solicited-ip&gt;</b></dt> 
<dd>Solicits IPv6 address on the network, sending it to the all-nodes multicast address.</dd> 
<dt><b>firewall6 [-u] &lt;interface&gt; &lt;destination&gt; &lt;port&gt; [test-case-no]</b></dt> 
<dd>Performs various ACL bypass attempts to check implementations. Defaults to TCP ports, option -u switches to UDP. For all test cases to work, ICMPv6 ping to the destination must be allowed.</dd> 
<dt><b>flood_advertise6 &lt;interface&gt;</b></dt> 
<dd>Flood the local network with neighbor advertisements.</dd> 
<dt><b>flood_dhcpc6 &lt;interface&gt; [domain-name]</b></dt> 
<dd>DHCP client flooder. Use to deplete the IP address pool a DHCP6 server is offering. Note: if the pool is very large, this is rather senseless.</dd> 
<dt><b>flood_mld6 &lt;interface&gt;</b></dt> 
<dd>Flood the local network with MLD reports.</dd> 
<dt><b>flood_mld26 &lt;interface&gt;</b></dt> 
<dd>Flood the local network with MLDv2 reports.</dd> 
<dt><b>flood_mldrouter6 &lt;interface&gt;</b></dt> 
<dd>Flood the local network with MLD router advertisements.</dd> 
<dt><b>flood_redir6 [-HFD] interface [target] [oldrouter [newrouter]]</b></dt> 
<dd>Flood a target with ICMPv6 redirects</dd> 
<dt><b>flood_router6 &lt;interface&gt;</b></dt> 
<dd>Flood the local network with router advertisements.</dd> 
<dt><b>flood_router26 &lt;interface&gt;</b></dt> 
<dd>Similar to <b>flood_router6</b> but with more options available.</dd> 
<dt><b>flood_rs6 [-sS] interface [target]</b></dt> 
<dd>Flood a network with ICMPv6 router solicitation messages</dd> 
<dt><b>flood_solicitate6 &lt;interface&gt; [target-ip]</b></dt> 
<dd>Flood the network with neighbor solicitations.</dd> 
<dt><b>four2six [-FHD] [-s src6] interface ipv6-to-ipv4-gateway ipv4-src ipv4-dst [port]</b></dt> 
<dd>Send (spoofed) packets over a 4to6 tunnel (IPv4 packets over IPv6 networks)</dd> 
<dt><b>fragmentation6 &lt;interface&gt; &lt;target-ip&gt;</b></dt> 
<dd>Performs fragment firewall and implementation checks, including denial-of-service.</dd> 
<dt><b>fuzz_ip6 [-x] [-t number | -T number] [-p number] [-IFSDHRJ] [-1|-2|-3|-4|-5|-6|-7] &lt;interface&gt; &lt;unicast-or-multicast-address&gt; [address-in-data-pkt]</b></dt> 
<dd>Fuzzes an icmp6 packet.</dd> 
<dt><b>fuzz_dhcpc6 [-1|-2|-3|-4|-5|-6|-7|-8|-9|-A|-B|-C|-D|-m] [-f mac] [-l link] [-v ipv6] [-x xid] [-c client] [-o options] interface</b></dt> 
<dd>Fuzzes messages sent to a DHCPv6 client.</dd> 
<dt><b>fuzz_dhcps6 [-t number | -T number] [-e number | -T number] [-p number] [-md] [-1|-2|-3|-4|-5|-6|-7|-8] interface [domain-name]</b></dt> 
<dd>Fuzzes a DHCPv6 server on specified packet types. <b>implementation6 &lt;interface&gt; &lt;destination&gt; [test-case-number]</b> Performs some ipv6 implementation checks, can be used to test firewalls too.</dd> 
<dt><b>implementation6d &lt;interface&gt;</b></dt> 
<dd>Identifies test packets by the implementation6 tool, useful to check what packets passed a firewall.</dd> 
<dt><b>inject_alive6 [-ap] &lt;interface&gt;</b></dt> 
<dd>This tool answers to keep-alive requests on PPPoE and 6in4 tunnels; for PPPoE0t also sends keep-alive requests. Note that the appropriate environment variable THC_IPV6_{PPPOE|6IN4} must be set. Option -a will actively send alive requests every 15 seconds. Option -p will not send replies to alive requests.</dd> 
<dt><b>inverse_lookup6 &lt;interface&gt; &lt;mac-address&gt;</b></dt> 
<dd>Performs an inverse address query, to get the IPv6 addresses that are assigned to a MAC address. Note that only few systems support this yet.</dd> 
<dt><b>kill_router6 &lt;interface&gt; &lt;target-ip&gt;</b></dt> 
<dd>Announce that target router is going down to delete it from the routing tables. If you supply a '*' as target-ip, this tool will sniff the network for RAs and immediately send the kill packet.</dd> 
<dt><b>ndpexhaust26 &lt;interface&gt; [-acpPTUrR] [-s sourceip6] &lt;target-network&gt;</b></dt> 
<dd>Flood the target /64 network with ICMPv6 TooBig error messages. This tool version is manyfold more effective than ndpexhaust6. -a add a hop-by-hop header with router alert. -c do not calculate the checksum to save time. -p send ICMPv6 Echo Requests. -P send ICMPv6 Echo Reply. -T send ICMPv6 Time-to-live-exceeded. -U send ICMPv6 Unreachable (no route). -r randomize the source from your /64 prefix. -R randomize the source fully. -s sourceip6 use this as source ipv6 address.</dd> 
<dt><b>ndpexhaust6 &lt;interface&gt; &lt;target-network&gt;</b></dt> 
<dd>Randomly pings IPs in target network.</dd> 
<dt><b>node_query6 &lt;interface&gt; &lt;target-ip&gt;</b></dt> 
<dd>Sends an ICMPv6 node query request to the target and dumps the replies.</dd> 
<dt><b>parasite6 &lt;interface&gt; [fake-mac]</b></dt> 
<dd>This is an &quot;ARP spoofer&quot; for IPv6, redirecting all local traffic to your own system (or nirvana if fake-mac does not exist) by answering falsely to Neighbor Solicitation requests, specifying FAKE-MAC results in a local DOS.</dd> 
<dt><b>passive_discovery6 &lt;interface&gt; [scriptname]</b></dt> 
<dd>Passively sniffs the network and dump all client's IPv6 addresses detected. If scriptname is supplied, it is called with the detected IPv6 address as first and the interface as second parameters.</dd> 
<dt><b>randicmp6 &lt;interface&gt; &lt;target-ip&gt;</b></dt> 
<dd>Sends all ICMPv6 type and code combinations to target.</dd> 
<dt><b>redir6 &lt;interface&gt; &lt;src-ip&gt; &lt;target-ip&gt; &lt;original-router&gt; &lt;new-router&gt; [new-router-mac]</b></dt> 
<dd>Implant a route into src-ip, which redirects all traffic to target-ip to new-ip. You must know the router which would handle the route. If the new-router-mac does not exist, this results in a DOS.</dd> 
<dt><b>redirsniff6 &lt;interface&gt; &lt;victim-ip&gt; &lt;destination-ip&gt; &lt;original-router&gt; [&lt;new-router&gt; [new-router-mac]]</b></dt> 
<dd>Implant a route into victim-ip, which redirects all traffic to destination-ip to new-router. You must know the router which would handle the route. If the new-router and new-router-mac does not exist, this results in a DoS.</dd> 
<dt><b>rsmurf6 &lt;interface&gt; &lt;victim-ip&gt;</b></dt> 
<dd>Smurfs the local network of the victim. Note: this depends on an implementation error, currently only verified on Linux (fixed in current versions). Evil: &quot;ff02::1&quot; as victim will DOS your local LAN completely.</dd> 
<dt><b>smurf6 &lt;interface&gt; &lt;victim-ip&gt; [multicast-network-address]</b></dt> 
<dd>Smurf the target with ICMPv6 echo replies. Target of echo request is the local all-nodes multicast address if not specified.</dd> 
<dt><b>sendpees6 &lt;interface&gt; &lt;key_length&gt; &lt;prefix&gt; &lt;victim-ip&gt;</b></dt> 
<dd>Send SEND neighbor solicitation messages and make target to verify a lota CGA and RSA signatures.</dd> 
<dt><b>sendpeesmp6 &lt;interface&gt; &lt;key_length&gt; &lt;prefix&gt; &lt;victim-ip&gt;</b></dt> 
<dd>Multithreaded version of <b>sendpees6.</b></dd> 
<dt><b>trace6 [-d] &lt;interface&gt; targetaddress [port]</b></dt> 
<dd>A basic but very fast traceroute6 program.</dd> 
<dt><b>thcping6 &lt;interface&gt; &lt;src6&gt; &lt;dst6&gt; &lt;srcmac&gt; &lt;dstmac&gt; &lt;data&gt;</b></dt> 
<dd>Craft your special ICMPv6 echo request packet.</dd> 
<dt><b>thcsyn6 [-AcDrRS] [-p port] [-s source-ip6] &lt;interface&gt; &lt;target&gt; &lt;port&gt;</b></dt> 
<dd>Flood the target port with TCP-SYN packets. If you supply &quot;x&quot; as port, it is randomized.</dd> 
<dt><b>toobig6 &lt;interface&gt; &lt;target-ip&gt; &lt;existing-ip&gt; &lt;mtu&gt;</b></dt> 
<dd>Implants the specified mtu on the target</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-nmap/">nmap</a></b>(1), <b>amap</b>(1), <b><a href="/docs/linux/man/8-dsniff/">dsniff</a></b>(8).</p> <h2>AUTHOR</h2>
<p>thc-ipv6 was written by van Hauser &lt;vh@thc.org&gt; / THC</p>
<p>The homepage for this toolkit is: https://github.com/vanhauser-thc/thc-ipv6</p>
<p>This manual page was written by Maykel Moya &lt;mmoya@mmoya.org&gt; and Arturo Borrero Gonzalez &lt;arturo@debian.org&gt;, for the Debian project (but may be used by others). It's based on previous work by Michael Gebetsroither &lt;gebi@grml.org&gt;.</p>
