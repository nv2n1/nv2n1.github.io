---
title: "scan6(1)"
name: "scan6"
section: "1"
letter: "s"
url: "/docs/linux/man/1-scan6/"
description: "scan6 – An IPv6 host scanner"
---

<p>scan6 – An IPv6 host scanner</p> <h2>SYNOPSIS</h2>
<pre><code>scan6 [-i INTERFACE] [-s SRC_ADDR[/LEN]] [-d DST_ADDR[/LEN | -L] [-r] [-S LINK_SRC_ADDR | -R] [-p PROBE_TYPE] [-P PAYLOAD_SIZE] [-o SRC_PORT] [-a DST_PORT] [-X TCP_FLAGS] [-P ADDRESS_TYPE] [-e] [-x RETRANS] [-o TIMEOUT] [-V VM_TYPE] [-b] [-B IPV4_ENCODING] [-k IEEE_OUI] [-K VENDOR] [-m PREFIXES_FILE] [-w IIDS_FILE] [-W IID] [-T] [-Q PREFIX/LEN] [-I INC_SIZE] [-c [-r LIMIT] [-l] [-z SECONDS] [-R] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>scan6</b> is an IPv6 address scanning tool that implements a number of advanced IPv6 address scanning techniques. It is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 protocols.</p>
<p><b>HOST SCANNING TECHNIQUES</b></p>
<p><b>scan6</b> employs a number of techniques to discover active IPv6 nodes. The following subsections discuss the different techniques employed for each type of IPv6 scan.</p>
<p><b>Local scans</b></p>
<p>For local scans, <b>scan6</b> operates (roughly) as follows:</p>

 <pre>+ The tool learns the local prefixes used for auto-configuration,
  and generates one address for each local prefix (in addition to
  a link-local address)
+ An ICMPv6 Echo Request message destined to the all-nodes on-link
  multicast address (ff02::1) is sent with each of the addresses 
  &quot;configured&quot; in the previous step. Probe packets are sent with
  different Source Addresses, such that they elicit responses from
  different addresses (as a result of the default IPv6 Source 
  Address selection policy). Hence. all (or most) addresses of 
  each node can be discovered.
+ The same procedure of the previous bullet is performed, but 
  this time with ICMPv6 packets that contain an unrecognized 
  option of type 10xxxxxx, such that ICMPv6 Parameter Problem 
  error messages are elicited. This allows the tool to discover 
  e.g. Windows nodes, which otherwise do not respond to multicasted
  ICMPv6 Echo Request messages.
+ Each time a new &quot;alive&quot; address is discovered, the corresponding
  Interface-ID is combined with all the local prefixes, and the 
  resulting addresses are probed (with unicasted packets). This 
  can help to discover all the SLAAC-derived and the &quot;private 
  addresses&quot;, since some responses might contain e.g. Modified 
  EUI-64 Format Identifiers, which are likely used with all the 
  available prefixes.
+ Finally, the tool removes any duplicate addresses, such that each
  unique address is informed to the user only once.</pre> <p>The aforementioned scheme can fail to discover some addresses for some implementation. For example, Mac OS X employs IPv6 addresses embedding IEEE-identifiers when responding to packets destined to a link-local multicast address (and hence the temporary addresses could not be learned).</p>
<p><b>Remote scans</b></p>
<p>scan6 employs a number of bran-new techniques for performing address scans of remote networks. Namely, it tries to mitigate a number of patterns in IPv6 addresses, such that the (theoretical) search space of 2**64 addresses is dramatically reduced. scan6 can leverage the following address patterns:</p>
 <pre>+ SLAAC addresses of specific vendors: Addresses that embedd the MAC
  address of the corresponding network interface card.
+ virtual host addresses: Most virtualization technologies select 
  their MAC addresses from specific IEEE OUIs (e.g., VirtualBox 
  employs the OUI 00:50:56)
+ &quot;low-byte&quot; addresses: in which only the lowest order (or the two
  lowest order) word of the IID contains a small integer (with the
  rest of the words being set to zero)
+ &quot;port-based&quot; addresses: in which one of the two low order 16 bit
  16-bit words of the IID encodes de service port number of the
  main service being hosted on the targer node.
+ IPv4-based addresses: in which the IID encodes the IPv4-address 
  of the network interface (as in 2001:db8::192.168.1.1 or 
  2001:db8::192:168:1:1)</pre> <p>A thorough discussion of these address patterns can be found in: &lt;http://tools.ietf.org/html/draft-ietf-opsec-ipv6-host-scanning&gt;.</p>
<p><b>HOST TRACKING</b></p>
<p><b>scan6</b> can be employed to track IPv6 nodes across networks. Since IPv6 StateLess Address Auto-Configuration (SLAAC) typically results in globally-unique Interface Identifiers (IIDs) that are constant across networks, such identifiers can be leveraged to track nodes across a range of &quot;known&quot; networks, by periodically probing the IPv6 address composed of the IPv6 prefix of the target network, and the (known) Interface ID of the target node.</p>
<p>For host-tracking purposes, the target networks can be specified with the '-d' and/or '-m' options, while the target Interface IDs can be specified with the '-w' and/or the '-W' options (see the documentation of each option for further information).</p>
<p>Since for tracking purposes one will continually track the user across networks, the '-l' option will typically be set. Additionally, the '-z' option may be used to specify the number of seconds to sleep between iterations (i.e. each round of probes send to the specified targets). The value specified by the '-z' option represents a trade-off between time-liness of the tracking and bandwidth-consumption.</p>
<p>IPv6 host-tracking is discussed in detail in &lt;http://tools.ietf.org/html/draft-ietf-6man-ipv6-address-generation-privacy&gt;.</p>
 <h2>OPTIONS</h2>
<p><b>scan6</b> takes its parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>

<dl> 
<dt><b>-i </b><i>interface</i><b>, --interface </b><i>interface</i></dt> 
<dd> <p>This option specifies the network interface to be used by the <b>scan6</b> tool, and is mandatory when performing local address scans (-L option).</p>  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Source Address to be used for the Source Address of the probe packets. If a prefix is specified, the Source Address is randomly selected from that prefix.</p> <p>If this option is left unspecified, the addresses currently configured for the specified network interface card are used.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDRESS</i><b>, --dst-address </b><i>DST_ADDRESS</i></dt> 
<dd> <p>This option specifies the target address prefix/range of the address scan. An IPv6 prefix can be specified in the form 2001:db8::/64, or as 2001:db8:a-b:1-10 (where specific address ranges are specified for the two low order 16-bit words). This option must be specified for remote address scanning attacks.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --link-src-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the probe packets (currently, only Ethernet is supported). If left unspecified, the real link-layer address of the interface is used.</p> <p>Note: Some systems may discard packets when the link-layer address is forged. That is, even when the relevant function calls (and hence the scan6 tool itself) may return &quot;success&quot;, packets may be discarded and not actually sent on the specified network link. In such scenarios, the real Ethernet address should be used. This type of behaviour has been found in some Linux systems.</p>  </dd> 
<dt><b>-p </b><i>PROBE_TYPE</i><b>, --probe-type </b><i>PROBE_TYPE</i></dt> 
<dd> <p>This option specifies the probe packets to be used for address scanning. For local-network address scans, possible arguments are: &quot;echo&quot; (for ICMPv6 Echo Request), &quot;unrec&quot; (for IPv6 packets with unrecognized IPv6 options of type 10xxxxxx), and &quot;all&quot; (for using both ICMPv6 Echo Requests probes and unrecognized options of type 10xxxxxx). If left unspecified, this option defaults to &quot;all&quot;.</p> <p>For remote-network scans, this option defaults to &quot;echo&quot; (if left unspecified).</p>   </dd> 
<dt><b>-P </b><i>PAYLOAD_SIZE</i><b>, --payload-size </b><i>PAYLOAD_SIZE</i></dt> 
<dd> <p>This option specifies the payload size of the probe packet. It defaults to 0 for TCP (i.e., empty TCP segments), and to 56 for ICMPv6.</p>   </dd> 
<dt><b>-o </b><i>SRC_PORT</i><b>, --src-port </b><i>SRC_PORT</i></dt> 
<dd> <p>This option specifies the TCP/UDP Source Port. If left unspecified, the Source Port is randomized from the range 1024-65535.</p>  </dd> 
<dt><b>-a </b><i>DST_PORT</i><b>, --dst-port </b><i>DST_PORT</i></dt> 
<dd> <p>This option specifies the TCP/UDP Destination Port. If left unspecified, the Destination Port is randomized from the range 1-1024.</p>   </dd> 
<dt><b>-X </b><i>TCP_FLAGS</i><b>, --tcp-flags </b><i>TCP_FLAGS</i></dt> 
<dd> <p>This option is used to set specific the TCP flags. The flags are specified as &quot;F&quot; (FIN), &quot;S&quot; (SYN), &quot;R&quot; (RST), &quot;P&quot; (PSH), &quot;A&quot; (ACK), &quot;U&quot; (URG), &quot;X&quot; (no flags).</p> <p>If this option is left unspecified, the ACK bit is set on all probe packets.</p>  </dd> 
<dt><b>-P </b><i>ADDR_TYPE</i><b>, --print-type </b><i>ADDR_TYPE</i></dt> 
<dd> <p>This option specifies the address types to be printed/informed by the <b>scan6</b> tool. The possible arguments are: &quot;local&quot; (link-local addresses), &quot;global&quot; (global addresses), and &quot;all&quot; (print both link-local and global-addresses). If left unspecified, this option defaults to &quot;all&quot; (print both link-local and global-addresses).</p>  </dd> 
<dt><b>-q</b>, <b>--print-unique</b></dt> 
<dd> <p>This option specifies that for each address scope (local and/or global) only one IPv6 address per Ethernet address should be printed. This option can be useful when interest is in identifying unique systems (e.g. for counting the number of systems connected to the local network), rather than the number of configured addresses on the local network.</p> <p>Note: In the case of systems that implement &quot;Privacy Extensions for SLAAC&quot; (IETF RFC 4941), more than one global unicast address will typically be found by the scan6 tool.</p>  </dd> 
<dt><b>-e</b>, <b>--print-link-addr</b></dt> 
<dd> <p>This option specifies that the link-layer addresses should be printed along with the IPv6 addresses, with the format &quot;IPV6ADDRESS @ LINKADDRESS&quot;.</p>  </dd> 
<dt><b>-t</b>, <b>--print-timestamp</b></dt> 
<dd> <p>This option specifies that a timestamp should be printed after the IPv6 address of each alive node.</p>  </dd> 
<dt><b>-x </b><i>NO_RETRANS</i><b>, --retrans </b><i>NO_RETRANS</i></dt> 
<dd> <p>This option specifies the number of times probe packets should be retransmitted when no response is received. Note: If left unspecified, the number of retransmission defaults to 0 (i.e., no retransmissions).</p> <p>Note: this option might be useful when packets must traverse unreliable and/or congested network links.</p>  </dd> 
<dt><b>-o </b><i>TIMEOUT</i><b>, --timeout </b><i>TIMEOUT</i></dt> 
<dd> <p>This option specifies the amount of time that the tool should wait for responses to probe packets. If left unspecified, the timeout value defaults to 1 second.</p> <p>Note: this option might be useful when scanning hosts on long-delay links.</p>  </dd> 
<dt><b>-L</b>, <b>--local</b></dt> 
<dd> <p>This option specifies that host scanning should be performed on the local subnet. The type of probe packets to be used can be specified with the &quot;-p&quot; option.</p>  </dd> 
<dt><b>-R</b>, <b>--rand-link-src-addr</b></dt> 
<dd> <p>This option specifies that the Ethernet Source Address should be randomized.</p>  </dd> 
<dt><b>-V </b><i>VM_TYPE</i><b>, --tgt-virtual-machines </b><i>VM_TYPE</i></dt> 
<dd> <p>This option specifies that the target is virtual machines. Possible options are: 'vbox' (VirtualBox), 'vmware' (vmware), and 'all' (both VirtualBox and vmware). When this option is specified, scan6 can narrow dow the search space by targeting only those IEEE OUIs employed by the aforementioned virtualization software. Note: For vmware, the search space can be further reduced if the '--ipv4-host' option is specified.</p>  </dd> 
<dt><b>-b</b>, <b>--tgt-low-byte</b></dt> 
<dd> <p>This option specifies that the target is IPv6 nodes employing &quot;low-byte&quot; addresses. Low byte addresses are generated by concatenating the IPv6 prefix specified by the &quot;-d&quot; option with an Interface I-D of the form &quot;0:0:0-100:0-1500&quot;.</p>  </dd> 
<dt><b>-B </b><i>IPV4_ENCODING</i><b>, --tgt-ipv4 </b><i>IPV4_ENCODING</i></dt> 
<dd> <p>This option specifies that the target is IPv6 addresses that embed an IPv4 address. Possible encondings are &quot;ipv4-32&quot; (where the IPv4 address is embedded in the low-order 32 bits of the IPv6 address), &quot;ipv4-64&quot; (where the IPv4 address is embedded in the low-order 64 bits of the IPv6 address), and &quot;ipv4-all&quot; (which is equivalent to setting both the &quot;ipv4-32&quot; and &quot;ipv4-64&quot; encodings). When this option is set, a prefix should be specified with the '--ipv4-host' option, such that the search space is reduced.</p> <p>Note: When an IPv4 address is encoded in 64 bits, each byte of the IPv4 address is firstly converted to a number that has the same representation in hexadecimal (e.g., 100 would be converted to 256, since the hexadecimal representation of 256 is 0x100) before that byte is embedded in a 16-bit word. For example, the IPv4 address 192.168.0.1 would result, when combined with the prefix 2001:db8::/32 in the IPv6 address 2001:db8::192:168:0:1 (note that while each byte of the original IPv4 address has the same representation within the IPv6 address, each value now stands for an hexadecimal number).</p>  </dd> 
<dt><b>-g</b>, <b>--tgt-port</b></dt> 
<dd> <p>This option specifies that the target is IPv6 addresses that embed service ports (such as 2001:db8::25, 2001:db8::80, etc.). When this option is set addresses containing these ports will be probed:</p>  </dd>
</dl> <pre>         21 (ftp)
         22 (ssh)
         23 (telnet)
         25 (smtp)
         49 (tacacs)
         53 (dns)
         80 (www)
        110 (pop3)
        123 (ntp)
        179 (bgp)
        220 (imap3)
        389 (ldap)
        443 (https)
        547 (dhcpv6-server)
        993 (imaps)
        995 (pop3s)
       1194 (openvpn)
       3306 (mysql)
       5060 (sip)
       5061 (sip-tls)
       5432 (postgresql)
       6446 (mysql-proxy)
       8080 (http-alt)
</pre><p><br/> Note: The target IPv6 addresses are generated by concatenating
<br/> the service port to an IPv6 prefix/range specified by means of
<br/> the &quot;-d&quot; option. For each service port, four target address
<br/> ranges will be generated:</p><p> <br/> * PREFIX::0-5:HEX_PORT, <br/> * PREFIX::HEX_PORT:0-5, <br/> * PREFIX::0-5:DEC_PORT, and, <br/> * PREFIX::DEC_PORT:0-5</p>
<p> <br/> That is, IPv6 address ranges will be generated with both the <br/> service port in hexadecimal notation, and the service port in <br/> decimal notation, since both types of addresses have been found <br/> in the wild.</p>

<dl> 
<dt><b>-k </b><i>IEEE_OUI</i><b>, --tgt-ieee-oui </b><i>IEEE_OUI</i></dt> 
<dd> <p>This option is used to specify an IEEE OUI, such that the target of the scan is SLAAC addresses that employ the aforementioned IEEE OUI.</p>  </dd> 
<dt><b>-K </b><i>VENDOR</i><b>, --tgt-vendor </b><i>VENDOR</i></dt> 
<dd> <p>This option allows the user to specify a vendor name. scan6 will look-up all the correspoinding IEEE OUIs for such vendor, and then scan for SLAAC addresses that employ the aforementioned IEEE OUIs.</p>  </dd> 
<dt><b>-m </b><i>PREFIXES_FILE</i><b>, --prefixes-file </b><i>PREFIXES_FILE</i></dt> 
<dd> <p>This option specifies the name of a file containing a list of IPv6 addresses and/or IPv6 prefixes, one per line, in the same format as that used with the '-d' option. Note: The file can contain comments if they are preceded with the numeral sign ('#'), as in:</p> <p> <br/> IPv6_address/len # comment <br/> # comment <br/> IPv6_address</p>  </dd> 
<dt><b>-w </b><i>IIDS_FILE</i><b>, --tgt-iids-file </b><i>IIDS_FILE</i></dt> 
<dd> <p>This option specifies the name of a file containing one IPv6 address per line. The Interface ID of each of those IPv6 addresses will be employed, together with the network prefix specified with the '-d' option, to construct the IPv6 addresses to be probed. Since auto-configured addresses typically employ Interface IDs that are constant across networks, this option can leverage known IIDs to track such nodes across networks. Please see &lt;http://tools.ietf.org/html/draft-ietf-6man-ipv6-address-generation-privacy&gt; for further details. Note: The file can contain comments if they are preceded with the numeral sign ('#'), as in:</p> <p> <br/> IPv6_address # comment</p>  </dd> 
<dt><b>-W </b><i>IID</i><b>, --tgt-iid </b><i>IID</i></dt> 
<dd> <p>This option specifies an IPv6 Interface Identifier (IID), with the same syntax as that of an IPv6 address (only the lowest-order 64 bits of the address will be employed). The specified Interface ID will be employed, together with the any network prefixes specified with the '-d' option (or with the '-m' option), to construct the IPv6 addresses to be probed. Since auto-configured addresses typically employ Interface IDs that are constant across networks, this option can leverage known IIDs to track such nodes across networks. Please see &lt;http://tools.ietf.org/html/draft-ietf-6man-ipv6-address-generation-privacy&gt; for further details. Note: The file can contain comments if they are preceded with the numeral sign ('#'), as in:</p> <p> <br/> IPv6_address # comment</p>  </dd> 
<dt><b>-T</b>, <b>--sort-ouis</b></dt> 
<dd> <p>This option, when used in conjunction with the &quot;--tgt-vendor&quot; option, tells the scan6 tool to &quot;sort&quot; the IEEE OUIs corresponding to a vendor. Namely, OUIs are employed in descending order, with the largest OUI used last (together with the smallest OUI). The rationale for this option is that when a vendor has been assigned multiple OUIs, chances are that the smaller (and &quot;oldest&quot;) OUI was used for devices that have already been put &quot;out of service&quot;, while the largest (and &quot;newest&quot;) OUI has probably not yet been used for deployed devices.</p>  </dd> 
<dt><b>-Q </b><i>PREFIX/LEN</i><b>, --ipv4-host </b><i>PREFIX/LEN</i></dt> 
<dd> <p>This option allows the user to specify an IPv4 prefix. The aforementioned prefix is employed with the &quot;--tgt-virtual-machines&quot; and/or &quot;--tgc-ipv4-embeded&quot; options to reduce the search space.</p>  </dd> 
<dt><b>-I </b><i>INC_SIZE</i><b>, --inc-size </b><i>INC_SIZE</i></dt> 
<dd> <p>This option is used to specify the increment size for the lowest-order 16-bit word of an IPv6 address when an IPv6 address range is to be scanned. This option is particularly useful if the target network is assumed to contain a large number of nodes with consecutive addresses (maybe because the target network employs DHCPv6, or because the target network contains a large number of devices from the same manufacturer, thus employing consecutive MAC/SLAAC addresses). The increment size should be that of the assumed size of the &quot;cluster&quot; of nodes.</p>  </dd> 
<dt><b>-r </b><i>RATE</i><b>, --rate-limit </b><i>RATE</i></dt> 
<dd> <p>This option specifies the rate limit to use when performing a remote address scan. &quot;RATE&quot; should be specified as &quot;Xbps&quot; or &quot;Xpps&quot; (with &quot;X&quot; being an unsigned integer), for rate-limits in bits per second or packets per second, respectively.</p> <p>In general, the address scan should be rate-limited to about 80% (eighty percent) of the upstram bandwidth, such that probe packets are not lost as a result of network congestion.</p> <p>Note: If left unspecified, the scan6 will rate-limit the probe packets to 1000 packets per second (pps).</p>  </dd> 
<dt><b>-l</b>, <b>--loop</b></dt> 
<dd> <p>This option specifies that the tool should periodically loop through the specified targets. It is mostly useful to e.g. when a node disconnects from the network, or for host-tracking purposes.</p>  </dd> 
<dt><b>-z </b><i>SECONDS</i><b>, --sleep </b><i>SECONDS</i></dt> 
<dd> <p>This option specifies the amount of time (in seconds) that the tool should sleep in-between iterations over the specified targets. It is only meaningful when the '-l' option is set.</p>  </dd> 
<dt><b>-c </b><i>CONFIG_FILE</i><b>, --config-file </b><i>CONFIG_FILE</i></dt> 
<dd> <p>This option is used to specify an alternative configuration file. If left unspecified, the tool will employ '/etc/ipv6toolkit.conf'.</p>  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option selects the &quot;verbosity&quot; of the tool. If this option is left unspecified, only minimum information is printed. If this option is set once, additional information is printed (e.g., the tool indicates which addresses are &quot;link-local&quot; and which addresses are &quot;global&quot;). If this option is set twice, detailed information will be printed in the case the tool finds any problems when performing host scanning.</p>  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>scan6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>scan6</b> tool.</p>
<p><b>Example #1</b></p>
<p># scan6 -i eth0 -L -e -v</p>
<p>Perform host scanning on the local network (&quot;-L&quot; option) using interface &quot;eth0&quot; (&quot;-i&quot; option). Use both ICMPv6 echo requests and unrecognized IPv6 options of type 10xxxxxx (default). Print link-link layer addresses along with IPv6 addresses (&quot;-e&quot; option). Be verbose (&quot;-v&quot; option).</p>

<p><b>Example #2</b></p>
<p># scan6 -d 2001:db8::/64 --tgt-virtual-machines all --ipv4-host 10.10.10.0/24</p>
<p>Scan for virtual machines (both VirtualBox and vmware) in the prefix 2001:db8::/64. The additional information about the IPv4 prefix employed by the host system is leveraged to reduce the search space.</p>
<p><b>Example #3</b></p>
<p># scan6 -d 2001:db8::/64 --tgt-ipv4-embedded ipv4-32 --ipv4-host 10.10.10.0/24</p>
<p>Scan for IPv6 addresses of the network 2001:db8::/64 that embed the IPv4 prefix 10.10.10.0/24 (with the 32-bit encoding).</p>
<p><b>Example #4</b></p>
<p># scan6 -d 2001:db8:0-500:0-1000</p>
<p>Scan for IPv6 addresses of the network 2001:db8::/64, varying the two lowest order 16-bit words of the addresses in the range 0-500 and 0-1000, respectively.</p>
<p><b>Example #5</b></p>
<p># scan6 -d fc00::/64 --tgt-vendor 'Dell Inc' -p tcp</p>
<p>Scan for network devices manufactured by 'Dell Inc' in the target prefix fc00::/64. The tool will employ TCP segments as the probe packets (rather than the default ICMPv6 echo requests).</p>
<p><b>Example #6</b></p>
<p># scan6 -i eth0 -L -S 66:55:44:33:22:11 -p unrec -P global -v</p>
<p>Use the &quot;eth0&quot; interface (&quot;-i&quot; option) to perform host-scanning on the local network (&quot;-L&quot; option). The Ethernet Source Address is set to &quot;66:55:44:33:22:11&quot; (&quot;-S&quot; option). The probe packets will be IPv6 packets with unrecognized options of type 10xxxxxx (&quot;-p&quot; option). The tool will only print IPv6 global addresses (&quot;-P&quot; option). The tool will be verbose.</p>
<p><b>Example #7</b></p>
<p># scan6 -d 2001:db8::/64 -w KNOWN_IIDS</p>
<p>Perform an address scan of a set of known hosts listed in the file KNOWN_IIDS, at remote network 2001:db8::/64. The target addresses are obtaining by concatenating the network prefix 2001:db8::/64 with the interface IDs of each of the addresses fund in the file KNOWN_IIDS.</p>
<p><b>Example #8</b></p>
<p># scan6 -i eth0 -L -P global --print-unique -e</p>
<p>Use the &quot;eth0&quot; interface (&quot;-i&quot; option) to perform host-scanning on the local network (&quot;-L&quot; option). Print only global unicast addresses (&quot;-P&quot; option), and at most one IPv6 address per Ethernet address (&quot;--print-unique&quot; option). Ethernet addresses will be printed along with the corresponiding IPv6 address (&quot;-e&quot; option).</p>
<p><b>Example #9</b></p>
<p># scan6 -m knownprefixes.txt -w knowniids.txt -l -z 60 -t -v</p>
<p>Build the list of targets from the IPv6 prefixes contained in the file 'knownprefixes.txt' and the Interface IDs (IIDs) contained in the file 'knowniids.txt'. Poll the targets periodically (&quot;-l&quot; option), and sleep 60 seconds after each iteration (&quot;-z&quot; option). Print a timestamp along the IPv6 address of each alive node (&quot;-t&quot; option). Be verbose (&quot;-v&quot; option).</p>

 <h2>SEE ALSO</h2>
<p><b>ipv6toolkit.conf</b>(5)</p>
<p>draft-ietf-opsec-ipv6-host-scanning (available at: <i>&lt;http://tools.ietf.org/html/draft-ietf-opsec-ipv6-host-scanning&gt;</i>) for a discussion of the IPv6 host-tracking technique implemented by <b>scan6</b> , and a proposal on how to mitigate such attacks.</p>
<p>RFC 7217 (available at: <i>&lt;http://www.rfc-editor.org/rfc/rfc7217.txt&gt;</i>) for a discussion of the potential Denial of Service (DoS) when scanning remote networks. &gt; ) for a discussion of the scanning techniques implemented by <b>scan6</b> , and a discussion of a number of aspects that should be taken into account when performing address scanning of remote networks.</p>
<p>RFC 6583 (available at <i>&lt;http://www.rfc-editor.org/rfc/rfc6583.txt&gt;</i>) for a discussion of the potential Denial of Service (DoS) when scanning remote networks.</p>
 <h2>AUTHOR</h2>
<p>The <b>scan6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
