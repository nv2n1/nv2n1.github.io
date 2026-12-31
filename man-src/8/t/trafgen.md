---
title: "trafgen(8)"
name: "trafgen"
section: "8"
letter: "t"
url: "/docs/linux/man/8-trafgen/"
description: "trafgen – a fast, multithreaded network packet generator"
---

<p>trafgen – a fast, multithreaded network packet generator</p> <h2>SYNOPSIS</h2>
<pre><code>trafgen [options] [packet]</code></pre><h2>DESCRIPTION</h2>
<p>trafgen is a fast, zero-copy network traffic generator for debugging, performance evaluation, and fuzz-testing. trafgen utilizes the <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7) socket interface of Linux which postpones complete control over packet data and packet headers into the user space. It has a powerful packet configuration language, which is rather low-level and not limited to particular protocols. Thus, trafgen can be used for many purposes. Its only limitation is that it cannot mimic full streams resp. sessions. However, it is very useful for various kinds of load testing in order to analyze and subsequently improve systems behaviour under DoS attack scenarios, for instance.</p>
<p>trafgen is Linux specific, meaning there is no support for other operating systems, same as <b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8), thus we can keep the code footprint quite minimal and to the point. trafgen makes use of <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7) socket's TX_RING interface of the Linux kernel, which is a <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2)'ed ring buffer shared between user and kernel space.</p>
<p>By default, trafgen starts as many processes as available CPUs, pins each of them to their respective CPU and sets up the ring buffer each in their own process space after having compiled a list of packets to transmit. Thus, this is likely the fastest one can get out of the box in terms of transmission performance from user space, without having to load unsupported or non-mainline third-party kernel modules. On Gigabit Ethernet, trafgen has a comparable performance to pktgen, the built-in Linux kernel traffic generator, except that trafgen is more flexible in terms of packet configuration possibilities. On 10-Gigabit-per-second Ethernet, trafgen might be slower than pktgen due to the user/kernel space overhead but still has a fairly high performance for out of the box kernels.</p>
<p>trafgen has the potential to do fuzz testing, meaning a packet configuration can be built with random numbers on all or certain packet offsets that are freshly generated each time a packet is sent out. With a built-in IPv4 ping, trafgen can send out an ICMP probe after each packet injection to the remote host in order to test if it is still responsive/alive. Assuming there is no answer from the remote host after a certain threshold of probes, the machine is considered dead and the last sent packet is printed together with the random seed that was used by trafgen. You might not really get lucky fuzz-testing the Linux kernel, but presumably there are buggy closed-source embedded systems or network driver's firmware files that are prone to bugs, where trafgen could help in finding them.</p>
<p>trafgen's configuration language is quite powerful, also due to the fact, that it supports C preprocessor macros. A stddef.h is being shipped with trafgen for this purpose, so that well known defines from Linux kernel or network programming can be reused. After a configuration file has passed the C preprocessor stage, it is processed by the trafgen packet compiler. The language itself supports a couple of features that are useful when assembling packets, such as built-in runtime checksum support for IP, UDP and TCP. Also it has an expression evaluator where arithmetic (basic operations, bit operations, bit shifting, ...) on constant expressions is being reduced to a single constant on compile time. Other features are ''fill'' macros, where a packet can be filled with n bytes by a constant, a compile-time random number or run-time random number (as mentioned with fuzz testing). Also, <b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8) is able to convert a pcap file into a trafgen configuration file, thus such a configuration can be further tweaked for a given scenario.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i &lt;cfg|pcap|-&gt;, -c &lt;cfg|-&gt;, --in &lt;cfg|pcap|-&gt;, --conf &lt;cfg|-&gt;</b></dt> 
<dd>Defines the input configuration file that can either be passed as a normal plain text file or via stdin (''-''). Note that currently, if a configuration is passed through stdin, only 1 CPU will be used. It is also possible to specify PCAP file with .pcap extension via <b>-i</b>/<b>--in</b> option, by default packets will be sent at rate considering timestamp from PCAP file which might be reset via the <b>-b</b> or <b>-t</b> option.</dd> 
<dt><b>-o &lt;dev|.pcap|.cfg&gt;, -d &lt;dev|.pcap|.cfg&gt;, --out &lt;dev|.pcap|.cfg&gt;, --dev &lt;dev|.pcap|.cfg&gt;</b></dt> 
<dd>Defines the outgoing networking device such as eth0, wlan0 and others or a *.pcap or *.cfg file. Pcap and configuration files are identified by extension.</dd> 
<dt><b>-p, --cpp</b></dt> 
<dd>Pass the packet configuration to the C preprocessor before reading it into trafgen. This allows #define and #include directives (e.g. to include definitions from system headers) to be used in the trafgen configuration file.</dd> 
<dt><b>-D &lt;name&gt;=&lt;definition&gt;, --define &lt;name&gt;=&lt;definition&gt;</b></dt> 
<dd>Add macro definition for the C preprocessor to use it within trafgen file. This option is used in combination with the <b>-p</b>/<b>--cpp</b> option.</dd> 
<dt><b>-J, --jumbo-support</b></dt> 
<dd>By default trafgen's ring buffer frames are of a fixed size of 2048 bytes. This means that if you're expecting jumbo frames or even super jumbo frames to pass your line, then you will need to enable support for that with the help of this option. However, this has the disadvantage of a performance regression and a bigger memory footprint for the ring buffer.</dd> 
<dt><b>-R, --rfraw</b></dt> 
<dd>In case the output networking device is a wireless device, it is possible with trafgen to turn this into monitor mode and create a mon&lt;X&gt; device that trafgen will be transmitting on instead of wlan&lt;X&gt;, for instance. This enables trafgen to inject raw 802.11 frames. In case if the output is a pcap file the link type is set to 127 (ieee80211 radio tap).</dd> 
<dt><b>-s &lt;ipv4&gt;, --smoke-test &lt;ipv4&gt;</b></dt> 
<dd>In case this option is enabled, trafgen will perform a smoke test. In other words, it will probe the remote end, specified by an &lt;ipv4&gt; address, that is being ''attacked'' with trafgen network traffic, if it is still alive and responsive. That means, after each transmitted packet that has been configured, trafgen sends out ICMP echo requests and waits for an answer before it continues. In case the remote end stays unresponsive, trafgen assumes that the machine has crashed and will print out the content of the last packet as a trafgen packet configuration and the random seed that has been used in order to reproduce a possible bug. This might be useful when testing proprietary embedded devices. It is recommended to have a direct link between the host running trafgen and the host being attacked by trafgen.</dd> 
<dt><b>-n &lt;0|uint&gt;, --num &lt;0|uint&gt;</b></dt> 
<dd>Process a number of packets and then exit. If the number of packets is 0, then this is equivalent to infinite packets resp. processing until interrupted. Otherwise, a number given as an unsigned integer will limit processing.</dd> 
<dt><b>-r, --rand</b></dt> 
<dd>Randomize the packet selection of the configuration file. By default, if more than one packet is defined in a packet configuration, packets are scheduled for transmission in a round robin fashion. With this option, they are selected randomly instread.</dd> 
<dt><b>-P &lt;uint&gt;[-&lt;uint&gt;], --cpus &lt;uint&gt;[-&lt;uint&gt;]</b></dt> 
<dd>Specify the number of processes trafgen shall <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) off or list exact CPUs to use. By default trafgen will start as many processes as CPUs that are online and pin them to each, respectively. A single integer within interval [1,CPUs] overrides number of processes, which will be spawned starting from the first CPU. A pair of integers within interval [0,CPUs-1], and separated using ''-'' represents an interval of CPUs, which will be used to spawn worker processes.</dd> 
<dt><b>-t &lt;time&gt;, --gap &lt;time&gt;</b></dt> 
<dd>Specify a static inter-packet timegap in seconds, milliseconds, microseconds, or nanoseconds: ''&lt;num&gt;s/ms/us/ns''. If no postfix is given default to microseconds. If this option is given, then instead of <b><a href="/docs/linux/man/7-packet/">packet</a></b>(7)'s TX_RING interface, trafgen will use <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) I/O for network packets, even if the &lt;time&gt; argument is 0. This option is useful for a couple of reasons: <p> <br/> 1) comparison between <b><a href="/docs/linux/man/2-sendto/">sendto</a></b>(2) and TX_RING performance, <br/> 2) low-traffic packet probing for a given interval, <br/> 3) ping-like debugging with specific payload patterns.</p> <p>Furthermore, the TX_RING interface does not cope with interpacket gaps.</p> </dd> 
<dt><b>-b &lt;rate&gt;, --rate &lt;rate&gt;</b></dt> 
<dd>Specify the packet send rate &lt;num&gt;pps/kpps/Mpps/B/kB/MB/GB/kbit/Mbit/Gbit/KiB/MiB/GiB units. Like with the <b>-t</b>/<b>--gap</b> option, the packets are sent in slow mode.</dd> 
<dt><b>-S &lt;size&gt;, --ring-size &lt;size&gt;</b></dt> 
<dd>Manually define the TX_RING resp. TX_RING size in ''&lt;num&gt;KiB/MiB/GiB''. By default the size is being determined based on the network connectivity rate.</dd> 
<dt><b>-E &lt;uint&gt;, --seed &lt;uint&gt;</b></dt> 
<dd>Manually set the seed for pseudo random number generator (PRNG) in trafgen. By default, a random seed from /dev/urandom is used to feed glibc's PRNG. If that fails, it falls back to the unix timestamp. It can be useful to set the seed manually in order to be able to reproduce a trafgen session, e.g. after fuzz testing.</dd> 
<dt><b>-u &lt;uid&gt;, --user &lt;uid&gt; resp. -g &lt;gid&gt;, --group &lt;gid&gt;</b></dt> 
<dd>After ring setup, drop privileges to a non-root user/group combination.</dd> 
<dt><b>-H, --prio-high</b></dt> 
<dd>Set this process as a high priority process in order to achieve a higher scheduling rate resp. CPU time. This is however not the default setting, since it could lead to starvation of other processes, for example low priority kernel threads.</dd> 
<dt><b>-A, --no-sock-mem</b></dt> 
<dd>Do not change systems default socket memory setting during testrun. Default is to boost socket buffer memory during the test to: <p> <br/> /proc/sys/net/core/rmem_default:4194304 <br/> /proc/sys/net/core/wmem_default:4194304 <br/> /proc/sys/net/core/rmem_max:104857600 <br/> /proc/sys/net/core/wmem_max:104857600</p> </dd> 
<dt><b>-Q, --notouch-irq</b></dt> 
<dd>Do not reassign the NIC's IRQ CPU affinity settings.</dd> 
<dt><b>-q, --qdisc-path</b></dt> 
<dd>Since Linux 3.14, the kernel supports a socket option PACKET_QDISC_BYPASS, which trafgen enables by default. This options disables the qdisc bypass, and uses the normal send path through the kernel's qdisc (traffic control) layer, which can be usefully for testing the qdisc path.</dd> 
<dt><b>-V, --verbose</b></dt> 
<dd>Let trafgen be more talkative and let it print the parsed configuration and some ring buffer statistics.</dd> 
<dt><b>-e, --example</b></dt> 
<dd>Show a built-in packet configuration example. This might be a good starting point for an initial packet configuration scenario.</dd> 
<dt><b>-C, --no-cpu-stats</b></dt> 
<dd>Do not print CPU time statistics on exit.</dd> 
<dt><b>-v, --version</b></dt> 
<dd>Show version information and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show user help and exit.</dd>
</dl> <h2>SYNTAX</h2>
<p>trafgen's packet configuration syntax is fairly simple. The very basic things one needs to know is that a configuration file is a simple plain text file where packets are defined. It can contain one or more packets. Packets are enclosed by opening '{' and closing '}' braces, for example:</p>
<p> <br/> { /* packet 1 content goes here ... */ } <br/> { /* packet 2 content goes here ... */ }</p>
<p>Alternatively, packets can also be specified directly on the command line, using the same syntax as used in the configuration files.</p>
<p>When trafgen is started using multiple CPUs (default), then each of those packets will be scheduled for transmission on all CPUs by default. However, it is possible to tell trafgen to schedule a packet only on a particular CPU:</p>
<p> <br/> cpu(1): { /* packet 1 content goes here ... */ } <br/> cpu(2-3): { /* packet 2 content goes here ... */ }</p>
<p>Thus, in case we have a 4 core machine with CPU0-CPU3, packet 1 will be scheduled only on CPU1, packet 2 on CPU2 and CPU3. When using trafgen with --num option, then these constraints will still be valid and the packet is fairly distributed among those CPUs.</p>
<p>Packet content is delimited either by a comma or whitespace, or both:</p>
<p> <br/> { 0xca, 0xfe, 0xba 0xbe }</p>
<p>Packet content can be of the following:</p>
<p> <br/> hex bytes: 0xca, xff <br/> decimal: 42 <br/> binary: 0b11110000, b11110000 <br/> octal: 011 <br/> character: 'a' <br/> string: &quot;hello world&quot; <br/> shellcode: &quot;\x31\xdb\x8d\x43\x17\x99\xcd\x80\x31\xc9&quot;</p>
<p>Thus, a quite useless packet configuration might look like this (one can verify this when running this with trafgen in combination with -V):</p>
<p> <br/> { 0xca, 42, 0b11110000, 011, 'a', &quot;hello world&quot;, <br/> &quot;\x31\xdb\x8d\x43\x17\x99\xcd\x80\x31\xc9&quot; }</p>
<p>There are a couple of helper functions in trafgen's language to make life easier to write configurations:</p>
<p><b>i) Fill with garbage functions:</b></p>
<p> <br/> byte fill function: fill(&lt;content&gt;, &lt;times&gt;): fill(0xca, 128) <br/> compile-time random: rnd(&lt;times&gt;): rnd(128), rnd() <br/> runtime random numbers: drnd(&lt;times&gt;): drnd(128), drnd() <br/> compile-time counter: seqinc(&lt;start-val&gt;, &lt;times&gt;, &lt;increment&gt;) <br/> seqdec(&lt;start-val&gt;, &lt;times&gt;, &lt;decrement&gt;) <br/> runtime counter (1byte): dinc(&lt;min-val&gt;, &lt;max-val&gt;, &lt;increment&gt;) <br/> ddec(&lt;min-val&gt;, &lt;max-val&gt;, &lt;decrement&gt;)</p>
<p><b>ii) Checksum helper functions (packet offsets start with 0):</b></p>
<p> <br/> IP/ICMP checksum: csumip/csumicmp(&lt;off-from&gt;, &lt;off-to&gt;) <br/> UDP checksum: csumudp(&lt;off-iphdr&gt;, &lt;off-udpdr&gt;) <br/> TCP checksum: csumtcp(&lt;off-iphdr&gt;, &lt;off-tcphdr&gt;) <br/> UDP checksum (IPv6): csumudp6(&lt;off-ip6hdr&gt;, &lt;off-udpdr&gt;) <br/> TCP checksum (IPv6): csumtcp6(&lt;off-ip6hdr&gt;, &lt;off-tcphdr&gt;)</p>
<p><b>iii) Multibyte functions, compile-time expression evaluation:</b></p>
<p> <br/> const8(&lt;content&gt;), c8(&lt;content&gt;), const16(&lt;content&gt;), c16(&lt;content&gt;), <br/> const32(&lt;content&gt;), c32(&lt;content&gt;), const64(&lt;content&gt;), c64(&lt;content&gt;)</p>
<p> <br/> These functions write their result in network byte order into the packet configuration, e.g. const16(0xaa) will result in ''00 aa''. Within c*() functions, it is possible to do some arithmetics: -,+,*,/,%,&amp;,|,&lt;&lt;,&gt;&gt;,^ E.g. const16((((1&lt;&lt;8)+0x32)|0b110)*2) will be evaluated to ''02 6c''.</p>
<p><b>iv) Protocol header functions:</b> <br/> The protocol header functions allow to fill protocol header fields by using following generic syntax:</p>
<p> <br/> &lt;proto&gt;(&lt;field&gt;=&lt;value&gt;,&lt;field2&gt;=&lt;value2&gt;,...,&lt;field3&gt;,...) <br/>
</p>
<p> <br/> <br/> If a field is not specified, then a default value will be used (usually 0). Protocol fields might be set in any order. However, the offset of the fields in the resulting packet is according to the respective protocol.</p>
<p>Each field might be set with a function which generates field value at runtime by increment or randomize it. For L3/L4 protocols the checksum is calculated automatically if the field was changed dynamically by specified function. The following field functions are supported: <br/>
</p>
<p><b>dinc</b> - increment field value at runtime. By default increment step is '1'. <b>min</b> and <b>max</b> parameters are used to increment field only in the specified range, by default original field value is used. If the field length is greater than 4 then last 4 bytes are incremented only (useful for MAC and IPv6 addresses): <br/>
</p>
<p>&lt;field&gt; = dinc() | dinc(min, max) | dinc(min, max, step) <br/>
</p>
<p><b>drnd</b> - randomize field value at runtime. <b>min</b> and <b>max</b> parameters are used to randomize field only in the specified range: <br/>
</p>
<p>&lt;field&gt; = drnd() | drnd(min, max) <br/>
</p>
<p>Example of using dynamic functions:</p>
<p>{ <br/> <br/> eth(saddr=aa:bb:cc:dd:ee:ff, saddr=dinc()), <br/> ipv4(saddr=dinc()), <br/> udp(sport=dinc(1, 13, 2), dport=drnd(80, 100)) <br/> }</p>

<p>Fields might be further manipulated with a function at a specific offset:</p>
<p> <br/> &lt;field&gt;[&lt;index&gt;] | &lt;field&gt;[&lt;index&gt;:&lt;length&gt;]</p>
<p> <br/> &lt;index&gt; - relative field offset with range 0..&lt;field.len&gt; - 1</p>
<p>&lt;length&gt; - length/size of the value which will be set; either 1, 2 or 4 bytes (default: 1) <br/>
</p>
<p>The &lt;index&gt; starts from the field's first byte in network order.</p>
<p>The syntax is similar to the one used in pcap filters (man pcap-filter) for matching header field at a specified offset.</p>
<p>Examples of using field offset (showing the effect in a shortenet output from netsniff-ng):</p>
<p> <br/> 1) trafgen -o lo --cpus 1 -n 3 '{ eth(da=11:22:33:44:55:66, da[0]=dinc()), tcp() }'</p>
<p> <br/> [ Eth MAC (00:00:00:00:00:00 =&gt; 11:22:33:44:55:66)</p>
<p>[ Eth MAC (00:00:00:00:00:00 =&gt; 12:22:33:44:55:66)</p>
<p>[ Eth MAC (00:00:00:00:00:00 =&gt; 13:22:33:44:55:66) <br/>
</p>
<p>2) trafgen -o lo --cpus 1 -n 3 '{ ipv4(da=1.2.3.4, da[0]=dinc()), tcp() }'</p>
<p> <br/> [ IPv4 Addr (127.0.0.1 =&gt; 1.2.3.4)</p>
<p>[ IPv4 Addr (127.0.0.1 =&gt; 2.2.3.4)</p>
<p>[ IPv4 Addr (127.0.0.1 =&gt; 3.2.3.4) <br/>
</p>

<p>All required lower layer headers will be filled automatically if they were not specified by the user. The headers will be filled in the order they were specified. Each header will be filled with some mimimum required set of fields. <br/>
</p>
<p> <br/> Supported protocol headers:</p>
<p><i>Ethernet</i> : <b>eth(da=&lt;mac&gt;, sa=&lt;mac&gt;, type=&lt;number&gt;)</b></p>
<p> <br/> <b>da|daddr</b> - Destination MAC address (default: 00:00:00:00:00:00)</p>
<p><b>sa|saddr</b> - Source MAC address (default: device MAC address)</p>
<p><b>etype|type|prot|proto</b> - Ethernet type (default: 0) <br/>
</p>

<p><i>PAUSE (IEEE 802.3X)</i> : <b>pause(code=&lt;number&gt;, time=&lt;number&gt;)</b></p>
<p> <br/> <b>code</b> - MAC Control opcode (default: 0x0001)</p>
<p><b>time</b> - Pause time (default: 0)</p>
<p>By default Ethernet header is added with a fields: <br/>
</p>
<p>Ethernet type - 0x8808</p>
<p>Destination MAC address - 01:80:C2:00:00:01 <br/>
</p>

<p><i>PFC</i> : <b>pfc(pri|prio(&lt;number&gt;)=&lt;number&gt;, time(&lt;number&gt;)=&lt;number&gt;)</b></p>
<p> <br/> <b>code</b> - MAC Control opcode (default: 0x0101)</p>
<p><b>pri|prio</b> - Priority enable vector (default: 0)</p>
<p><b>pri|prio(&lt;number&gt;)</b> - Enable/disable (0 - disable, 1 - enable) pause for priority &lt;number&gt; (default: 0)</p>
<p><b>time(&lt;number&gt;)</b> - Set pause time for priority &lt;number&gt; (default: 0)</p>
<p>By default Ethernet header is added with a fields: <br/>
</p>
<p>Ethernet type - 0x8808</p>
<p>Destination MAC address - 01:80:C2:00:00:01 <br/>
</p>
<p> <br/> <i>VLAN</i> : <b>vlan(tpid=&lt;number&gt;, id=&lt;number&gt;, dei=&lt;number&gt;, tci=&lt;number&gt;, pcp=&lt;number&gt;, 1q, 1ad)</b></p>
<p> <br/> <b>tpid|prot|proto</b> - Tag Protocol Identifier (TPID) (default: 0x8100)</p>
<p><b>tci</b> - Tag Control Information (TCI) field (VLAN Id + PCP + DEI) (default: 0)</p>
<p><b>dei|cfi</b> - Drop Eligible Indicator (DEI), formerly Canonical Format Indicator (CFI) (default: 0)</p>
<p><b>pcp</b> - Priority code point (PCP) (default: 0)</p>
<p><b>id</b> - VLAN Identifier (default: 0)</p>
<p><b>1q</b> - Set 802.1q header (TPID: 0x8100)</p>
<p><b>1ad</b> - Set 802.1ad header (TPID: 0x88a8)</p>
<p> <br/> By default, if the lower level header is Ethernet, its EtherType is set to 0x8100 (802.1q).</p>

<p><i>MPLS</i> : <b>mpls(label=&lt;number&gt;, tc|exp=&lt;number&gt;, last=&lt;number&gt;, ttl=&lt;number&gt;)</b></p>
<p> <br/> <b>label|lbl</b> - MPLS label value (default: 0)</p>
<p><b>tclass|tc|exp</b> - Traffic Class for QoS field (default: 0)</p>
<p><b>last</b> - Bottom of stack S-flag (default: 1 for most last label)</p>
<p><b>ttl</b> - Time To Live (TTL) (default: 0)</p>
<p> <br/> By default, if the lower level header is Ethernet, its EtherType is set to 0x8847 (MPLS Unicast). S-flag is set automatically to 1 for the last label and resets to 0 if the lower MPLS label was added after.</p>

<p><i>ARP</i> : <b>arp(htype=&lt;number&gt;, ptype=&lt;number&gt;, op=&lt;request|reply|number&gt;, request,</b> <b>reply, smac=&lt;mac&gt;, sip=&lt;ip4_addr&gt;, tmac=&lt;mac&gt;, tip=&lt;ip4_addr&gt;)</b></p>
<p> <br/> <b>htype</b> - ARP hardware type (default: 1 [Ethernet])</p>
<p><b>ptype</b> - ARP protocol type (default: 0x0800 [IPv4])</p>
<p><b>op</b> - ARP operation type (request/reply) (default: request)</p>
<p><b>req|request</b> - ARP Request operation type</p>
<p><b>reply</b> - ARP Reply operation type</p>
<p><b>smac|sha</b> - Sender hardware (MAC) address (default: device MAC address)</p>
<p><b>sip|spa</b> - Sender protocol (IPv4) address (default: device IPv4 address)</p>
<p><b>tmac|tha</b> - Target hardware (MAC) address (default: 00:00:00:00:00:00)</p>
<p><b>tip|tpa</b> - Target protocol (IPv4) address (default: device IPv4 address) <br/>
</p>
<p>By default, the ARP operation field is set to request and the Ethernet destination MAC address is set to the broadcast address (ff:ff:ff:ff:ff:ff).</p>
<p><i>IPv4</i> : <b>ip4|ipv4(ihl=&lt;number&gt;, ver=&lt;number&gt;, len=&lt;number&gt;, csum=&lt;number&gt;,</b> <b>ttl=&lt;number&gt;, tos=&lt;number&gt;, dscp=&lt;number&gt;, ecn=&lt;number&gt;,</b> <br/> <b>id=&lt;number&gt;, flags=&lt;number&gt;, frag=&lt;number&gt;, df, mf, da=&lt;ip4_addr&gt;, sa=&lt;ip4_addr&gt;,</b> <b>prot[o]=&lt;number&gt;)</b> <br/>
</p>
<p> <br/> <b>ver|version</b> - Version field (default: 4)</p>
<p><b>ihl</b> - Header length in number of 32-bit words (default: 5)</p>
<p><b>tos</b> - Type of Service (ToS) field (default: 0)</p>
<p><b>dscp</b> - Differentiated Services Code Point (DSCP, DiffServ) field (default: 0)</p>
<p><b>ecn</b> - Explicit Congestion Notification (ECN) field (default: 0)</p>
<p><b>len|length</b> - Total length of header and payload (calculated by default)</p>
<p><b>id</b> - IPv4 datagram identification (default: 0)</p>
<p><b>flags</b> - IPv4 flags value (DF, MF) (default: 0)</p>
<p><b>df</b> - Don't fragment (DF) flag (default: 0)</p>
<p><b>mf</b> - More fragments (MF) flag (default: 0)</p>
<p><b>frag</b> - Fragment offset field in number of 8 byte blocks (default: 0)</p>
<p><b>ttl</b> - Time to live (TTL) field (default: 0)</p>
<p><b>csum</b> - Header checksum (calculated by default)</p>
<p><b>sa|saddr</b> - Source IPv4 address (default: device IPv4 address)</p>
<p><b>da|daddr</b> - Destination IPv4 address (default: 0.0.0.0)</p>
<p><b>prot|proto</b> - IPv4 protocol number (default: 0) <br/>
</p>
<p>By default, if the lower level header is Ethernet, its EtherType field is set to 0x0800 (IPv4). If the lower level header is IPv4, its protocol field is set to 0x4 (IP-in-IP).</p>
<p><i>IPv6</i> : <b>ip6|ipv6(ver=&lt;number&gt;, class=&lt;number&gt;, flow=&lt;number&gt; len=&lt;number&gt;,</b> <b>nexthdr=&lt;number&gt;, hoplimit=&lt;number&gt;,</b> <br/> <b>da=&lt;ip6_addr&gt;, sa=&lt;ip6_addr&gt;)</b> <br/>
</p>
<p> <br/> <b>ver|version</b> - Version field (default: 6)</p>
<p><b>tc|tclass</b> - Traffic class (default: 0)</p>
<p><b>fl|flow</b> - Flow label (default: 0)</p>
<p><b>len|length</b> - Payload length (calculated by default)</p>
<p><b>nh|nexthdr</b> - Type of next header, i.e. transport layer protocol number (default: 0)</p>
<p><b>hl|hoplimit|ttl</b> - Hop limit, i.e. time to live (default: 0)</p>
<p><b>sa|saddr</b> - Source IPv6 address (default: device IPv6 address)</p>
<p><b>da|daddr</b> - Destination IPv6 address (default: 0:0:0:0:0:0:0:0) <br/>
</p>
<p>By default, if the lower level header is Ethernet, its EtherType field is set to 0x86DD (IPv6).</p>
<p><i>ICMPv4</i> : <b>icmp4|icmpv4(type=&lt;number&gt;, code=&lt;number&gt;, echorequest, echoreply,</b> <b>csum=&lt;number&gt;, mtu=&lt;number&gt;, seq=&lt;number&gt;, id=&lt;number&gt;, addr=&lt;ip4_addr&gt;)</b></p>
<p> <br/> <b>type</b> - Message type (default: 0 - Echo reply)</p>
<p><b>code</b> - Message code (default: 0)</p>
<p><b>echorequest</b> - ICMPv4 echo (ping) request (type: 8, code: 0)</p>
<p><b>echoreply</b> - ICMPv4 echo (ping) reply (type: 0, code: 0)</p>
<p><b>csum</b> - Checksum of ICMPv4 header and payload (calculated by default)</p>
<p><b>mtu</b> - Next-hop MTU field used in 'Datagram is too big' message type (default; 0)</p>
<p><b>seq</b> - Sequence number used in Echo/Timestamp/Address mask messages (default: 0)</p>
<p><b>id</b> - Identifier used in Echo/Timestamp/Address mask messages (default: 0)</p>
<p><b>addr</b> - IPv4 address used in Redirect messages (default: 0.0.0.0)</p>
<p> <br/> Example ICMP echo request (ping): <br/>
</p>
<p>{ icmpv4(echorequest, seq=1, id=1326) } <br/>
</p>
<p><i>ICMPv6</i> : <b>icmp6|icmpv6(type=&lt;number&gt;, echorequest, echoreply, code=&lt;number&gt;,</b> <b>csum=&lt;number&gt;)</b></p>
<p> <br/> <b>type</b> - Message type (default: 0)</p>
<p><b>code</b> - Code (default: 0)</p>
<p><b>echorequest</b> - ICMPv6 echo (ping) request</p>
<p><b>echoreply</b> - ICMPv6 echo (ping) reply</p>
<p><b>csum</b> - Message checksum (calculated by default) <br/>
</p>
<p>By default, if the lower level header is IPv6, its Next Header field is set to 58 (ICMPv6).</p>
<p><i>UDP</i> : <b>udp(sp=&lt;number&gt;, dp=&lt;number&gt;, len=&lt;number&gt;, csum=&lt;number&gt;)</b></p>
<p> <br/> <b>sp|sport</b> - Source port (default: 0)</p>
<p><b>dp|dport</b> - Destination port (default: 0)</p>
<p><b>len|length</b> - Length of UDP header and data (calculated by default)</p>
<p><b>csum</b> - Checksum field over IPv4 pseudo header (calculated by default)</p>
<p> <br/> By default, if the lower level header is IPv4, its protocol field is set to 0x11 (UDP).</p>
<p><i>TCP</i> : <b>tcp(sp=&lt;number&gt;, dp=&lt;number&gt;, seq=&lt;number&gt;, aseq|ackseq=&lt;number&gt;, doff|hlen=&lt;number&gt;,</b> <b>cwr, ece|ecn, urg, ack, psh, rst, syn, fin, win|window=&lt;number&gt;, csum=&lt;number&gt;,</b> <b>urgptr=&lt;number&gt;)</b></p>
<p> <br/> <b>sp|sport</b> - Source port (default: 0)</p>
<p><b>dp|dport</b> - Destination port (default: 0)</p>
<p><b>seq</b> - Sequence number (default: 0)</p>
<p><b>aseq|ackseq</b> - Acknowledgement number (default: 0)</p>
<p><b>doff|hlen</b> - Header size (data offset) in number of 32-bit words (default: 5)</p>
<p><b>cwr</b> - Congestion Window Reduced (CWR) flag (default: 0)</p>
<p><b>ece|ecn</b> - ECN-Echo (ECE) flag (default: 0)</p>
<p><b>urg</b> - Urgent flag (default: 0)</p>
<p><b>ack</b> - Acknowledgement flag (default: 0)</p>
<p><b>psh</b> - Push flag (default: 0)</p>
<p><b>rst</b> - Reset flag (default: 0)</p>
<p><b>syn</b> - Synchronize flag (default: 0)</p>
<p><b>fin</b> - Finish flag (default: 0)</p>
<p><b>win|window</b> - Receive window size (default: 0)</p>
<p><b>csum</b> - Checksum field over IPv4 pseudo header (calculated by default)</p>
<p><b>urgptr</b> - Urgent pointer (default: 0)</p>
<p> <br/> By default, if the lower level header is IPv4, its protocol field is set to 0x6 (TCP).</p>
<p>Simple example of a UDP Echo packet:</p>
<p> <br/> <br/> { <br/> eth(da=11:22:33:44:55:66), <br/> ipv4(daddr=1.2.3.4) <br/> udp(dp=7), <br/> &quot;Hello world&quot; <br/> } <br/>
</p>
<p>Furthermore, there are two types of comments in trafgen configuration files:</p>
<p> <br/> 1. Multi-line C-style comments: /* put comment here */ <br/> 2. Single-line Shell-style comments: # put comment here</p>
<p>Next to all of this, a configuration can be passed through the C preprocessor before the trafgen compiler gets to see it with option <b>--cpp</b>. To give you a taste of a more advanced example, run ''trafgen -e'', fields are commented:</p>
<p> <br/> /* Note: dynamic elements make trafgen slower! */ <br/> #include &lt;stddef.h&gt;</p>
<p> <br/> { <br/> /* MAC Destination */ <br/> fill(0xff, ETH_ALEN), <br/> /* MAC Source */ <br/> 0x00, 0x02, 0xb3, drnd(3), <br/> /* IPv4 Protocol */ <br/> c16(ETH_P_IP), <br/> /* IPv4 Version, IHL, TOS */ <br/> 0b01000101, 0, <br/> /* IPv4 Total Len */ <br/> c16(59), <br/> /* IPv4 Ident */ <br/> drnd(2), <br/> /* IPv4 Flags, Frag Off */ <br/> 0b01000000, 0, <br/> /* IPv4 TTL */ <br/> 64, <br/> /* Proto TCP */ <br/> 0x06, <br/> /* IPv4 Checksum (IP header from, to) */ <br/> csumip(14, 33), <br/> /* Source IP */ <br/> drnd(4), <br/> /* Dest IP */ <br/> drnd(4), <br/> /* TCP Source Port */ <br/> drnd(2), <br/> /* TCP Dest Port */ <br/> c16(80), <br/> /* TCP Sequence Number */ <br/> drnd(4), <br/> /* TCP Ackn. Number */ <br/> c32(0), <br/> /* TCP Header length + TCP SYN/ECN Flag */ <br/> c16((8 &lt;&lt; 12) | TCP_FLAG_SYN | TCP_FLAG_ECE) <br/> /* Window Size */ <br/> c16(16), <br/> /* TCP Checksum (offset IP, offset TCP) */ <br/> csumtcp(14, 34), <br/> /* TCP Options */ <br/> 0x00, 0x00, 0x01, 0x01, 0x08, 0x0a, 0x06, <br/> 0x91, 0x68, 0x7d, 0x06, 0x91, 0x68, 0x6f, <br/> /* Data blob */ <br/> &quot;gotcha!&quot;, <br/> }</p>
<p>Another real-world example by Jesper Dangaard Brouer [1]:</p>
<p> <br/> { <br/> # --- ethernet header --- <br/> 0x00, 0x1b, 0x21, 0x3c, 0x9d, 0xf8, # mac destination <br/> 0x90, 0xe2, 0xba, 0x0a, 0x56, 0xb4, # mac source <br/> const16(0x0800), # protocol <br/> # --- ip header --- <br/> # ipv4 version (4-bit) + ihl (4-bit), tos <br/> 0b01000101, 0, <br/> # ipv4 total len <br/> const16(40), <br/> # id (note: runtime dynamic random) <br/> drnd(2), <br/> # ipv4 3-bit flags + 13-bit fragment offset <br/> # 001 = more fragments <br/> 0b00100000, 0, <br/> 64, # ttl <br/> 17, # proto udp <br/> # dynamic ip checksum (note: offsets are zero indexed) <br/> csumip(14, 33), <br/> 192, 168, 51, 1, # source ip <br/> 192, 168, 51, 2, # dest ip <br/> # --- udp header --- <br/> # as this is a fragment the below stuff does not matter too much <br/> const16(48054), # src port <br/> const16(43514), # dst port <br/> const16(20), # udp length <br/> # udp checksum can be dyn calc via csumudp(offset ip, offset tcp) <br/> # which is csumudp(14, 34), but for udp its allowed to be zero <br/> const16(0), <br/> # payload <br/> 'A', fill(0x41, 11), <br/> }</p>
<p> <br/> [1] https://marc.info/?l=linux-netdev&amp;m=135903630614184</p>
<p>The above example rewritten using the header generation functions:</p>
<p> <br/> { <br/> # --- ethernet header --- <br/> eth(da=00:1b:21:3c:9d:f8, sa=90:e2:ba:0a:56:b4) <br/> # --- ip header --- <br/> ipv4(id=drnd(), mf, ttl=64, sa=192.168.51.1, da=192.168.51.2) <br/> # --- udp header --- <br/> udp(sport=48054, dport=43514, csum=0) <br/> # payload <br/> 'A', fill(0x41, 11), <br/> }</p> <h2>USAGE EXAMPLE</h2>
<dl> 
<dt><b>trafgen --dev eth0 --conf trafgen.cfg</b></dt> 
<dd>This is the most simple and, probably, the most common use of trafgen. It will generate traffic defined in the configuration file ''trafgen.cfg'' and transmit this via the ''eth0'' networking device. All online CPUs are used.</dd> 
<dt><b>trafgen --dev eth0 --conf trafgen.cfg --cpus 2-4</b></dt> 
<dd>Instead of using all online CPUs, transmit traffic from CPUs 2, 3, and 4.</dd> 
<dt><b>trafgen -e | trafgen -i - -o lo --cpp -n 1</b></dt> 
<dd>This is an example where we send one packet of the built-in example through the loopback device. The example configuration is passed via stdin and also through the C preprocessor before trafgen's packet compiler will see it.</dd> 
<dt><b>trafgen --dev eth0 --conf fuzzing.cfg --smoke-test 10.0.0.1</b></dt> 
<dd>Read the ''fuzzing.cfg'' packet configuration file (which contains drnd() calls) and send out the generated packets to the ''eth0'' device. After each sent packet, ping probe the attacked host with address 10.0.0.1 to check if it's still alive. This also means, that we utilize 1 CPU only, and do not use the TX_RING, but <a href="/docs/linux/man/2-sendto/">sendto</a>(2) packet I/O due to ''slow mode''.</dd> 
<dt><b>trafgen --dev wlan0 --rfraw --conf beacon-test.txf -V --cpus 2</b></dt> 
<dd>As an output device ''wlan0'' is used and put into monitoring mode, thus we are going to transmit raw 802.11 frames through the air. Use the ''beacon-test.txf'' configuration file, set trafgen into verbose mode and use only 2 CPUs starting from CPU 0.</dd> 
<dt><b>trafgen --dev em1 --conf frag_dos.cfg --rand --gap 1000us</b></dt> 
<dd>Use trafgen in <a href="/docs/linux/man/2-sendto/">sendto</a>(2) mode instead of TX_RING mode and sleep after each sent packet a static timegap for 1000us. Generate packets from ''frag_dos.cfg'' and select next packets to send randomly instead of a round-robin fashion. The output device for packets is ''em1''.</dd> 
<dt><b>trafgen --dev eth0 --conf icmp.cfg --rand --num 1400000 -k1000</b></dt> 
<dd>Send only 1400000 packets using the ''icmp.cfg'' configuration file and then exit trafgen. Select packets randomly from that file for transmission and send them out via ''eth0''. Also, trigger the kernel every 1000us for batching the ring frames from user space (default is 10us).</dd> 
<dt><b>trafgen --dev eth0 --conf tcp_syn.cfg -u `id -u bob` -g `id -g bob`</b></dt> 
<dd>Send out packets generated from the configuration file ''tcp_syn.cfg'' via the ''eth0'' networking device. After setting up the ring for transmission, drop credentials to the non-root user/group bob/bob.</dd> 
<dt><b>trafgen --dev eth0 '{ fill(0xff, 6), 0x00, 0x02, 0xb3, rnd(3), c16(0x0800), fill(0xca, 64) }' -n 1</b></dt> 
<dd>Send out 1 invaid IPv4 packet built from command line to all hosts.</dd>
</dl> <h2>NOTE</h2>
<p>trafgen can saturate a Gigabit Ethernet link without problems. As always, of course, this depends on your hardware as well. Not everywhere where it says Gigabit Ethernet on the box, will you reach almost physical line rate! Please also read the <b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8) man page, section NOTE for further details about tuning your system e.g. with <b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8).</p>
<p>If you intend to use trafgen on a 10-Gbit/s Ethernet NIC, make sure you are using a multiqueue <b><a href="/docs/linux/man/8-tc/">tc</a>(8)</b> discipline, and make sure that the packets you generate with trafgen will have a good distribution among tx_hashes so that you'll actually make use of multiqueues.</p>
<p>For introducing bit errors, delays with random variation and more, there is no built-in option in trafgen. Rather, one should reuse existing methods for that which integrate nicely with trafgen, such as <b><a href="/docs/linux/man/8-tc/">tc</a></b>(8) with its different disciplines, i.e. <b>netem</b>.</p>
<p>For more complex packet configurations, it is recommended to use high-level scripting for generating trafgen packet configurations in a more automated way, i.e. also to create different traffic distributions that are common for industrial benchmarking:</p>
<p> <br/> Traffic model Distribution</p>
<p> <br/> IMIX 64:7, 570:4, 1518:1 <br/> Tolly 64:55, 78:5, 576:17, 1518:23 <br/> Cisco 64:7, 594:4, 1518:1 <br/> RPR Trimodal 64:60, 512:20, 1518:20 <br/> RPR Quadrimodal 64:50, 512:15, 1518:15, 9218:20</p>
<p>The low-level nature of trafgen makes trafgen rather protocol independent and therefore useful in many scenarios when stress testing is needed, for instance. However, if a traffic generator with higher level packet descriptions is desired, netsniff-ng's mausezahn(8) can be of good use as well.</p>
<p>For smoke/fuzz testing with trafgen, it is recommended to have a direct link between the host you want to analyze (''victim'' machine) and the host you run trafgen on (''attacker'' machine). If the ICMP reply from the victim fails, we assume that probably its kernel crashed, thus we print the last sent packet together with the seed and quit probing. It might be very unlikely to find such a ping-of-death on modern Linux systems. However, there might be a good chance to find it on some proprietary (e.g. embedded) systems or buggy driver firmwares that are in the wild. Also, fuzz testing can be done on raw 802.11 frames, of course. In case you find a ping-of-death, please mention that you were using trafgen in your commit message of the fix!</p> <h2>BUGS</h2>
<p>For old trafgen versions only, there could occur kernel crashes: we have fixed this bug in the mainline and stable kernels under commit 7f5c3e3a8 (''af_packet: remove BUG statement in tpacket_destruct_skb'') and also in trafgen.</p>
<p>Probably the best is if you upgrade trafgen to the latest version.</p> <h2>LEGAL</h2>
<p>trafgen is licensed under the GNU GPL version 2.0.</p> <h2>HISTORY</h2>
<p><b>trafgen</b> was originally written for the netsniff-ng toolkit by Daniel Borkmann. It is currently maintained by Tobias Klauser &lt;tklauser@distanz.ch&gt; and Daniel Borkmann &lt;dborkma@tik.ee.ethz.ch&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-netsniff-ng/">netsniff-ng</a></b>(8), <b>mausezahn</b>(8), <b><a href="/docs/linux/man/8-ifpps/">ifpps</a></b>(8), <b><a href="/docs/linux/man/8-bpfc/">bpfc</a></b>(8), <b>flowtop</b>(8), <b><a href="/docs/linux/man/8-astraceroute/">astraceroute</a></b>(8), <b>curvetun</b>(8)</p> <h2>AUTHOR</h2>
<p>Manpage was written by Daniel Borkmann.</p> <h2>COLOPHON</h2>
<p>This page is part of the Linux netsniff-ng toolkit project. A description of the project, and information about reporting bugs, can be found at http://netsniff-ng.org/.</p>
