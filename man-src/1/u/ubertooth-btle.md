---
title: "ubertooth-btle(1)"
name: "ubertooth-btle"
section: "1"
letter: "u"
url: "/docs/linux/man/1-ubertooth-btle/"
description: "ubertooth-btle – Bluetooth Low Energy (BLE) sniffing and more"
---

<p>ubertooth-btle – Bluetooth Low Energy (BLE) sniffing and more</p> <h2>SYNOPSIS</h2>
<pre><code>ubertooth-btle -f [-A 37|38|39] [-r output.pcapng]</code></pre><h2>DESCRIPTION</h2>
<p><b>ubertooth-btle</b> is a tool for doing Fun <b>Stuff</b>(TM) with BLE. It can do the following things:</p> <ul> <li>Sniff connections</li> <li>Interfere with connections</li> <li>Send advertising packets (experimental)</li>
</ul> <p>Sniffing connections is the most robust feature supported by <b>ubertooth-btle</b>. It has two primary modes of operation: follow mode and promiscuous mode.</p>
<p>Follow mode is the preferred mode for general use. In this mode, Ubertooth will listen on one of three advertising channels waiting for a BLE connection to be established. When a connection is established, Ubertooth will hop along the data channels, passively capturing the data sent between the central and peripheral. After the connection terminates, Ubertooth will return to the advertising channel and wait for another connection.</p>
<p>No-follow mode is similar to follow mode, but it only logs advertising packets and will not follow connections as they are established.</p>
<p>Promiscuous mode is an experimental mode for sniffing connections after they have already been established. This mode can be used to sniff long-lived connections.</p>
<p>When sniffing, Ubertooth can only operate in either follow mode or promiscuous mode, but not both at the same time. If you are unsure which mode to use, use follow mode.</p>
<p>By default, Ubertooth will follow any connection it observes. You can limit this to following a specific Bluetooth Address (BD ADDR) using the <b>-t</b> command line flag. For example, the following command will only sniff connections where the central or peripheral's BD ADDR is <b>22:44:66:88:AA:CC</b>:</p>
 <pre>ubertooth-btle -f -t22:44:66:88:AA:CC</pre> <p><b>-t</b> can also take a mask length in CIDR-like notation. Masks can be between 1 and 48 bits long, with a 48 bit mask matching the entire address. Using a /24 mask will filter on just the OUI. For example, to limit sniffing to just TI devices with the OUI 00:1A:7D, use the following:</p>
 <pre>ubertooth-btle -t 00:1A:7D:00:00:00/24</pre> <p>Filters persist until they are explicitly cleared or the system restarts (either via <b>ubertooth-util -r</b> or unplug/replug). To clear a filter, use the special filter <b>none</b>. Example:</p>
 <pre>ubertooth-btle -t none</pre> <p>When filtering, previous versions of the firmware would still log all advertising packets but only follow connections based on the filter parameters. As of 2018-06-R1, advertising packets that do not match the filter are dropped.</p>
<p>In all sniffing modes, Ubertooth can log data to PCAP or PcapNG with a variety of pseudoheaders. The recommended logging format is PcapNG (<b>-r</b>) or PCAP with LE Pseudoheader (<b>-q</b>). For compatibility with crackle (see [USING WITH CRACKLE][]), use PCAP with PPI (<b>-c</b>).</p>
<p>Interfering with connections is a feature for causing intentional interference with newly established or long-lived connections. When this attack succeeds, the BLE connection between the central and peripheral will be terminated. Pair the <b>-i</b> or <b>-I</b> flag with <b>-f</b> to interfere with new connections or <b>-p</b> to interfere with long-lived connections. Note that causing intentional interference may be illegal in your jurisdiction. Check your local laws before using this feature.</p>
<p>Finally, <b>ubertooth-btle</b> supports transmitting advertising packets with a specified BD ADDR. This feature, referred to as faux slave mode, is experimental and may not function as intended. Use at your own risk.</p> <h2>EXAMPLES</h2>
<p>Sniff all connections on advertising channel 38, logging all data to PcapNG:</p>
 <pre>ubertooth-btle -f -A 38 -r log.pcapng</pre> <p>Log advertising packets without following connections:</p>
 <pre>ubertooth-btle -n</pre> <p>Interfere with connections recovered with promiscuous mode:</p>
 <pre>ubertooth-btle -p -I</pre> <p>Send advertising packets using BD ADDR <b>22:44:66:88:AA:CC</b>:</p>
 <pre>ubertooth-btle -s22:44:66:88:AA:CC</pre> <h2>OPTIONS</h2> <dl> 
<dt>•</dt> 
<dd><b>-h</b> : Displays help message</dd>
</dl> <p>Major modes:</p> <ul> <li><b>-f</b> : Follow mode: sniff connections as they are established</li> <li><b>-n</b> : No-follow mode: log advertising packets but don't follow connections</li> <li><b>-p</b> : Promiscuous mode: sniff already-established connections</li> <li><b>-s&lt;BD ADDR&gt;</b> : Inject advertising packets using specified BD ADDR</li>
</ul> <p>Interference (pair with <b>-f</b> or <b>-p</b>):</p> <ul> <li><b>-i</b> : Interfere with one connection and return to idle</li> <li><b>-I</b> : Interfere continuously with many connections</li>
</ul> <p>Filtering:</p> <dl> 
<dt>•</dt> 
<dd><b>-t&lt;BD ADDR&gt;</b> : Limit connection following and interference in follow mode to the specified BD ADDR</dd>
</dl> <p>Logging:</p> <ul> <li><b>-r &lt;output.pcapng&gt;</b> : Log to PcapNG (preferred)</li> <li><b>-q &lt;output.pcap&gt;</b> : Log to PCAP with <b>DLT_BLUETOOTH_LE_LL_WITH_PHDR</b></li> <li><b>-c &lt;output.pcap&gt;</b> : Log to PCAP with PPI (for compatibility with <b>crackle</b>(1))</li>
</ul> <p>Miscellaneous:</p> <ul> <li><b>-A &lt;37|38|39&gt;</b> : Which advertising channel to use in follow mode (default: 37)</li> <li><b>-a[address]</b> : Get or set access address in promiscuous mode</li> <li><b>-v[01]</b> : Get or set CRC verification (default: 0)</li> <li><b>-x&lt;0-32&gt;</b> : Allow n access address violations (default: 32). Filtering occurs on host.</li>
</ul> <p>Data source:</p> <dl> 
<dt>•</dt> 
<dd><b>-U&lt;0-7&gt;</b> : Which Ubertooth to use</dd>
</dl> <h2>USING WITH CRACKLE</h2>
<p><b>crackle</b> is a tool for cracking the BLE key exchange and decrypting encrypted data. To capture data for use with <b>crackle</b>, sniff connections in follow mode using <b>-f</b> and log data to PCAP/PPI using <b>-c</b>. Example:</p>
 <pre>ubertooth-btle -f -c crack.pcap</pre> <p>Refer to <b>crackle</b> documentation for further details.</p> <h2>SEE ALSO</h2>
<p><b>crackle</b>(1): ⟨https://github.com/mikeryan/crackle⟩</p> <h2>COPYRIGHT</h2>
<p><b>ubertooth-btle</b> is Copyright (C) 2012-2018 Mike Ryan. This tool is released under the GPLv2. Refer to COPYING for further details.</p>
