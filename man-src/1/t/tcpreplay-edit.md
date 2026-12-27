---
title: "tcpreplay-edit(1)"
name: "tcpreplay-edit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tcpreplay-edit/"
description: "tcpreplay-edit – Replay network traffic stored in pcap files"
---

<p><b>tcpreplay-edit</b> - Replay network traffic stored in pcap files</p> <h2>SYNOPSIS</h2>
<p>tcpreplay-edit [-flags] [-flag [value]] [--option-name[[=| ]value]] &lt;pcap_file(s)&gt; | &lt;pcap_dir(s)&gt;</p><p>tcpreplay is a tool for replaying network traffic from files saved with tcpdump or other tools which write pcap(3) files.</p><h2>DESCRIPTION</h2>
<p>The basic operation of tcpreplay is to resend all packets from the input file(s) at the speed at which they were recorded, or a specified data rate, up to as fast as the hardware is capable.</p>
<p>Optionally, the traffic can be split between two interfaces, written to files, filtered and edited in various ways, providing the means to test firewalls, NIDS and other network devices.</p>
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
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>Quiet mode. <p>Print nothing except the statistics at the end of the run</p> </dd> 
<dt><b>-T</b> <i>string</i>, <b>--timer</b>=<i>string</i></dt> 
<dd>Select packet timing mode: select, ioport, gtod, nano. This option may appear up to 1 times. The default <i>string</i> for this option is: <br/> gtod <p>Allows you to select the packet timing method to use:</p> <p><i>nano</i> - Use nanosleep() API</p> <p><i>select</i> - Use select() API</p> <p><i>ioport</i> - Write to the i386 IO Port 0x80</p> <p><i>gtod [default]</i> - Use a gettimeofday() loop</p> </dd> 
<dt><b>--maxsleep</b>=<i>number</i></dt> 
<dd>Sleep for no more then X milliseconds between packets. This option takes an integer number as its argument. The default <i>number</i> for this option is: <br/> 0 <p>Set a limit for the maximum number of milliseconds that tcpreplay will sleep between packets. Effectively prevents long delays between packets without effecting the majority of packets. Default is disabled.</p> </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print decoded packets via tcpdump to STDOUT. This option may appear up to 1 times.  </dd> 
<dt><b>-A</b> <i>string</i>, <b>--decode</b>=<i>string</i></dt> 
<dd>Arguments passed to tcpdump decoder. This option may appear up to 1 times. This option must appear in combination with the following options: verbose. <p>When enabling verbose mode (<b>-v</b>) you may also specify one or more additional arguments to pass to <b>tcpdump</b> to modify the way packets are decoded. By default, -n and -l are used. Be sure to quote the arguments like: -A &quot;-axxx&quot; so that they are not interpreted by tcpreplay. Please see the tcpdump(1) man page for a complete list of options.</p> </dd> 
<dt><b>-K</b>, <b>--preload-pcap</b></dt> 
<dd>Preloads packets into RAM before sending. <p>This option loads the specified pcap(s) into RAM before starting to send in order to improve replay performance while introducing a startup performance hit. Preloading can be used with or without <b>--loop</b>. This option also suppresses flow statistics collection for every iteration, which can significantly reduce memory usage. Flow statistics are predicted based on options supplied and statistics collected from the first loop iteration.</p> </dd> 
<dt><b>-c</b> <i>string</i>, <b>--cachefile</b>=<i>string</i></dt> 
<dd>Split traffic via a tcpprep cache file. This option may appear up to 1 times. This option must appear in combination with the following options: intf2. This option must not appear in combination with any of the following options: dualfile. <p>If you have a pcap file you would like to use to send bi-directional traffic through a device (firewall, router, IDS, etc) then using tcpprep you can create a cachefile which tcpreplay will use to split the traffic across two network interfaces.</p> </dd> 
<dt><b>-2</b>, <b>--dualfile</b></dt> 
<dd>Replay two files at a time from a network tap. This option may appear up to 1 times. This option must appear in combination with the following options: intf2. This option must not appear in combination with any of the following options: cachefile. <p>If you captured network traffic using a network tap, then you can end up with two pcap files- one for each direction. This option will replay these two files at the same time, one on each interface and inter-mix them using the timestamps in each.</p> </dd> 
<dt><b>-i</b> <i>string</i>, <b>--intf1</b>=<i>string</i></dt> 
<dd>Client to server/RX/primary traffic output interface. This option may appear up to 1 times. This option is a member of the intf1 class of options. <p>Required network interface used to send either all traffic or traffic which is marked as 'primary' via tcpprep. Primary traffic is usually client-to-server or inbound (RX) on khial virtual interfaces.</p> </dd> 
<dt><b>-I</b> <i>string</i>, <b>--intf2</b>=<i>string</i></dt> 
<dd>Server to client/TX/secondary traffic output interface. This option may appear up to 1 times. <p>Optional network interface used to send traffic which is marked as 'secondary' via tcpprep. Secondary traffic is usually server-to-client or outbound (TX) on khial virtual interfaces. Generally, it only makes sense to use this option with --cachefile.</p> </dd> 
<dt><b>-w</b> <i>string</i>, <b>--write</b>=<i>string</i></dt> 
<dd>Pcap file to receive traffic outputs. This option may appear up to 1 times. This option is a member of the intf1 class of options. This option must not appear in combination with any of the following options: intf2. <p>Optional pcap file name used to receive traffic.</p> </dd> 
<dt><b>--include</b>=<i>string</i></dt> 
<dd>Send only selected packet numbers. This option may appear up to 1 times. This option must not appear in combination with any of the following options: exclude. <p>Override default of processing all packets stored in the capture file and only send packets that are part of a supplied list of packet numbers.</p>  <pre>    -x P:1-5,9,15,72-</pre> would skip packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>--exclude</b>=<i>string</i></dt> 
<dd>Send all but selected packet numbers. This option may appear up to 1 times. This option must not appear in combination with any of the following options: include. <p>Override default of processing all packets stored in the capture file and only send packets that are NOT part of a supplied list of packet numbers.</p>  <pre>    -x P:1-5,9,15,72-</pre> would skip packets 1 through 5, the 9th and 15th packet, and packets 72 until the end of the file</dd> 
<dt><b>--listnics</b></dt> 
<dd>List available network interfaces and exit.  </dd> 
<dt><b>-l</b> <i>number</i>, <b>--loop</b>=<i>number</i></dt> 
<dd>Loop through the capture file X times. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 1  </dd> 
<dt><b>--loopdelay-ms</b>=<i>number</i></dt> 
<dd>Delay between loops in milliseconds. This option must appear in combination with the following options: loop. This option must not appear in combination with any of the following options: loopdelay-ns. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0  </dd> 
<dt><b>--loopdelay-ns</b>=<i>number</i></dt> 
<dd>Delay between loops in nanoseconds. This option must appear in combination with the following options: loop. This option must not appear in combination with any of the following options: loopdelay-ms. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0 <p>By default, tcpreplay will use loop delay with microsecond accuracy (loopdelay-ms). In order to use loop delay with nanosecond accuracy you need to use nano packet timing mode.</p> </dd> 
<dt><b>--pktlen</b></dt> 
<dd>Override the snaplen and use the actual packet len. This option may appear up to 1 times. <p>By default, tcpreplay will send packets based on the size of the &quot;snaplen&quot; stored in the pcap file which is usually the correct thing to do. However, occasionally, tools will store more bytes then told to. By specifying this option, tcpreplay will ignore the snaplen field and instead try to send packets based on the original packet length. Bad things may happen if you specify this option.</p> </dd> 
<dt><b>-L</b> <i>number</i>, <b>--limit</b>=<i>number</i></dt> 
<dd>Limit the number of packets to send. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> -1 <p>By default, tcpreplay will send all the packets. Alternatively, you can specify a maximum number of packets to send.</p> </dd> 
<dt><b>--duration</b>=<i>number</i></dt> 
<dd>Limit the number of seconds to send. This option may appear up to 1 times. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> -1 <p>By default, tcpreplay will send all the packets. Alternatively, you can specify a maximum number of seconds to transmit.</p> </dd> 
<dt><b>-x</b> <i>string</i>, <b>--multiplier</b>=<i>string</i></dt> 
<dd>Modify replay speed to a given multiple. This option may appear up to 1 times. This option must not appear in combination with any of the following options: pps, mbps, oneatatime, topspeed. <p>Specify a value to modify the packet replay speed. Examples:</p> <pre>        2.0 will replay traffic at twice the speed captured
        0.7 will replay traffic at 70% the speed captured</pre> </dd> 
<dt><b>-p</b> <i>string</i>, <b>--pps</b>=<i>string</i></dt> 
<dd>Replay packets at a given packets/sec. This option may appear up to 1 times. This option must not appear in combination with any of the following options: multiplier, mbps, oneatatime, topspeed. <p>Specify a value to regulate the packet replay to a specific packet-per-second rate. Examples:</p> <pre>        200 will replay traffic at 200 packets per second
        0.25 will replay traffic at 15 packets per minute</pre> </dd> 
<dt><b>-M</b> <i>string</i>, <b>--mbps</b>=<i>string</i></dt> 
<dd>Replay packets at a given Mbps. This option may appear up to 1 times. This option must not appear in combination with any of the following options: multiplier, pps, oneatatime, topspeed. <p>Specify a floating point value for the Mbps rate that tcpreplay should send packets at.</p> </dd> 
<dt><b>-t</b>, <b>--topspeed</b></dt> 
<dd>Replay packets as fast as possible. This option must not appear in combination with any of the following options: mbps, multiplier, pps, oneatatime.  </dd> 
<dt><b>-o</b>, <b>--oneatatime</b></dt> 
<dd>Replay one packet at a time for each user input. This option must not appear in combination with any of the following options: mbps, pps, multiplier, topspeed. <p>Allows you to step through one or more packets at a time.</p> </dd> 
<dt><b>--pps-multi</b>=<i>number</i></dt> 
<dd>Number of packets to send for each time interval. This option must appear in combination with the following options: pps. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 1</pre> The default <i>number</i> for this option is: <br/> 1 <p>When trying to send packets at very high rates, the time between each packet can be so short that it is impossible to accurately sleep for the required period of time. This option allows you to send multiple packets at a time, thus allowing for longer sleep times which can be more accurately implemented.</p> </dd> 
<dt><b>--unique-ip</b></dt> 
<dd>Modify IP addresses each loop iteration to generate unique flows. This option must appear in combination with the following options: loop. This option must not appear in combination with any of the following options: seed, fuzz-seed. <p>Ensure IPv4 and IPv6 packets will be unique for each <b>--loop</b> iteration. This is done in a way that will not alter packet CRC, and therefore will generally not affect performance. This option will significantly increase the flows/sec over generated over multiple loop iterations.</p> </dd> 
<dt><b>--unique-ip-loops</b>=<i>string</i></dt> 
<dd>Number of times to loop before assigning new unique ip. This option may appear up to 1 times. This option must appear in combination with the following options: unique-ip. <p>Number of <b>--loop</b> iterations before a new unique IP is assigned. Default is 1. Assumes both <b>--loop</b> and <b>--unique-ip</b>.</p> </dd> 
<dt><b>--netmap</b></dt> 
<dd>Write packets directly to netmap enabled network adapter. <p>This feature will detect netmap capable network drivers on Linux and BSD systems. If detected, the network driver is bypassed for the execution duration, and network buffers will be written to directly. This will allow you to achieve full line rates on commodity network adapters, similar to rates achieved by commercial network traffic generators. Note that bypassing the network driver will disrupt other applications connected through the test interface. See INSTALL for more information.</p> <p>This feature can also be enabled by specifying an interface as 'netmap:&lt;intf&gt;' or 'vale:&lt;intf&gt;. For example 'netmap:eth0' specifies netmap over interface eth0.</p> </dd> 
<dt><b>--nm-delay</b>=<i>number</i></dt> 
<dd>Netmap startup delay. This option takes an integer number as its argument. The default <i>number</i> for this option is: <br/> 10 <p>Number of seconds to delay after netmap is loaded. Required to ensure interfaces are fully up before netmap transmit. Requires netmap option. Default is 10 seconds.</p> </dd> 
<dt><b>--no-flow-stats</b></dt> 
<dd>Suppress printing and tracking flow count, rates and expirations. <p>Suppress the collection and printing of flow statistics. This option may improve performance when not using <b>--preload-pcap</b> option, otherwise its only function is to suppress printing.</p> <p>The flow feature will track and print statistics of the flows being sent. A flow is loosely defined as a unique combination of a 5-tuple, i.e. source IP, destination IP, source port, destination port and protocol.</p> <p>If <b>--loop</b> is specified, the flows from one iteration to the next will not be unique, unless the packets are altered. Use <b>--unique-ip</b> or <b>tcpreplay-edit</b> to alter packets between iterations.</p> </dd> 
<dt><b>--flow-expiry</b>=<i>number</i></dt> 
<dd>Number of inactive seconds before a flow is considered expired. This option must not appear in combination with any of the following options: no-flow-stats. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> The default <i>number</i> for this option is: <br/> 0 <p>This option will track and report flow expirations based on the flow idle times. The timestamps within the pcap file are used to determine the expiry, not the actual timestamp of the packets are replayed. For example, a value of 30 suggests that if no traffic is seen on a flow for 30 seconds, any subsequent traffic would be considered a new flow, and thereby will increment the flows and flows per second (fps) statistics.</p> <p>This option can be used to optimize flow timeout settings for flow products. Setting the timeout low may lead to flows being dropped when in fact the flow is simply slow to respond. Configuring your flow timeouts too high may increase resources required by your flow product.</p> <p>Note that using this option while replaying at higher than original speeds can lead to inflated flows and fps counts.</p> <p>Default is 0 (no expiry) and a typical value is 30-120 seconds.</p> </dd> 
<dt><b>-P</b>, <b>--pid</b></dt> 
<dd>Print the PID of tcpreplay at startup.  </dd> 
<dt><b>--stats</b>=<i>number</i></dt> 
<dd>Print statistics every X seconds, or every loop if '0'. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>greater than or equal to 0</pre> <p>Note that timed delays are a &quot;best effort&quot; and long delays between sending packets may cause equally long delays between printing statistics.</p> </dd> 
<dt><b>-W</b>, <b>--suppress-warnings</b></dt> 
<dd>suppress printing warning messages.  </dd> 
<dt><b>--xdp</b></dt> 
<dd>Write packets directly to AF_XDP enabled network adapter. <p>This feature will detect AF_XDP capable network drivers on Linux systems that have 'libxdp-dev' and 'libbpf-dev' installed. If detected, the network stack is bypassed and packets are sent directly to an eBPF enabled driver directly. This will allow you to achieve full line rates on commodity network adapters, similar to rates achieved by commercial network traffic generators.</p> </dd> 
<dt><b>--xdp-batch-size</b>=<i>number</i></dt> 
<dd>The maximum number of packets that can be submitted to the AF_XDP TX ring at once. This option must appear in combination with the following options: xdp, topspeed. This option must not appear in combination with any of the following options: oneatatime, pps-multi. This option takes an integer number as its argument. The value of <i>number</i> is constrained to being: <br/> <pre>in the range  1 through 4096</pre> The default <i>number</i> for this option is: <br/> 1 <p>Only allowed if sending at top speed. Values higher than 1 may improve performance at the cost of accuracy.</p> </dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version information.  </dd> 
<dt><b>-h</b>, <b>--less-help</b></dt> 
<dd>Display less usage information and exit.  </dd> 
<dt><b>-H</b>, <b>--help</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-!</b>, <b>--more-help</b></dt> 
<dd>Pass the extended usage information through a pager.</dd> 
<dt><b>--save-opts</b> [=<i>cfgfile</i>]</dt> 
<dd>Save the option state to <i>cfgfile</i>. The default is the <i>last</i> configuration file listed in the <b>OPTION PRESETS</b> section, below. The command will exit after updating the config file.</dd> 
<dt><b>--load-opts</b>=<i>cfgfile</i>, <b>--no-load-opts</b></dt> 
<dd>Load options from <i>cfgfile</i>. The <i>no-load-opts</i> form will disable the loading of earlier config/rc/ini files. <i>--no-load-opts</i> is handled early, out of order.</dd>
</dl> <h2>OPTION PRESETS</h2>
<p>Any option that is not marked as <i>not presettable</i> may be preset by loading values from configuration (&quot;RC&quot; or &quot;.INI&quot;) file(s). The <i>homerc</i> file is &quot;<i>$$/</i>&quot;, unless that is a directory. In that case, the file &quot;<i>.tcpreplay-editrc</i>&quot; is searched for within that directory.</p> <h2>FILES</h2>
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
<p>This manual page was <i>AutoGen</i>-erated from the <b>tcpreplay-edit</b> option definitions.</p>
