---
title: "2ping6(1)"
name: "2ping6"
section: "1"
letter: "2"
url: "/docs/linux/man/1-2ping6/"
description: "2ping – A bi-directional ping utility"
---

<p>2ping – A bi-directional ping utility</p> <h2>SYNOPSIS</h2>
<pre><code>2ping [options] --listen | host/IP [host/IP [...]]</code></pre><h2>DESCRIPTION</h2>
<p>2ping is a bi-directional ping utility. It uses 3-way pings (akin to TCP SYN, SYN/ACK, ACK) and after-the-fact state comparison between a 2ping listener and a 2ping client to determine which direction packet loss occurs.</p>
<p>To use 2ping, start a listener on a known stable network host. The relative network stability of the 2ping listener host should not be in question, because while 2ping can determine whether packet loss is occurring inbound or outbound relative to an endpoint, that will not help you determine the cause if both of the endpoints are in question.</p>
<p>Once the listener is started, start 2ping in client mode and tell it to connect to the listener. The ends will begin pinging each other and displaying network statistics. If packet loss occurs, 2ping will wait a few seconds (default 10, configurable with <i>--inquire-wait</i>) before comparing notes between the two endpoints to determine which direction the packet loss is occurring.</p>
<p>To quit 2ping on the client or listener ends, enter ^C, and a list of statistics will be displayed. To get a short inline display of statistics without quitting, enter ^\ or send the process a QUIT signal.</p> <h2>OPTIONS</h2>
<p>ping-compatible options (long option names are 2ping-specific):</p>
<dl> 
<dt><b>--audible, -a</b></dt> 
<dd>Audible ping.</dd> 
<dt><b>--adaptive, -A</b></dt> 
<dd>Adaptive ping. Interpacket interval adapts to round-trip time, so that effectively not more than one (or more, if preload is set) unanswered probe is present in the network. On networks with low rtt this mode is essentially equivalent to flood mode.</dd> 
<dt><b>--count=<i>count</i>, -c <i>count</i></b></dt> 
<dd>Stop after sending <i>count</i> ping requests.</dd> 
<dt><b>--flood, -f</b></dt> 
<dd>Flood ping. For every ping sent a period “.” is printed, while for ever ping received a backspace is printed. This provides a rapid display of how many pings are being dropped. If interval is not given, it sets interval to zero and outputs pings as fast as they come back or one hundred times per second, whichever is more.</dd>
</dl> <p>2ping-specific notes: Detected outbound/inbound loss responses are printed as “&gt;” and “&lt;”, respectively. Receive errors are printed as “E”. Due to the asynchronous nature of 2ping, successful responses (backspaces) may overwrite these loss and error characters.</p> <dl> 
<dt><b>--interval=<i>interval</i>, -i <i>interval</i></b></dt> 
<dd>Wait <i>interval</i> seconds between sending each ping. The default is to wait for one second between each ping normally, or not to wait in flood mode.</dd> 
<dt><b>--interface-address=<i>address</i>, -I <i>address</i></b></dt> 
<dd>Set source IP address. When in listener mode, this option may be specified multiple to bind to multiple IP addresses. When in client mode, this option may only be specified once, and all outbound pings will be bound to this source IP.</dd>
</dl> <p>2ping-specific notes: This option only takes an IP address, not a device name. Note that in listener mode, if the machine has an interface with multiple IP addresses and an request comes in via a sub IP, the reply still leaves via the interface’s main IP. So either this option – or (preferred) listening on all IPs individually via the Python “netifaces” module – must be used if you would like to respond via an interface’s sub-IP.</p> <dl> 
<dt><b>--preload=<i>count</i>, -l <i>count</i></b></dt> 
<dd>If specified, 2ping sends that many packets not waiting for reply.</dd> 
<dt><b>--pattern=<i>hex_bytes</i>, -p <i>hex_bytes</i></b></dt> 
<dd>You may specify up to 16 “pad” bytes to fill out the packets you send. This is useful for diagnosing data-dependent problems in a network. For example, <i>--pattern=ff</i> will cause the sent packet pad area to be filled with all ones.</dd>
</dl> <p>2ping-specific notes: This pads the portion of the packet that does not contain the active payload data. If the active payload data is larger than the minimum packet size (<i>--min-packet-size</i>), no padding will be sent.</p> <dl> 
<dt><b>--quiet, -q</b></dt> 
<dd>Quiet output. Nothing is displayed except the summary lines at startup time and when finished.</dd> 
<dt><b>--packetsize-compat=<i>bytes</i>, -s <i>bytes</i></b></dt> 
<dd>ping compatibility; this will set <i>--min-packet-size</i> to this plus 8 bytes.</dd> 
<dt><b>--verbose, -v</b></dt> 
<dd>Verbose output. In 2ping, this prints decodes of packets that are sent and received.</dd> 
<dt><b>--version, -V</b></dt> 
<dd>Show version and exit.</dd> 
<dt><b>--deadline=<i>seconds</i>, -w <i>seconds</i></b></dt> 
<dd>Specify a timeout, in seconds, before 2ping exits regardless of how many pings have been sent or received. Due to blocking, this may occur up to one second after the deadline specified.</dd>
</dl>
<p>2ping-specific options:</p>
<dl> 
<dt><b>--help, -h</b></dt> 
<dd>Print a synposis and exit.</dd> 
<dt><b>--ipv4, -4</b></dt> 
<dd>Limit binds to IPv4. In client mode, this forces resolution of dual-homed hostnames to the IPv4 address. (Without <i>--ipv4</i> or <i>--ipv6</i>, the first result will be used as specified by your operating system, usually the AAAA address on IPv6-routable machines, or the A address on IPv4-only machines.) In listener mode, this filters out any non-IPv4 <i>--interface-address</i> binds, either through hostname resolution or explicit passing.</dd> 
<dt><b>--ipv6, -6</b></dt> 
<dd>Limit binds to IPv6. In client mode, this forces resolution of dual-homed hostnames to the IPv6 address. (Without <i>-4</i> or <i>-6</i>, the first result will be used as specified by your operating system, usually the AAAA address on IPv6-routable machines, or the A address on IPv4-only machines.) In listener mode, this filters out any non-IPv6 <i>--interface-address</i> binds, either through hostname resolution or explicit passing.</dd> 
<dt><b>--all-interfaces</b></dt> 
<dd>Deprecated. In listener mode, all addresses will be listened to by default if the Python “netifaces” module is installed, unless overridden by one or more <i>--interface-address</i> invocations.</dd> 
<dt><b>--auth=<i>key</i></b></dt> 
<dd>Set a shared key, send cryptographic hashes with each packet, and require cryptographic hashes from peer packets signed with the same shared key.</dd> 
<dt><b>--auth-digest=<i>digest</i></b></dt> 
<dd>When <i>--auth</i> is used, specify the digest type to compute the cryptographic hash. Valid options are hmac-md5 (default), hmac-sha1, hmac-sha256 and hmac-sha512.</dd> 
<dt><b>--debug</b></dt> 
<dd>Print (lots of) debugging information.</dd> 
<dt><b>--encrypt=<i>key</i></b></dt> 
<dd>Set a shared key, encrypt 2ping packets, and require encrypted packets from peers encrypted with the same shared key. Requires the PyCryptodome or PyCrypto module.</dd> 
<dt><b>--encrypt-method=<i>method</i></b></dt> 
<dd>When <i>--encrypt</i> is used, specify the method used to encrypt packets. Valid options are hkdf-aes256-cbc (default).</dd> 
<dt><b>--fuzz=<i>percent</i></b></dt> 
<dd>Simulate corruption of incoming packets, with a <i>percent</i> probability each bit will be flipped. After fuzzing, the packet checksum will be recalculated, and then the checksum itself will be fuzzed (but at a lower probability).</dd> 
<dt><b>--inquire-wait=<i>secs</i></b></dt> 
<dd>Wait at least <i>secs</i> seconds before inquiring about a lost packet. Default is 10 seconds. UDP packets can arrive delayed or out of order, so it is best to give it some time before inquiring about a lost packet.</dd> 
<dt><b>--listen</b></dt> 
<dd>Start as a listener. The listener will not send out ping requests at regular intervals, and will instead wait for the far end to initiate ping requests. A listener is required as the remote end for a client. When run as a listener, a SIGHUP will reload the configuration on all interfaces.</dd> 
<dt><b>--loopback</b></dt> 
<dd>Use one or more client/listener pairs of UNIX datagram sockets. Mainly for testing purposes.</dd> 
<dt><b>--loopback-pairs=<i>pairs</i></b></dt> 
<dd>Number of pairs to generate when using <i>--loopback</i>.</dd> 
<dt><b>--min-packet-size=<i>min</i></b></dt> 
<dd>Set the minimum total payload size to <i>min</i> bytes, default 128. If the payload is smaller than <i>min</i> bytes, padding will be added to the end of the packet.</dd> 
<dt><b>--max-packet-size=<i>max</i></b></dt> 
<dd>Set the maximum total payload size to <i>max</i> bytes, default 512, absolute minimum 64. If the payload is larger than <i>max</i> bytes, information will be rearranged and sent in future packets when possible.</dd> 
<dt><b>--nagios=<i>wrta</i>,<i>wloss%</i>,<i>crta</i>,<i>closs%</i></b></dt> 
<dd>Produce output suitable for use in a Nagios check. If <i>--count</i> is not specified, defaults to 5 pings. A warning condition (exit code 1) will be returned if average RTT exceeds <i>wrta</i> or ping loss exceeds <i>wloss%</i>. A critical condition (exit code 2) will be returned if average RTT exceeds <i>crta</i> or ping loss exceeds <i>closs%</i>.</dd> 
<dt><b>--no-3way</b></dt> 
<dd>Do not perform 3-way pings. Used most often when combined with <i>--listen</i>, as the listener is usually the one to determine whether a ping reply should become a 3-way ping.</dd>
</dl> <p>Strictly speaking, a 3-way ping is not necessary for determining directional packet loss between the client and the listener. However, the extra leg of the 3-way ping allows for extra chances to determine packet loss more efficiently. Also, with 3-way ping disabled, the listener will receive no client performance indicators, nor will the listener be able to determine directional packet loss that it detects.</p> <dl> 
<dt><b>--no-match-packet-size</b></dt> 
<dd>When sending replies, 2ping will try to match the packet size of the received packet by adding padding if necessary, but will not exceed <i>--max-packet-size</i>. <i>--no-match-packet-size</i> disables this behavior, always setting the minimum to <i>--min-packet-size</i>.</dd> 
<dt><b>--no-send-version</b></dt> 
<dd>Do not send the current running version of 2ping with each packet.</dd> 
<dt><b>--notice=<i>text</i></b></dt> 
<dd>Send arbitrary notice <i>text</i> with each packet. If the remote peer supports it, this may be displayed to the user.</dd> 
<dt><b>--packet-loss=<i>out:in</i></b></dt> 
<dd>Simulate random packet loss outbound and inbound. For example, <i>25:10</i> means a 25% chance of not sending a packet, and a 10% chance of ignoring a received packet. A single number without colon separation means use the same percentage for both outbound and inbound.</dd> 
<dt><b>--port=<i>port</i></b></dt> 
<dd>Use UDP port <i>port</i>, either a numeric port number or a service name string. With <i>--listen</i>, this is the port to bind as, otherwise this is the port to send to. Default is UDP port 15998.</dd>
</dl> <p>When port <i>“-1”</i> is specified, a random unused high port is picked. This is useful for automated unit and functional testing, but not for normal use.</p> <dl> 
<dt><b>--send-monotonic-clock</b></dt> 
<dd>Send a monotonic clock value with each packet. Peer time (if sent by the peer) can be viewed with <i>--verbose</i>.</dd> 
<dt><b>--send-random=<i>bytes</i></b></dt> 
<dd>Send random data to the peer, up to <i>bytes</i>. The number of bytes will be limited by other factors, up to <i>--max-packet-size</i>. If this data is to be used for trusted purposes, it should be combined with <i>--auth</i> for HMAC authentication.</dd> 
<dt><b>--send-time</b></dt> 
<dd>Send the host time (wall clock) with each packet. Peer time (if sent by the peer) can be viewed with <i>--verbose</i>.</dd> 
<dt><b>--srv</b></dt> 
<dd>In client mode, causes hostnames to be looked up via DNS SRV records. If the SRV query returns multiple record targets, they will all be pinged in parallel; priority and weight are not considered. The record’s port will be used instead of <i>--port</i>. This functionality requires the dnspython module to be installed.</dd> 
<dt><b>--srv-service=<i>service</i></b></dt> 
<dd>When combined with <i>--srv</i>, service name to be used for SRV lookups. Default service is “2ping”.</dd> 
<dt><b>--stats=<i>interval</i></b></dt> 
<dd>Print a line of brief current statistics every <i>interval</i> seconds. The same line can be printed on demand by entering ^\ or sending the QUIT signal to the 2ping process.</dd> 
<dt><b>--subtract-peer-host-latency</b></dt> 
<dd>If a peer sends its host latency (the amount of time it spends between receiving a packet and sending out a reply), subtract it from RTT calculations.</dd>
</dl> <h2>BUGS</h2>
<p>None known, many assumed.</p> <h2>AUTHOR</h2>
<p>2ping was written by Ryan Finnie &lt;ryan@finnie.org&gt;.</p> <h2>AUTHORS</h2>
<p>Ryan Finnie.</p>
