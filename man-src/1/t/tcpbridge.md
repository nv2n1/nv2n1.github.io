---
title: "tcpbridge(1)"
name: "tcpbridge"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpbridge/"
description: "tcpbridge – Bridge network traffic across two interfaces"
---

<p><b>tcpbridge</b> - Bridge network traffic across two interfaces</p> <h2>SYNOPSIS</h2>
<p>tcpbridge [-flags] [-flag [value]] [--option-name[[=| ]value]]</p><p>All arguments must be options.</p><p>tcpbridge is a tool for selectively bridging network traffic across two interfaces and optionally modifying the packets in between</p><h2>DESCRIPTION</h2>
<p>The basic operation of tcpbridge is to be a network bridge between two subnets. All packets received on one interface are sent via the other.</p>
<p>Optionally, packets can be edited in a variety of ways according to your needs.</p>
<p>For more details, please see the Tcpreplay Manual at: http://tcpreplay.appneta.com</p> <h2>OPTIONS</h2> <h3></h3>
<dl> 
<dt><b>-r</b> <i>string</i>, <b>--portmap</b>=<i>string</i></dt> 
<dd>Rewrite TCP/UDP ports. This option may appear up to 9999 times. <p>Specify a list of comma delimited port mappings consisting of colon delimited port number pairs. Each colon delimited port pair consists of the port to match followed by the port number to rewrite.</p> <p>Examples:</p> <pre>    --portmap=80:8000 --portmap=8080:80    # 80-&gt;8000 and 8080-&gt;80
    --portmap=8000,8080,88888:80           # 3 different ports become 80
    --portmap=8000-8999:80                 # ports 8000 to 8999 become 80</pre> </dd> 
<dt><b>-s</b> <i>number</i>, <b>--seed</b>=<i>number</i></dt> 
<dd>Randomize src/dst IPv4/v6 addresses w/ given seed. This option may appear up to 1 times. This option must not appear in combination with any of the following options: fuzz-seed. This option takes an integer number as its argument. <p>Causes the source and destination IPv4/v6 addresses to be pseudo randomized but still maintain client/server relationships. Since the randomization is deterministic based on the seed, you can reuse the same seed value to recreate the traffic.</p> </dd> 
<dt><b>-N</b> <i>string</i>, <b>--pnat</b>=<i>string</i></dt> 
<dd>Rewrite IPv4/v6 addresses using pseudo-NAT. This option may appear up to 2 times. This option must not appear in combination with any of the following options: srcipmap. <p>Takes a comma delimited series of colon delimited CIDR netblock pairs. Each netblock pair is evaluated in order against the IP addresses. If the IP address in the packet matches the first netblock, it is rewritten using the second netblock as a mask against the high order bits.</p> <p>IPv4 Example:</p> <pre>    --pnat=192.168.0.0/16:10.77.0.0/16,172.16.0.0/12:10.1.0.0/24</pre> IPv6 Example: <pre>    --pnat=[2001:db8::/32]:[dead::/16],[2001:db8::/32]:[::ffff:0:0/96]</pre> </dd> 
<dt><b>-S</b> <i>string</i>, <b>--srcipmap</b>=<i>string</i></dt> 
<dd>Rewrite source IPv4/v6 addresses using pseudo-NAT. This option may appear up to 1 times. This option must not appear in combination with any of the following options: pnat. <p>Works just like the --pnat option, but only affects the source IP addresses in the IPv4/v6 header.</p> </dd> 
<dt><b>-D</b> <i>string</i>, <b>--dstipmap</b>=<i>string</i></dt> 
<dd>Rewrite destination IPv4/v6 addresses using pseudo-NAT. This option may appear up to 1 times. This option must not appear in combination with any of the following options: pnat. <p>Works just like the --pnat option, but only affects the destination IP addresses in the IPv4/v6 header.</p> </dd> 
<dt><b>-e</b> <i>string</i>, <b>--endpoints</b>=<i>string</i></dt> 
<dd>Rewrite IP addresses to be between two endpoints. This option may appear up to 1 times. This option must appear in combination with the following options: cachefile. <p>Takes a pair of colon delimited IPv4/v6 addresses which will be used to rewrite all traffic to appear to be between the two IP addresses.</p> <p>IPv4 Example:</p> <pre>    --endpoints=172.16.0.1:172.16.0.2</pre> IPv6 Example: <pre>    --endpoints=[2001:db8::dead:beef]:[::ffff:0:0:ac:f:0:2]</pre> </dd> 
<dt><b>--tcp-sequence</b>=<i>number</i></dt> 
<dd>Change TCP Sequence (and ACK) numbers /w given seed. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> 0 <p>Change all TCP sequence numbers, and related sequence-acknowledgement numbers. They will be shifted by a random amount based on the provided seed.</p> </dd> 
<dt><b>-b</b>, <b>--skipbroadcast</b></dt> 
<dd>Skip rewriting broadcast/multicast IPv4/v6 addresses. <p>By default --seed, --pnat and --endpoints will rewrite broadcast and multicast IPv4/v6 and MAC addresses.	Setting this flag will keep broadcast/multicast IPv4/v6 and MAC addresses from being rewritten.</p> </dd> 
<dt><b>-C</b>, <b>--fixcsum</b></dt> 
<dd>Force recalculation of IPv4/TCP/UDP header checksums. <p>Causes each IPv4/v6 packet to have their checksums recalculated and fixed. Automatically enabled for packets modified with <b>--seed</b>, <b>--pnat</b>, <b>--endpoints</b> or <b>--fixlen</b>.</p> </dd> 
<dt><b>--fixhdrlen</b></dt> 
<dd>Alter IP/TCP header len to match packet length. <p>By default, tcpreplay will send packets with the original packet length, However, you may want the packet length revised to minimum packet size. Using this option, tcpreplay will rewrite (fix) the packet length, and recalculate checksums when packet length changes. Caution: undesired packet changes may occur when this option is specified.</p> </dd> 
<dt><b>-m</b> <i>number</i>, <b>--mtu</b>=<i>number</i></dt> 
<dd>Override default MTU length (1500 bytes). This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  1 through MAX_SNAPLEN</pre> <p>Override the default 1500 byte MTU size for determining the maximum padding length (--fixlen=pad) or when truncating (--mtu-trunc).</p> </dd> 
<dt><b>--mtu-trunc</b></dt> 
<dd>Truncate packets larger then specified MTU. This option may appear up to 1 times. <p>Similar to --fixlen, this option will truncate data in packets from Layer 3 and above to be no larger then the MTU.</p> </dd> 
<dt><b>-E</b>, <b>--efcs</b></dt> 
<dd>Remove Ethernet checksums (FCS) from end of frames. <p>Note, this option is pretty dangerous! We do not actually check to see if a FCS actually exists in the frame, we just blindly delete the last 4 bytes. Hence, you should only use this if you know know that your OS provides the FCS when reading raw packets.</p> </dd> 
<dt><b>--ttl</b>=<i>string</i></dt> 
<dd>Modify the IPv4/v6 TTL/Hop Limit. <p>Allows you to modify the TTL/Hop Limit of all the IPv4/v6 packets. Specify a number to hard-code the value or +/-value to increase or decrease by the value provided (limited to 1-255).</p> <p>Examples:</p> <pre>    --ttl=10
    --ttl=+7
    --ttl=-64</pre> </dd> 
<dt><b>--tos</b>=<i>number</i></dt> 
<dd>Set the IPv4 TOS/DiffServ/ECN byte. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 255</pre> <p>Allows you to override the TOS (also known as DiffServ/ECN) value in IPv4.</p> </dd> 
<dt><b>--tclass</b>=<i>number</i></dt> 
<dd>Set the IPv6 Traffic Class byte. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 255</pre> <p>Allows you to override the IPv6 Traffic Class field.</p> </dd> 
<dt><b>--flowlabel</b>=<i>number</i></dt> 
<dd>Set the IPv6 Flow Label. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 1048575</pre> <p>Allows you to override the 20bit IPv6 Flow Label field. Has no effect on IPv4 packets.</p> </dd> 
<dt><b>-F</b> <i>string</i>, <b>--fixlen</b>=<i>string</i></dt> 
<dd>Pad or truncate packet data to match header length. This option may appear up to 1 times. <p>Packets may be truncated during capture if the snaplen is smaller then the packet. This option allows you to modify the packet to pad the packet back out to the size stored in the IPv4/v6 header or rewrite the IP header total length to reflect the stored packet length.</p> <p><b>pad</b> Truncated packets will be padded out so that the packet length matches the IPv4 total length</p> <p><b>trunc</b> Truncated packets will have their IPv4 total length field rewritten to match the actual packet length</p> <p><b>del</b> Delete the packet</p> </dd> 
<dt><b>--fuzz-seed</b>=<i>number</i></dt> 
<dd>Fuzz 1 in X packets. Edit bytes, length, or emulate packet drop. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0 <p>This fuzzing was designed as to test layer 7 protocols such as voip protocols. It modifies randomly 1 out of X packets (where X = <b>--fuzz-factor</b>) in order for stateful protocols to cover more of their code. The random fuzzing actions focus on data start and end because it often is the part of the data application protocols base their decisions on.</p> <p>Possible fuzzing actions list: <br/> * drop packet <br/> * reduce packet size <br/> * edit packet Bytes: <br/> * Not all Bytes have the same probability of appearance in real life. <br/> Replace with 0x00, 0xFF, or a random byte with equal likelihood. <br/> * Not all Bytes have the same significance in a packet. <br/> Replace the start, the end, or the middle of the packet with equal likelihood. <br/> * do nothing (7 out of 8 packets)</p> </dd> 
<dt><b>--fuzz-factor</b>=<i>number</i></dt> 
<dd>Set the Fuzz 1 in X packet ratio (default 1 in 8 packets). This option must appear in combination with the following options: fuzz-seed. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> 8 <p>Sets the ratio of for <b>--fuzz-seed</b> option. By default this value is 8, which means 1 in 8 packets are modified by fuzzing. Note that this ratio is based on the random number generated by the supplied fuzz seed. Therefore by default you cannot expect that exactly every eighth packet will be modified.</p> </dd> 
<dt><b>--skipl2broadcast</b></dt> 
<dd>Skip rewriting broadcast/multicast Layer 2 addresses. <p>By default, editing Layer 2 addresses will rewrite broadcast and multicast MAC addresses.	Setting this flag will keep broadcast/multicast MAC addresses from being rewritten.</p> </dd> 
<dt><b>--dlt</b>=<i>string</i></dt> 
<dd>Override output DLT encapsulation. This option may appear up to 1 times. <p>By default, no DLT (data link type) conversion will be made. To change the DLT type of the output pcap, select one of the following values:</p> <p><b>enet</b> Ethernet aka DLT_EN10MB</p> <p><b>hdlc</b> Cisco HDLC aka DLT_C_HDLC</p> <p><b>jnpr_eth</b> Juniper Ethernet DLT_C_JNPR_ETHER</p> <p><b>pppserial</b> PPP Serial aka DLT_PPP_SERIAL</p> <p><b>user</b> User specified Layer 2 header and DLT type</p> </dd> 
<dt><b>--enet-dmac</b>=<i>string</i></dt> 
<dd>Override destination ethernet MAC addresses. This option may appear up to 1 times. <p>Takes a pair of comma deliminated ethernet MAC addresses which will replace the destination MAC address of outbound packets. The first MAC address will be used for the server to client traffic and the optional second MAC address will be used for the client to server traffic.</p> <p>Example:</p> <pre>    --enet-dmac=00:12:13:14:15:16,00:22:33:44:55:66</pre> </dd> 
<dt><b>--enet-smac</b>=<i>string</i></dt> 
<dd>Override source ethernet MAC addresses. This option may appear up to 1 times. <p>Takes a pair of comma deliminated ethernet MAC addresses which will replace the source MAC address of outbound packets. The first MAC address will be used for the server to client traffic and the optional second MAC address will be used for the client to server traffic.</p> <p>Example:</p> <pre>    --enet-smac=00:12:13:14:15:16,00:22:33:44:55:66</pre> </dd> 
<dt><b>--enet-subsmac</b>=<i>string</i></dt> 
<dd>Substitute MAC addresses. This option may appear up to 9999 times. <p>Allows you to rewrite ethernet MAC addresses of packets. It takes comma delimited pair or MACs address and rewrites all occurrences of the first MAC with the value of the second MAC. Example:</p> <pre>    --enet-subsmac=00:12:13:14:15:16,00:22:33:44:55:66</pre> </dd> 
<dt><b>--enet-mac-seed</b>=<i>number</i></dt> 
<dd>Randomize MAC addresses. This option may appear up to 1 times. This option must not appear in combination with any of the following options: enet-smac, enet-dmac, enet-subsmac. This option takes an integer number as its argument. <p>Allows you to randomize ethernet MAC addresses of packets, mostly like what <b>--seed</b> option does for IPv4/IPv6 addresses.</p> </dd> 
<dt><b>--enet-mac-seed-keep-bytes</b>=<i>number</i></dt> 
<dd>Randomize MAC addresses. This option may appear up to 1 times. This option must appear in combination with the following options: enet-mac-seed. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  1 through 6</pre> <p>Keep some bytes untouched when usinging <b>--enet-mac-seed</b> option.</p> </dd> 
<dt><b>--enet-vlan</b>=<i>string</i></dt> 
<dd>Specify ethernet 802.1q VLAN tag mode. This option may appear up to 1 times. <p>Allows you to rewrite ethernet frames to add a 802.1q header to standard 802.3 ethernet headers or remove the 802.1q VLAN tag information.</p> <p><b>add</b> Adds an 802.1q VLAN header to the existing 802.3 ethernet header. If a VLAN header already exists, a new VLAN header is added outside of the existing header.</p> <p>Note that you will be allowed to run this option multiple times to create more than 2 VLAN headers, however those packets will be valid. At most you should have 2 X 802.1q VLAN tags, or outer an 802.1ad and an inner 802.1q VLAN tag.</p> <p><b>del</b> Rewrites the existing 802.1q VLAN header as an 802.3 ethernet header</p> </dd> 
<dt><b>--enet-vlan-tag</b>=<i>number</i></dt> 
<dd>Specify the new ethernet 802.1q VLAN tag value. This option may appear up to 1 times. This option must appear in combination with the following options: enet-vlan. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 4095</pre> <p>Mandatory when <b>--enet-vlan=add</b> is used on packets that are not already VLAN tagged.</p> </dd> 
<dt><b>--enet-vlan-cfi</b>=<i>number</i></dt> 
<dd>Specify the ethernet 802.1q VLAN CFI value. This option may appear up to 1 times. This option must appear in combination with the following options: enet-vlan. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 1</pre> <p>When omitted, the CFI bit of an existing VLAN header is preserved; a newly added tag on a previously untagged packet defaults to 0 (a one-time notice is printed).</p> </dd> 
<dt><b>--enet-vlan-pri</b>=<i>number</i></dt> 
<dd>Specify the ethernet 802.1q VLAN priority. This option may appear up to 1 times. This option must appear in combination with the following options: enet-vlan. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 7</pre> <p>When omitted, the priority of an existing VLAN header is preserved; a newly added tag on a previously untagged packet defaults to 0 (a one-time notice is printed).</p> </dd> 
<dt><b>--enet-vlan-proto</b>=<i>string</i></dt> 
<dd>Specify VLAN tag protocol 802.1q or 802.1ad. This option may appear up to 1 times. <p>Allows you to specify the protocol of the added VLAN tags.</p> <p><b>802.1q</b> Specifies that 802.1q VLAN headers are to be added. This is the default.</p> <p><b>802.1ad</b> Specifies that 802.1ad Q-in-Q VLAN headers are to be added. To make valid packets, input packets must already have 802.1q VLAN headers.</p> </dd> 
<dt><b>--hdlc-control</b>=<i>number</i></dt> 
<dd>Specify HDLC control value. This option may appear up to 1 times. This option takes an integer number as its argument. <p>The Cisco HDLC header has a 1 byte &quot;control&quot; field. Apparently this should always be 0, but if you can use any 1 byte value.</p> </dd> 
<dt><b>--hdlc-address</b>=<i>number</i></dt> 
<dd>Specify HDLC address. This option may appear up to 1 times. This option takes an integer number as its argument. <p>The Cisco HDLC header has a 1 byte &quot;address&quot; field which has two valid values:</p> <p><b>0x0F</b> Unicast</p> <p><b>0xBF</b> Broadcast <br/> You can however specify any single byte value.</p> </dd> 
<dt><b>--user-dlt</b>=<i>number</i></dt> 
<dd>Set output file DLT type. This option may appear up to 1 times. This option takes an integer number as its argument. <p>Set the DLT value of the output pcap file.</p> </dd> 
<dt><b>--user-dlink</b>=<i>string</i></dt> 
<dd>Rewrite Data-Link layer with user specified data. This option may appear up to 2 times. <p>Provide a series of comma deliminated hex values which will be used to rewrite or create the Layer 2 header of the packets. The first instance of this argument will rewrite both server and client traffic, but if this argument is specified a second time, it will be used for the client traffic.</p> <p>Example:</p> <pre>    --user-dlink=01,02,03,04,05,06,00,1A,2B,3C,4D,5E,6F,08,00</pre> </dd> 
<dt><b>-d</b> <i>number</i>, <b>--dbug</b>=<i>number</i></dt> 
<dd>Enable debugging output. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  0 through 5</pre> The default <i>number</i> for this option is: <br/> 0 <p>If configured with --enable-debug, then you can specify a verbosity level for debugging output. Higher numbers increase verbosity.</p> </dd> 
<dt><b>-i</b> <i>string</i>, <b>--intf1</b>=<i>string</i></dt> 
<dd>Primary interface (listen in uni-directional mode). This option may appear up to 1 times.  </dd> 
<dt><b>-I</b> <i>string</i>, <b>--intf2</b>=<i>string</i></dt> 
<dd>Secondary interface (send in uni-directional mode). This option may appear up to 1 times.  </dd> 
<dt><b>-u</b>, <b>--unidir</b></dt> 
<dd>Send and receive in only one direction. This option may appear up to 1 times. <p>Normally, tcpbridge will send and receive traffic in both directions (bi-directionally). However, if you choose this option, traffic will be sent uni-directionally.</p> </dd> 
<dt><b>--listnics</b></dt> 
<dd>List available network interfaces and exit.  </dd> 
<dt><b>-L</b> <i>number</i>, <b>--limit</b>=<i>number</i></dt> 
<dd>Limit the number of packets to send. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> -1 <p>By default, tcpbridge will send packets forever or until Ctrl-C. Alternatively, you can specify a maximum number of packets to send.</p> </dd> 
<dt><b>-M</b> <i>string</i>, <b>--mac</b>=<i>string</i></dt> 
<dd>MAC addresses of local NIC's. This option may appear up to 2 times. <p>tcpbridge does not support detecting the MAC addresses of the local network interfaces under Windows. Please specify both MAC addresses of the interfaces used in the bridge: -M &lt;intf1 mac&gt; -M &lt;intf2 mac&gt;</p> </dd> 
<dt><b>-x</b> <i>string</i>, <b>--include</b>=<i>string</i></dt> 
<dd>Include only packets matching rule. This option may appear up to 1 times. This option must not appear in combination with any of the following options: exclude. <p>Override default of sending all packets stored in the capture file and only send packets which match the provided rule. Rules can be one of:</p>  <p><i>S:&lt;CIDR1&gt;,...</i> - Source IP must match specified CIDR(s)</p> <p><i>D:&lt;CIDR1&gt;,...</i> - Destination IP must match specified CIDR(s)</p> <p><i>B:&lt;CIDR1&gt;,...</i> - Both source and destination IP must match specified CIDR(s)</p> <p><i>E:&lt;CIDR1&gt;,...</i> - Either IP must match specified CIDR(s)</p> <p><i>P:&lt;LIST&gt;</i> - Must be one of the listed packets where the list corresponds to the packet number in the capture file.</p> <pre>    --include=P:1-5,9,15,72-</pre> would send packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file <p><i>F:'&lt;bpf&gt;'</i> - BPF filter. See the <i><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</i> man page for syntax.</p> </dd> 
<dt><b>-X</b> <i>string</i>, <b>--exclude</b>=<i>string</i></dt> 
<dd>Exclude any packet matching this rule. This option may appear up to 1 times. This option must not appear in combination with any of the following options: include. <p>Override default of sending all packets stored in the capture file and only send packets which do not match the provided rule. Rules can be one of:</p>  <p><i>S:&lt;CIDR1&gt;,...</i> - Source IP must not match specified CIDR(s)</p> <p><i>D:&lt;CIDR1&gt;,...</i> - Destination IP must not match specified CIDR(s)</p> <p><i>B:&lt;CIDR1&gt;,...</i> - Both source and destination IP must not match specified CIDR(s)</p> <p><i>E:&lt;CIDR1&gt;,...</i> - Either IP must not match specified CIDR(s)</p> <p><i>P:&lt;LIST&gt;</i> - Must not be one of the listed packets where the list corresponds to the packet number in the capture file.</p> <pre>    --exclude=P:1-5,9,15,72-</pre> would drop packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>-P</b>, <b>--pid</b></dt> 
<dd>Print the PID of tcpbridge at startup.  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print decoded packets via tcpdump to STDOUT. This option may appear up to 1 times.  </dd> 
<dt><b>-A</b> <i>string</i>, <b>--decode</b>=<i>string</i></dt> 
<dd>Arguments passed to tcpdump decoder. This option may appear up to 1 times. This option must appear in combination with the following options: verbose. <p>When enabling verbose mode (<b>-v</b>) you may also specify one or more additional arguments to pass to <b>tcpdump</b> to modify the way packets are decoded. By default, -n and -l are used. Be sure to quote the arguments like: --verbose=&quot;-axxx&quot; so that they are not interpreted by tcpbridge. The following arguments are valid: <br/> [ -aAeNqRStuvxX ] <br/> [ -E spi@ipaddr algo:secret,... ] <br/> [ -s snaplen ]</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-h</b>, <b>--less-help</b></dt> 
<dd>Display less usage information and exit.  </dd> 
<dt><b>-w</b>, <b>--suppress-warnings</b></dt> 
<dd>suppress printing warning messages.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>$$/</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.tcpbridgerc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
<p>See <b>OPTION PRESETS</b> for configuration files.</p> <h2>EXIT STATUS</h2>
<p>One of the following exit values will be returned:</p>
<dl> 
<dt>0 (EXIT_SUCCESS)</dt> 
<dd>Successful program execution.</dd> 
<dt>1 (EXIT_FAILURE)</dt> 
<dd>The operation failed or the command syntax was not valid.</dd> 
<dt>66 (EX_NOINPUT)</dt> 
<dd>A specified configuration file could not be loaded.</dd> 
<dt>70 (EX_SOFTWARE)</dt> 
<dd>libopts had an internal operational error. Please report it to autogen-users@lists.sourceforge.net. Thank you.</dd>
</dl> <h2>AUTHORS</h2>
<p>Copyright 2013-2026 Fred Klassen - AppNeta Copyright 2000-2012 Aaron Turner For support please use the tcpreplay-users@lists.sourceforge.net mailing list. The latest version of this software is always available from: http://tcpreplay.appneta.com/</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2000-2026 Aaron Turner and Fred Klassen all rights reserved. This program is released under the terms of the GNU General Public License, version 3 or later.</p> <h2>BUGS</h2>
<p>Please send bug reports to: tcpreplay-users@lists.sourceforge.net</p> <h2>NOTES</h2>
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpbridge</b> option definitions.</p>
