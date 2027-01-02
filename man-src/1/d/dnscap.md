---
title: "dnscap(1)"
name: "dnscap"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dnscap/"
description: "dnscap – DNS network traffic capture utility"
---

<p>dnscap – DNS network traffic capture utility</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>dnscap</code></td> <td>[<b>-?VbNpd1g6fTIySMD</b>] [<b>-o</b> <i>option=value</i>] [<b>-i</b> <i>if</i>] [<b>-r</b> <i>file</i>] [<b>-l</b> <i>vlan</i>] [<b>-L</b> <i>vlan</i>] [<b>-u</b> <i>port</i>] [<b>-m</b> <i>[qun]</i>] [<b>-e</b> <i>[nytfsxir]</i>] [<b>-h</b> <i>[ir]</i>] [<b>-s</b> <i>[ir]</i>] [<b>-a</b> <i>host</i>] [<b>-z</b> <i>host</i>] [<b>-A</b> <i>host</i>] [<b>-Z</b> <i>host</i>] [<b>-Y</b> <i>host</i>] [<b>-w</b> <i>base</i>] [<b>-W</b> <i>suffix</i>] [<b>-k</b> <i>cmd</i>] [<b>-t</b> <i>lim</i>] [<b>-c</b> <i>lim</i>] [<b>-C</b> <i>lim</i>] [<b>-x</b> <i>pat</i>] [<b>-X</b> <i>pat</i>] [<b>-B</b> <i>datetime</i>] [<b>-E</b> <i>datetime</i>] [<b>-U</b> <i>str</i>] [<b>-q</b> <i>num|str</i>] [<b>-Q</b> <i>num|str</i>] [<b>-P</b> <i>plugin.so ...</i>]</td> </tr>
</table><table> <tr> <td><code>dnscap</code></td> <td><b>-g</b> ...</td> </tr>
</table><table> <tr> <td><code>dnscap</code></td> <td><b>-w</b> ...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>dnscap</b> is a network capture utility designed specifically for DNS traffic. It normally produces binary data in <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) format, either on standard output or from files. This utility is similar to <b>tcpdump</b>(1), but has finer grained packet recognition tailored to DNS transactions and protocol options. <b>dnscap</b> is expected to be used for gathering continuous research or audit traces.</p> <h2>OPTIONS</h2>
<p><b>dnscap</b> has a large array of command line options and extended options (<b>-o</b> <i>option=value</i>), and to make it easier to understand their usage they are categorized.</p>
<ul> <li><i>GENERIC</i> section shows how to display help and version, and enable debugging.</li> <li><i>RUNTIME</i> section handles sandbox, privileges, start/stop and other runtime actions.</li> <li><i>INPUT</i> section deals with what interface to capture on, how to do it or if you want to read from a file.</li> <li><i>OUTPUT</i> section gives you options to do packet dumps, or get a diagnostic output, and to set limits or run external actions on intervals.</li> <li><i>NETWORK</i> section tweaks how and what is captured on the network and the individual layers.</li> <li><i>DNS</i> section lets you do filtering and modifications on the DNS message, along with pattern matching on the domain names.</li> <li>Lastly, <i>PLUGINS</i> section gives you an overview on how <b>dnscap</b> can be extended by plugins and which plugins are bundled.</li>
</ul>
<p>The only required options are <b>-g</b> and <b>-w</b>, at least one of them must be supplied to run.</p>
<p>If neither <b>-r</b> or <b>-i</b> is used then the default is to capture on the first or all interfaces (depends on system, see <b>-i</b> for more information).</p> <h3>GENERIC</h3>
<dl> 
<dt><b>-?</b></dt> 
<dd>Display short form help text about command line options and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version and exit.</dd> 
<dt><b>-d</b></dt> 
<dd>Tells a verbose story of options and patterns chosen, files opened, and so on. Multiple <b>-d</b> options can be given to increase verbosity and frequency of trace messages.</dd>
</dl> <h3>RUNTIME</h3>
<dl> 
<dt><b>-y</b></dt> 
<dd>Enable Linux seccomp-bpf sandbox if available (compile option).</dd> 
<dt><b>-b</b></dt> 
<dd>Run in background as daemon and drop privileges, using <i>set*uid()</i>, <i>set*gid()</i> functions, unless options <b>-N</b> is given or only reading from files.</dd> 
<dt><b>-o pid_file</b><i>=...</i></dt> 
<dd>Specify the file to write the PID to when running as a daemon (default none).</dd> 
<dt><b>-o user</b><i>=...</i></dt> 
<dd>Specify the user to drop privileges to (default nobody).</dd> 
<dt><b>-o group</b><i>=...</i></dt> 
<dd>Specify the group to drop privileges to (default nobody).</dd> 
<dt><b>-N</b></dt> 
<dd>Do not attempt to drop privileges, this is implicit if only reading offline pcap files.</dd> 
<dt><b>-S</b></dt> 
<dd>Print stats counters on standard error when closed the packet dump file (see <b>-w</b>).</dd> 
<dt><b>-B </b><i>datetime</i></dt> 
<dd>Start collecting at a specific time. <i>datetime</i> should be specified as &quot;YYYY-MM-DD HH:MM:SS&quot;. The program will <b><a href="/docs/linux/man/3-sleep/">sleep</a></b>(3) until the start time, or it will skip all packets related to an earlier time if used with an offline <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) file, and then begin capturing/processing packets.</dd> 
<dt><b>-E </b><i>datetime</i></dt> 
<dd>Stop collecting at a specific time. <i>datetime</i> should be specified as &quot;YYYY-MM-DD HH:MM:SS&quot;. <b>dnscap</b> will exit when it sees a packet (live or offline <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) file) with timestamp greater or equal to it.</dd>
</dl> <h3>INPUT</h3>
<dl> 
<dt><b>-r </b><i>file</i></dt> 
<dd>Select an offline <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) file produced by this utility or by <b>tcpdump</b>(1) (or simiar tools) as the input packet source. Can be given as &quot;-&quot; to indicate standard input. <p>Supports reading compressed PCAPs based on file extension, see below for list of recognized extensions.</p> </dd> 
<dt><b>-o </b><i>override_compress_extension=ext</i></dt> 
<dd>Override which compression backend to use when decompressing the PCAP file. <p>Supported compression extensions: gz, xz, lz4, zst, bz2</p> </dd> 
<dt><b>-i </b><i>if</i></dt> 
<dd>Select an interface to be monitored. <p>On BSD systems, the default is the first interface that was configured at system boot time.</p> <p>On Linux systems, the default might be to monitor all interfaces but most commonly it will also capture on the first interface. This depends on the libpcap version.</p> <p>If you want to make sure you're capturing on all interfaces then use the special &quot;any&quot; or &quot;all&quot; (depends on system).</p> <p>Can be specified more than once to select multiple interfaces, this will cause output to be interleaved from all selected interfaces.</p> </dd> 
<dt><b>-p</b></dt> 
<dd>Asks that the interface not be put into promiscuous mode. Note that even without this option, the interface could be in promiscuous mode for some other reason.</dd> 
<dt><b>-M</b></dt> 
<dd>Enable monitor mode on interfaces.</dd> 
<dt><b>-D</b></dt> 
<dd>Enable immediate mode on interfaces. <p>Option <b>-p</b>, <b>-M</b> and <b>-D</b> are libpcap specific options, see <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) for more information on their meaning.</p> </dd> 
<dt><b>-o </b><i>pcap_buffer_size=num</i></dt> 
<dd>Set the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) buffer size to <i>num</i> bytes when capturing packets. This can be used to increase the buffer so that packets are not missed/dropped while processing or rotating packet dumps.</dd> 
<dt><b>-o </b><i>use_layers=yes</i></dt> 
<dd>Enable pcap-thread layers, this will let pcap-thread parse the network layers and call back with UDP, TCP or ICMP traffic. <p>This options is required for IP defragmentation (see <b>-o </b><i>defrag_ipv4=yes</i> and <b>-o</b> <i>defrag_ipv6=yes</i>), TCP reassembly (see <b>-o</b> <i>reassemble_tcp=yes</i>) and parsing ongoing TCP sessions (see <b>-o</b> <i>parse_ongoing_tcp=yes</i>).</p> </dd>
</dl> <h3>OUTPUT</h3>
<p>For details on the diagnostic output and the different dump formats that exists, please see OUTPUT FORMATS below. Some formats have their own extended options, these are also listed in that section.</p>
<dl> 
<dt><b>-o </b><i>dump_format=format</i></dt> 
<dd>Specify the output <i>format</i> to use. Default is <i>pcap</i>.</dd> 
<dt><b>-g</b></dt> 
<dd>Produce diagnostic output to standard error, showing the presentation form of DNS messages which passed through all of the filters. If <b>-w</b> is also used, then every message will be dumped in both binary and presentation form.</dd> 
<dt><b>-w </b><i>base</i></dt> 
<dd>Dump the captured packets to successive binary files in <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) format with DLT_RAW datalink type. Each file will have a name like &quot;%s.%s.%06u&quot; where the first %s is <i>base</i>, second %s is the time as hours, minutes and seconds (%H%M%S), and %06u is the microseconds. The argument &quot;-&quot; may be given to send the binary output to standard output. <p>By default, <b>dnscap</b> will close its packet dump file only when interrupted. You can change that behavior with options <b>-t</b>, <b>-c</b>, and <b>-C</b>.</p> </dd> 
<dt><b>-W </b><i>suffix</i></dt> 
<dd>The provided suffix is added to the dump file name, e. g.: &quot;.pcap&quot;. If the suffix ends with &quot;.gz&quot; then files will be automatically gzip compressed. If gzip compression is requested but not supported (i.e. because of lack of system support) an error will be generated.</dd> 
<dt><b>-1</b></dt> 
<dd>Flush the output after every packet. Mostly this is useful when the packet dump is standard output, and has been piped to <b>tcpdump</b>(1).</dd> 
<dt><b>-t </b><i>lim</i></dt> 
<dd>Set a time interval, specified in seconds. When writing to a file, the packet dump file will be closed and reopened (creating a new dump file) when time() % <i>lim</i> is zero. Note that the first file will usually be shorter than <i>lim</i> seconds. If the packet dump file is standard output or if <b>-g</b> is used, then <b>dnscap</b> will exit after the first interval.</dd> 
<dt><b>-c </b><i>lim</i></dt> 
<dd>Set a size limit, measured in packets. When writing to a file, the packet dump file will be closed when <i>lim</i> number of packets has been written. If option <b>-k</b> is <i>not used</i> (see below) or the packet dump file is standard output, or if <b>-g</b> is used, then <b>dnscap</b> will exit after reaching the limit.</dd> 
<dt><b>-C </b><i>lim</i></dt> 
<dd>Set a size limit, measured in (uncompressed) bytes. When writing to a file, the packet dump file will be closed when <i>lim</i> number of bytes (or larger then) has been written. If option <b>-k</b> is <i>not used</i> or the packet dump file is standard output, or if <b>-g</b> is used, then <b>dnscap</b> will exit after reaching the limit. <p>When using the above options <b>-t</b>, <b>-c</b>, and <b>-C</b> together, the order of applying them are <i>1)</i> time interval, <i>2)</i> number of packets and <i>3)</i> number of bytes.</p> </dd> 
<dt><b>-k </b><i>cmd</i></dt> 
<dd>After each dump file specified by <b>-w</b> is closed, this command will be executed in a non-blocking subprocess with the file name as its one argument. This can be used to submit the finished file to other processing systems. <p>If this option is used together with <b>-c</b> or <b>-C</b> and the output is a packet dump file, then it will be reopened (creating a new dump file) before continuing.</p> </dd>
</dl> <h3>NETWORK</h3>
<dl> 
<dt><b>-U </b><i>str</i></dt> 
<dd>Append &quot;and <i>str</i>&quot; to the BPF/pcap filter.</dd> 
<dt><b>-o </b><i>bpf_hosts_apply_all=yes</i></dt> 
<dd>This changes the BPF generation so that any host restriction will come after ICMP, fragments, ports or DNS section to allow it to apply for ICMP and fragments also. The default behavior is to only apply hosts to the ports or DNS section.</dd> 
<dt><b>-6</b></dt> 
<dd>Used to suppress the use of packet filter patterns that cause problems when processing IPv6 packets. As of version 2.0.0 this option is deprecated and filters have been reworked to only match IPv4 packets, IPv6 filtering are processed at a higher level.</dd> 
<dt><b>-f</b></dt> 
<dd>Selects fragments (which could include unrelated flows since fragments do not contain port numbers), and includes fragments in the binary output. Necessary if you intend to do IP Reassembly. Note that all fragments will be collected, not just those using the DNS port number, since fragments don't have port numbers. Beware this option if you also handle a lot of NFS traffic.</dd> 
<dt><b>-T</b></dt> 
<dd>Selects TCP packets. SYN, FIN, and RST packets are collected if they pass the layer 2, port, and host filters (although hosts need not be in the correct direction); they are not tested against filter options that require a DNS header such as <b>-m</b>, <b>-s</b>, or <b>-e</b>. All DNS messages in the stream is captured if it passes all filter options. <p>Each TCP packet with payload will be tagged as DNS, unless <b>-o </b><i>reassemble_tcp=yes</i> is used, with the support of having the DNS length arrive before the message in an own packet. Ongoing TCP connections can be inspected by using <b>-o</b> <i>parse_ongoing_tcp=yes</i>. TCP packets are processed as they arrive so missing, unaligned data or DNS message split over multiple packets will produce parsing errors. Using extended option <b>-o </b><i>allow_reset_tcpstate=yes</i> may allow <b>dnscap</b> to recover from these scenarios.</p> </dd> 
<dt><b>-I</b></dt> 
<dd>Select ICMP and ICMPv6 packets.</dd> 
<dt><b>-l </b><i>vlan</i></dt> 
<dd>Captures only 802.1Q encapsulated packets, and selects specific vlans to be monitored. Can be specified more than once to select multiple vlans. VLAN id 4095 can be used to specify all vlans.</dd> 
<dt><b>-L </b><i>vlan</i></dt> 
<dd>Captures 802.1Q encapsulated packets matching the specified vlans AND packets without VLAN tags. Can be specified more than once to select multiple vlans. VLAN id 4095 can be used to specify all vlans.</dd> 
<dt><b>-u </b><i>port</i></dt> 
<dd>Capture only packets on this UDP port, and treat as DNS traffic. The default port is 53. Note that there is no way to select multiple UDP ports, as would be necessary to capture both DNS (port 53) and mDNS (port 5353) traffic.  </dd> 
<dt><b>-o </b><i>defrag_ipv4=yes</i></dt> 
 
<dt><b>-o </b><i>defrag_ipv6=yes</i></dt> 
<dd>Enable IPv4/IPv6 defragmentation in pcap-thread, requires <b>-o</b> <i>use_layers=yes</i>. <p>When enabled, the following options are also available:</p> </dd>
</dl> <dl> 
<dt><b>-o </b><i>max_ipv4_fragments=num</i></dt> 
<dd>Set the maximum fragmented IPv4 packets (<i>num</i>) to track for reassembly, if the limit is reach then all other fragmented packets will not be reassembled.</dd> 
<dt><b>-o </b><i>max_ipv4_fragments_per_packet=num</i></dt> 
<dd>Set the maximum fragments (<i>num</i>) per tracked IPv4 packet to keep for reassembly.</dd> 
<dt><b>-o </b><i>max_ipv6_fragments=num</i></dt> 
<dd>Set the maximum fragmented IPv6 packets (<i>num</i>) to track for reassembly, if the limit is reach then all other fragmented packets will not be reassembled.</dd> 
<dt><b>-o </b><i>max_ipv6_fragments_per_packet=num</i></dt> 
<dd>Set the maximum fragments (<i>num</i>) per tracked IPv6 packet to keep for reassembly.</dd>
</dl> <dl> 
<dt><b>-o </b><i>parse_ongoing_tcp=yes</i></dt> 
<dd><b>dnscap</b> will normally not look at TCP unless it sees the start of it. This enables state tracking when a new TCP stream is found but no SYN/ACK has been seen. Each TCP packet with payload will be tagged as DNS.</dd> 
<dt><b>-o </b><i>allow_reset_tcpstate=yes</i></dt> 
<dd>Allow the TCP state to be reseted, this is used in diagnostic output and plugins when parsing the DNS in a TCP packet fails to try and recover from missing or unaligned data.</dd> 
<dt><b>-o </b><i>reassemble_tcp=yes</i></dt> 
<dd>Enable reassembly of TCP packets, this will not parse each packet as an own DNS message but will store TCP segments until they can be reassembled. It will expect the DNS message length to come first and then wait for the full length of data to arrive until passing to outputs and plugins. <p>Since the number of saved segments are limited and fixed, if the TCP steam becomes corrupt then processing may stop. Recovering from this can be done by enabling which will reset state and free all saved segments to try and start over.</p> </dd> 
<dt><b>-o </b><i>reassemble_tcp_faultreset=num</i></dt> 
<dd>This controls the number of faults (<i>num</i>) that can happen before the state is reseted (as described above), faults are if the segments buffer are full or if the sequence is outside the TCP window. The default is zero which means it will reset the state as soon as the segment buffer is full.</dd> 
<dt><b>-o </b><i>reassemble_tcp_bfbparsedns=yes</i></dt> 
<dd>Enable an additional layer (experimental) of reassembly that uses LDNS to parse the payload before accepting it. If the DNS is invalid it will move 2 bytes within the payload and treat it as a new payload, taking the DNS length again and restart the process.</dd>
</dl> <h3>DNS</h3>
<dl> 
<dt><b>-m </b><i>[qun]</i></dt> 
<dd>Capture only messages of designated types; <i>q</i>uery, <i>u</i>pdate, and <i>n</i>otify). Multiple types can be given at the same time, for example <b>-m qn</b> will select query and notify messages. Multiple <b>-m</b> can not be used to specify multiple types. Default is query.</dd> 
<dt><b>-e </b><i>[nytfsxir]</i></dt> 
<dd>Among responses, consider nonzero DNS TC or DNS RCODE to indicate an error, and select only responses which do not have (<i>n</i>), or which have (<i>y</i>), these conditions. If both non-error and error responses are to be selected, specify both the <i>n</i> and <i>y</i> options here. <p>To be more specific, use one or more condition-specific options, as follows:</p> </dd>
</dl> <dl> 
<dt><b>n</b></dt> 
<dd>no error</dd> 
<dt><b>y</b></dt> 
<dd>some error</dd> 
<dt><b>t</b></dt> 
<dd>truncated response (TC bit)</dd> 
<dt><b>f</b></dt> 
<dd>format error (rcode 1)</dd> 
<dt><b>s</b></dt> 
<dd>server failure (rcode 2)</dd> 
<dt><b>x</b></dt> 
<dd>no such name (rcode 3)</dd> 
<dt><b>i</b></dt> 
<dd>not implemented (rcode 4)</dd> 
<dt><b>r</b></dt> 
<dd>refusal (rcode 5)</dd>
</dl> <dl> 
<dt><b>-h </b><i>ir</i></dt> 
<dd>Hide <i>i</i>nitiator or <i>r</i>esponder of each captured transaction. Hiding an initiator means wiping out the address and port number. Hiding a responder means to wipe out the address only. This wiping occurs on the copy of the packet sent to the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) dump output, and both the IP and UDP checksums will be recomputed in that case.</dd> 
<dt><b>-s </b><i>ir</i></dt> 
<dd>Select messages which are <i>i</i>nitiations and/or <i>r</i>esponses. This is done by checking the DNS header flag QR and source/destination port against the DNS port (see <b>-u</b>). Default is both.</dd> 
<dt><b>-a </b><i>host</i></dt> 
<dd>Capture only transactions having these initiators. Can be specified more than once to select multiple initiators. If a host name is used, then all of that host's addresses whether IPv4 or IPv6 are added to the recognition pattern.</dd> 
<dt><b>-z </b><i>host</i></dt> 
<dd>Capture only transactions having these responders. Can be specified more than once to select multiple responders. If a host name is used, then all of that host's addresses whether IPv4 or IPv6 are added to the recognition pattern.</dd> 
<dt><b>-A </b><i>host</i></dt> 
<dd>Capture only transactions NOT having these initiators.</dd> 
<dt><b>-Z </b><i>host</i></dt> 
<dd>Capture only transactions NOT having these responders.</dd> 
<dt><b>-Y </b><i>host</i></dt> 
<dd>Drop responses having these responders. Similar to <b>-Z</b> in spirit. However, <b>-Y</b> applies only to responses and does not cause any additions to the BPF filter string.</dd> 
<dt><b>-x </b><i>pat</i></dt> 
<dd>If one or more <b>-x</b> options are provided, then DNS messages will only be selected if the printable representation of the QNAME or any RR matches at least one of the provided <i>pat</i> patterns.</dd> 
<dt><b>-X </b><i>pat</i></dt> 
<dd>If one or more <b>-X</b> options are provided, then DNS messages matching these patterns will not be selected. <p>If both options are used then the message must first be matched by <b>-x</b> and then not matched by all <b>-X</b> regex. See <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3) and <b><a href="/docs/linux/man/7-re_format/">re_format</a></b>(7) for more information about extended regular expression syntax.</p> </dd> 
<dt><b>-q </b><i>num|str</i></dt> 
<dd>Only select DNS messages where QTYPE matches the specified type. Can not be used together with <b>-Q</b>.</dd> 
<dt><b>-Q </b><i>num|str</i></dt> 
<dd>Only select DNS messages where QTYPE does not matches the specified type. Can not be used together with <b>-q</b>.</dd>
</dl> <h3>PLUGINS</h3>
<dl> 
<dt><b>-P </b><i>/path/to/plugin.so ...</i></dt> 
<dd>Load and use the specified plugin, full path to plugin must be supplied. Any options given after this are sent to the plugin. <p>Once a double dash, &quot;--&quot;, is encountered after <b>-P</b>, processing of the command line options will go back to <b>dnscap</b>.</p> <p>Using this you can chain and use multiple plugins at once:</p>  <pre>  -P /path/to/plugin_one.so -a opt -- -P /path/to/plugin_two.so -b opt
    </pre> <p>To show the plugins option help, run it with <b>-?</b>:</p>  <pre>  -P /path/to/plugin_one.so -?
    </pre> <p>Plugins are loaded, executed and given the packets to process in the order given on command line.</p> <p>These bundled plugins are installed in /usr/lib/aarch64-linux-gnu/dnscap:</p> </dd>
</dl> <dl> 
<dt><b>anonaes128.so</b></dt> 
<dd>Anonymize IP addresses using AES128.</dd> 
<dt><b>anonmask.so</b></dt> 
<dd>Pseudo-anonymize IP addresses by masking them.</dd> 
<dt><b>asudp.so</b></dt> 
<dd>Rewrites outgoing packet, takes the DNS and constructs UDP packets, can be used together with layers and reassembling/defrag'ing packets.</dd> 
<dt><b>cryptopan.so</b></dt> 
<dd>Anonymize IP addresses using an extension to Crypto-PAn (College of Computing, Georgia Tech) made by David Stott (Lucent).</dd> 
<dt><b>cryptopant.so</b></dt> 
<dd>Anonymize IP addresses using cryptopANT, a different implementation of Crypto-PAn made by the ANT project at USC/ISI.</dd> 
<dt><b>eventlog.so</b></dt> 
<dd>Output DNS activity as log events, including IP addresses from query responses.</dd> 
<dt><b>ipcrypt.so</b></dt> 
<dd>Anonymize IP addresses using ipcrypt create by Jean-Philippe Aumasson.</dd> 
<dt><b>pcapdump.so</b></dt> 
<dd>Dump DNS into a PCAP with some filtering options.</dd> 
<dt><b>royparse.so</b></dt> 
<dd>Splits a PCAP into two streams; queries in PCAP format and responses in ASCII format.</dd> 
<dt><b>rssm.so</b></dt> 
<dd>Root Server Scaling Measurement plugin.</dd> 
<dt><b>rzkeychange.so</b></dt> 
<dd>RFC8145 key tag signal collection and reporting plugin.</dd> 
<dt><b>txtout.so</b></dt> 
<dd>Dump DNS as one-line text.</dd>
</dl> <h2>OUTPUT FORMATS</h2>
<p>Beside diagnostic and PCAP output, other output formats might be available depending on compile time support.</p>
<p>Recognized formats are:</p>
<dl> 
<dt><b>cbor</b></dt> 
<dd>Uses tinycbor library to write CBOR objects that are based on DNS-in-JSON draft by Paul Hoffman.</dd> 
<dt><b>cds</b></dt> 
<dd>CBOR DNS Stream format, see <i>https://github.com/DNS-OARC/dnscap/blob/master/CBOR_DNS_STREAM.md</i> for details and below for all extended options related to this format.</dd> 
<dt><b>pcap</b></dt> 
<dd>This uses the pcap library to output the captured DNS packets. (default)</dd> 
<dt><b>tcpdns</b></dt> 
<dd>This format outputs the DNS as a TCP stream, first 16bit size (network order) then the DNS message. This output is compatible with <i>dnsperf -B</i>.</dd> 
<dt><b>diagnostic</b></dt> 
<dd>This is the output produced by <b>-g</b>, and is meant to be parse-able. It is broken up into multiple lines with a backslash at the end to indicate that the line continues on the next. <p>First line contains packet and capturing information:</p>  <pre>  [&lt;pktsize&gt;] &lt;date&gt; &lt;timestamp&gt; [&lt;pktnum&gt; &lt;file|interface&gt; &lt;vlanid&gt;]
    </pre> <p>Second line shows IP information or if the packet is a fragment:</p>  <pre>  [&lt;srcip&gt;].&lt;srcport&gt; -&gt; [&lt;dstip&gt;].&lt;dstport&gt;
    </pre> <pre>  ;: [&lt;srcip&gt;] -&gt; [&lt;dstip&gt;] (frag)
    </pre> <p>If the packet contains DNS information then the next line will show the DNS header information:</p>  <pre>  dns &lt;opcode&gt;,&lt;rcode&gt;,&lt;id&gt;,&lt;flags&gt;
    </pre> <p>Next are the 4 sections of the DNS, each section is prefixed by the number of records and each record and section are separated by space. Below are a few example, first is just a query, second has just one answer and the last has also authority and additional records.</p>  <pre>  1 example.com.,IN,A 0 0 0
    </pre>  <pre>  1 example.com.,IN,A \
  1 example.com.,IN,A,47,127.0.0.1 0 0
    </pre>  <pre>  1 example.com.,IN,A \
  1 example.com.,IN,A,263,127.0.0.1 \
  4 example.com.,IN,NS,157794,ns1.example.com. \
  example.com.,IN,NS,157794,ns4.example.com. \
  example.com.,IN,NS,157794,ns3.example.com. \
  example.com.,IN,NS,157794,ns2.example.com. \
  4 ns2.example.com.,IN,A,157794,127.0.0.1 \
  ns1.example.com.,IN,A,331796,127.0.0.1 \
  ns3.example.com.,IN,A,157794,127.0.0.1 \
  ns4.example.com.,IN,A,157794,127.0.0.1
    </pre> <p>Each DNS record contains the following:</p>  <pre>  &lt;fqdn&gt;,&lt;class&gt;,&lt;type&gt;[,&lt;ttl&gt;[,&lt;additional information&gt;]]
    </pre> <p>Note; comma characters in <b>fqdn</b> will be quoted with a backslash, for example:</p>  <pre>  1 exam\,ple.com.,IN,A 0 0 0
    </pre> <p>Additional information will be displayed for SOA, A, AAAA, MX, NS, PTR, CNAME and OPT records containing EDNS0.</p> </dd>
</dl> <h3>CBOR</h3>
<dl> 
<dt><b>-o </b><i>cbor_chunk_size=bytes</i></dt> 
<dd>Specify the number of <i>bytes</i> of CBOR to construct before flushing the output, must be a non zero positive number.</dd>
</dl> <h3>CBOR DNS STREAM (CDS)</h3>
<dl> 
<dt><b>-o </b><i>cds_cbor_size=bytes</i></dt> 
<dd>Number of <i>bytes</i> of memory to use before flushing to file.</dd> 
<dt><b>-o </b><i>cds_message_size=bytes</i></dt> 
<dd>Number of <i>bytes</i> of memory to use for each DNS packet.</dd> 
<dt><b>-o </b><i>cds_max_rlabels=num</i></dt> 
<dd>Number of labels (<i>num</i>) to keep in the reverse label index.</dd> 
<dt><b>-o </b><i>cds_min_rlabel_size=num</i></dt> 
<dd>The minimum size of a label (<i>num</i>) to be able to use the reverse label index.</dd> 
<dt><b>-o </b><i>cds_use_rdata_index=yes</i></dt> 
<dd>Use the resource data index, default is no.</dd> 
<dt><b>-o </b><i>cds_rdata_index_min_size=num</i></dt> 
<dd>The minimum size of the data (<i>num</i>) to be able to use the resource data index.</dd> 
<dt><b>-o </b><i>cds_use_rdata_rindex=yes</i></dt> 
<dd>Use the resource data reverse index, default is no.</dd> 
<dt><b>-o </b><i>cds_rdata_rindex_size=num</i></dt> 
<dd>Number of resource data (<i>num</i>) to keep in the resource data reverse index.</dd> 
<dt><b>-o </b><i>cds_rdata_rindex_min_size=num</i></dt> 
<dd>The minimum size of the data (<i>num</i>) to be able to use the resource data reverse index.</dd>
</dl> <h2>EXAMPLES</h2>
<p>In <b>dnscap</b>'s simplest form, the output can be piped to <b>tcpdump</b>(1) as in:</p>

<pre>  dnscap -w - | tcpdump -r -
</pre>
<p>You can safely add the <b>-d</b> option since the diagnostic output resulting from <b>-d</b> goes to standard error rather than standard output.</p>
<p>The more interesting use for <b>dnscap</b> is long term or continuous data collection. Assuming a shell script called <i>dnscap-upload</i> whose function is to transfer a <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) format file to an analytics system and then remove the local copy of it, then a name server operating system startup could invoke <b>dnscap</b> for continuous DNS auditing using a command like:</p>

<pre>  dnscap -m qun -h i -z f.root-servers.net \
         -w /var/local/dnscaps/f-root -t 1800 \
         -k /usr/local/sbin/dnscap-upload
</pre>
<p>This will capture all query, update and notify messages where the responder is f.root-servers.net and the initiators will be hidden. The dump files will be saved in /var/local/dnscaps/ on a 30 minute (1800 seconds) interval. After each interval the <i>dnscap-upload</i> script will be executed.</p>
<p>A bizarre but actual example which combines almost all features of <b>dnscap</b> is:</p>

<pre>  dnscap -d -w - -1 -i em0 -l 0 -x ^7 | \
    dnscap -d -r - -X spamhaus -g -l 0
</pre>
<p>Here, we're looking for all messages having a QNAME or RR beginning with the decimal digit &quot;7&quot;, but we don't want to see anything containing &quot;spamhaus&quot;. The interface is tagged, and since only one interface is selected, the output stream from the first <b>dnscap</b> will also be tagged, thus we need <b>-l </b><i>0</i> on both <b>dnscap</b> commands.</p> <h2>COMPATIBILITY NOTES</h2>
<p>If <b>dnscap</b> produces no output, it's probably due to some kind of bug in the kernel's <b><a href="/docs/linux/man/4-bpf/">bpf</a></b>(4) module or in the <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3) library.</p>
<p>You may need the <b>-l </b><i>0</i> , <b>-l </b><i>4095</i> or <b>-L </b><i>4095</i> options.</p>
<p>To diagnose &quot;no output&quot;, use the <b>-d</b> and <b>-g</b> options to find out what BPF program is being internally generated, and then cut/paste this BPF program and use <b>tcpdump</b>(1) to see if it likewise produces no output.</p>
<p>You can also run <b>tcpdump</b>(1) with <b>-e</b> to see the link-level headers in order to see if the traffic is encapsulated.</p> <h2>SEE ALSO</h2>
<p><b>tcpdump</b>(1), <b><a href="/docs/linux/man/3-pcap/">pcap</a></b>(3), <b><a href="/docs/linux/man/3-regex/">regex</a></b>(3), <b><a href="/docs/linux/man/4-bpf/">bpf</a></b>(4), <b><a href="/docs/linux/man/7-re_format/">re_format</a></b>(7)</p> <h2>AUTHORS</h2>
<p><b>dnscap</b> was written by Paul Vixie (ISC) with help from Duane Wessels, Kevin Brintnall, and others too numerous to mention. It's currently maintained by Jerry Lundström, DNS-OARC.</p>

<p><i>https://www.dns-oarc.net/</i></p> <h2>BUGS</h2>
<p>For issues and feature requests please use:</p>

<p><i>https://codeberg.org/DNS-OARC/dnscap/issues</i></p>
<p>For question and help please use:</p>

<p><i>admin@dns-oarc.net</i></p>
