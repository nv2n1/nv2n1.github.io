---
title: "icmp6(1)"
name: "icmp6"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icmp6/"
description: "icmp6 – A security assessment tool for attack vectors based on ICMPv6 packets"
---

<p>icmp6 – A security assessment tool for attack vectors based on ICMPv6 packets</p> <h2>SYNOPSIS</h2>
<pre><code>icmp6 [-i INTERFACE] [-s SRC_ADDR[/LEN]] [-d DST_ADDR] [-S LINK_SRC_ADDR] [-D LINK-DST-ADDR] [-c HOP_LIMIT] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-H HBH_OPT_HDR_SIZE] [-t TYPE[:CODE] | -e CODE | -A CODE -V CODE -R CODE] [-r TARGET_ADDR] [-x PEER_ADDR] [-c HOP_LIMIT] [-m MTU] [-O POINTER] [-p PAYLOAD_TYPE] [-P PAYLOAD_SIZE] [-n] [-a SRC_PORTL[:SRC_PORTH]] [-o DST_PORTL[:DST_PORTH]] [-X TCP_FLAGS] [-q TCP_SEQ] [-Q TCP_ACK] [-V TCP_URP] [-w TCP_WIN] [-M] [-j PREFIX[/LEN]] [-k PREFIX[/LEN]] [-J LINK_ADDR] [-K LINK_ADDR] [-b PREFIX[/LEN]] [-g PREFIX[/LEN]] [-B LINK_ADDR] [-G LINK_ADDR] [-f] [-L | -l] [-z] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>icmp6</b> allows the assessment of IPv6 implementations with respect to a variety of attack vectors based on ICMPv6 error messages. It is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 Protocols.</p>
<p>This tool has two modes of operation: &quot;active&quot; and &quot;listening&quot;. In active mode, the tool attacks a specific target without listening to any incoming traffic, while in &quot;listening&quot; mode the tool listens to traffic on the local network, and launches an attack in response to such traffic. Active mode is employed if an IPv6 Destination Address is specified. &quot;Listening&quot; mode is employed if the &quot;-L&quot; option (or its long counterpart &quot;--listen&quot;) is set. If both an attack target and the &quot;-L&quot; option are specified, the attack is launched against the specified target, and then the tool enters &quot;listening&quot; mode to respond incoming packets with ICMPv6 error messages.</p>
<p>The tool supports filtering of incoming packets based on the Ethernet Source Address, the Ethernet Destination Address, the IPv6 Source Address, and the IPv6 Destination Address. There are two types of filters: &quot;block filters&quot; and &quot;accept filters&quot;. If any &quot;block filter&quot; is specified, and the incoming packet matches any of those filters, the message is discarded (and thus no ICMPv6 error messages are sent in response). If any &quot;accept filter&quot; is specified, incoming packets must match the specified filters in order for the tool to respond with ICMPv6 error messages.</p>
 <h2>OPTIONS</h2>
<p><b>icmp6</b> takes its parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>The icmp6 tool supports IPv6 fragmentation, which might be of use to circumvent layer-2 filtering and/or Network Intrusion Detection Systems (NIDS). However, IPv6 fragmentation is not enabled by default, and must be explicitly enabled with the &quot;-y&quot; option.</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. If the destination address (&quot;-d&quot; option) is a link-local address, or the &quot;listening&quot; (&quot;-L&quot;) mode is selected, the interface must be explicitly specified. The interface may also be specified along with a destination address, with the &quot;-d&quot; option.  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the attack packets. If a prefix is specified, the Source Address is randomly selected from that prefix. If this option is left unspecified, the IPv6 Source Address of the attack packets is randomly selected from the prefix ::/0.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the victim. It can be left unspecified only if the &quot;-L&quot; option is selected (that is, if the tool is to operate in &quot;listening&quot; mode).</p> <p>When operating in &quot;listening&quot; mode (&quot;-L&quot; option), the IPv6 Destination Address is selected according to the IPv6 Source Address of the incoming packet.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the attack packets. If left unspecified, the link-layer Source Address is randomized.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the attack packets. If left unspecified, it is set to that of the local router (for non-local destinations) or to that corresponding to the destination host (for local hosts).</p> <p>When operating in &quot;listening&quot; mode, the link-layer Destination Address is set to the link-layer Source Address of the incoming packet.</p>  </dd> 
<dt><b>-c </b><i>HOP_LIMIT</i><b>, --hop-limit </b><i>HOP_LIMIT</i></dt> 
<dd> <p>This option specifies the Hop Limit to be used for the Redirect messages. If this option is left unspecified, the Hop Limit is randomized to a value between 64 and 243.</p>  </dd> 
<dt><b>-y </b><i>SIZE</i><b>, --frag-hdr </b><i>SIZE</i></dt> 
<dd> <p>This option specifies that the ICMPv6 error messages must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the outgoing packet(s). The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options.</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt><b>-t </b><i>TYPE</i><b>, --icmp6 TYPE</b></dt> 
<dd> <p>This option specifies the Type and Code of the ICMPv6 error message in the form &quot;--icmp6 TYPE:CODE&quot;. If left unspecified, the ICMPv6 error message defaults to &quot;Parameter Problem, Erroneous header field encountered&quot; (Type 4, Code 0).</p> <p>Note: Other options (such as &quot;--icmp6-unreachable&quot;) provide an alternative for setting the ICMPv6 Type and Code.</p>  </dd> 
<dt><b>-e</b>, <b>--icmp6-dest-unreach</b></dt> 
<dd> <p>This option sets the ICMPv6 Type to &quot;1&quot; (Destination Unreachable), and allows the user to specify the ICMPv6 Code, in the form &quot;--icmp6-dest-unreach CODE&quot;.</p> <p>Note: this option is an alternative to the &quot;-t&quot; option for setting the ICMPv6 Type and Code.</p>  </dd> 
<dt><b>-E</b>, <b>--icmp6-packet-too-big</b></dt> 
<dd> <p>This option sets the ICMPv6 Type to &quot;1&quot;, and the ICMPv6 Code to &quot;0&quot; (Packet Too Big).</p> <p>Note: this option is an alternative to the &quot;-t&quot; option for setting the ICMPv6 Type and Code.</p>  </dd> 
<dt><b>-A</b>, <b>--icmp6-time-exceeded</b></dt> 
<dd> <p>This option sets the ICMPv6 Type to &quot;3&quot; (Time Exceeded), and allows the user to specify the ICMPv6 Code, in the form &quot;--icmp6-time-exceeded CODE&quot;.</p> <p>Note: this option is an alternative to the &quot;-t&quot; option for setting the ICMPv6 Type and Code.</p>  </dd> 
<dt><b>-R</b>, <b>--icmp6-param-problem</b></dt> 
<dd> <p>This option sets the ICMPv6 Type to &quot;4&quot; (Parameter Problem), and allows the user to specify the ICMPv6 Code, in the form &quot;--icmp6-param-problem CODE&quot;.</p> <p>Note: this option is an alternative to the &quot;-t&quot; option for setting the ICMPv6 Type and Code.</p>  </dd> 
<dt><b>-m </b><i>MTU</i><b>, --mtu </b><i>MTU</i></dt> 
<dd> <p>This specifies the value of the &quot;MTU&quot; field of ICMPv6 Packet Too Big error messages.</p>  </dd> 
<dt><b>-O </b><i>POINTER</i><b>, --pointer </b><i>POINTER</i></dt> 
<dd> <p>This option specifies the value of the &quot;Pointer&quot; field of ICMPv6 Parameter Problem error messages.</p>  </dd> 
<dt><b>-p </b><i>TYPE</i><b>, --payload-type </b><i>TYPE</i></dt> 
<dd> <p>This option specifies the payload type to be included in the ICMPv6 Payload. Currently supported payloads are &quot;TCP&quot;, &quot;UDP&quot;, and &quot;ICMP6&quot;. The payload-type defaults to &quot;TCP&quot;.</p> <p>When the tool operates in &quot;Listening&quot; mode, this option specifies the type of packets the tool will listen to. In listening mode, an additional type can be specified: &quot;IP6&quot;; this will cause the tool to listen to all IPv6 traffic.</p>  </dd> 
<dt><b>-P </b><i>SIZE</i><b>, --payload-size </b><i>SIZE</i></dt> 
<dd> <p>Size of the payload to be included in the ICMPv6 Payload (with the payload type being specified by the &quot;-p&quot; option). By default, as many bytes as possible are included, without exceeding the minimum IPv6 MTU (1280 bytes).</p>  </dd> 
<dt><b>-n</b>, <b>--no-payload</b></dt> 
<dd> <p>This option specifies that no payload should be included within the ICMPv6 error message.</p>  </dd> 
<dt><b>-C </b><i>HOP_LIMIT</i><b>, --ipv6-hlim </b><i>HOP_LIMIT</i></dt> 
<dd> <p>This option specifies the Hop Limit of the IPv6 packet included in the payload of the ICMPv6 error message. If this option is left unspecified, the Hop Limit is randomized to a value between 64 and 243.</p>  </dd> 
<dt><b>-r </b><i>ADDRESS</i><b>, --target-addr </b><i>ADDRESS</i></dt> 
<dd> <p>This option specifies the Source Address of the IPv6 packet that is embedded in the ICMPv6 error message. If left unspecified, it is set to the same address as the IPv6 Destination Address of the outer packet.</p> <p>When operating in &quot;Listening mode&quot;, the tool automatically embeds a piece of the received packet (unless otherwise specified by the &quot;-n&quot; option), and hence the IPv6 Source Address of the embedded IPv6 packet is set accordingly.</p>  </dd> 
<dt><b>-x </b><i>ADDRESS</i><b>, --peer-addr </b><i>ADDRESS</i></dt> 
<dd> <p>This option specifies the Destination Address of the IPv6 packet that is embedded in the ICMPv6 error message. If left unspecified, it is set to a random value.</p> <p>When operating in &quot;Listening mode&quot;, the tool automatically embeds a piece of the received packet (unless otherwise specified by the &quot;-n&quot; option), and hence the IPv6 Destination Address of the embedded IPv6 packet is set accordingly.</p> <p>Note: since the victim host is expected to check that the ICMPv6 error message corresponds to an ongoing communication instance, when operating in &quot;active mode&quot;, this option should be set to a value that corresponds to an ongoing communication instance.</p>  </dd> 
<dt><b>-o </b><i>PORT</i><b>, --target-port </b><i>PORT</i></dt> 
<dd> <p>This option specifies the Source Port of the TCP or UDP packet contained in the ICMPv6 Payload. If a port range is specified in the form &quot;-o LOWPORT:HIGHPORT&quot; the tool will send one ICMPv6 error message for each port in that range.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; or &quot;UDP&quot; have been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-a </b><i>PORT</i><b>, --peer-port </b><i>PORT</i></dt> 
<dd> <p>This option specifies the Destination Port of the TCP or UDP packet contained in the ICMPv6 Payload. If a port range is specified in the form &quot;-o LOWPORT:HIGHPORT&quot; the tool will send one ICMPv6 error message for each port in that range.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; or &quot;UDP&quot; have been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-X </b><i>TCP_FLAGS</i><b>, --tcp-flags </b><i>TCP_FLAGS</i></dt> 
<dd> <p>This option specifies the flags of the TCP header contained in the ICMPv6 Payload. The flags are specified as &quot;F&quot; (FIN), &quot;S&quot; (SYN), &quot;R&quot; (RST), &quot;P&quot; (PSH), &quot;A&quot; (ACK), &quot;U&quot; (URG), &quot;X&quot; (no flags). If left unspecified, only the &quot;ACK&quot; bit is set.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-q </b><i>SEQ_NUMBER</i><b>, --tcp-seq </b><i>SEQ_NUMBER</i></dt> 
<dd> <p>This option specifies the Sequence Number of the TCP header contained in the ICMPv6 Payload. If left unspecified, the Sequence Number is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-Q </b><i>ACK_NUMBER</i><b>, --tcp-ack </b><i>ACK_NUMBER</i></dt> 
<dd> <p>This option specifies the Acknowledgment Number of the TCP header contained in the ICMPv6 Payload. If left unspecified, the Acknowledgment Number is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-V </b><i>URG_POINTER</i><b>, --tcp-urg </b><i>URG_POINTER</i></dt> 
<dd> <p>This option specifies the Urgent Pointer of the TCP header contained in the ICMPv6 Payload. If left unspecified, the Urgent Pointer is set to 0.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-w </b><i>TCP_WIN</i><b>, --tcp-win </b><i>TCP_WIN</i></dt> 
<dd> <p>This option specifies the Window of the TCP header contained in the ICMPv6 Payload. If left unspecified, the Window is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified (with the &quot;-p&quot; option).</p>  </dd> 
<dt><b>-j </b><i>SRC_ADDR</i><b>, --block-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-j prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-k </b><i>DST_ADDR</i><b>, --block-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming Neighbor Solicitation messages, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-k prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-J </b><i>SRC_ADDR</i><b>, --block-link-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Source Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-K </b><i>DST_ADDR</i><b>, --block-link-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-b </b><i>SRC_ADDR</i><b>, --accept-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-b prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-g </b><i>DST_ADDR</i><b>, --accept-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a accept filter for the incoming packets, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-g prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-B </b><i>SRC_ADDR</i><b>, --accept-link-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming Neighbor Solicitation messages, based on their link-layer Source Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-G </b><i>DST_ADDR</i><b>, --accept-link-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-f</b>, <b>--sanity-filters</b></dt> 
<dd> <p>This option automatically adds a &quot;block filter&quot; for the IPv6 Source Address of the packets.</p> <p>Note: This option may be desirable when the tool operates in &quot;Listening mode&quot; and is instructed to listen to &quot;ICMP6&quot; or &quot;IP6&quot; packets (thus possibly avoiding packet loops).</p>  </dd> 
<dt><b>-l</b>, <b>--loop</b></dt> 
<dd> <p>This option instructs the icmp6 tool to send periodic ICMPv6 error messages to the victim node. The amount of time to pause between sending ICMPv6 error messages can be specified by means of the &quot;-z&quot; option, and defaults to 1 second. Note that this option cannot be set in conjunction with the &quot;-L&quot; (&quot;--listen&quot;) option.</p>  </dd> 
<dt><b>-z</b>, <b>--sleep</b></dt> 
<dd> <p>This option specifies the amount of time to pause between sending ICMPv6 error messages (when the &quot;--loop&quot; option is set). If left unspecified, it defaults to 1 second.</p>  </dd> 
<dt><b>-L</b>, <b>--listen</b></dt> 
<dd> <p>This instructs the icmp6 tool to operate in &quot;Listening&quot; mode (possibly after attacking a given node). Note that this option cannot be used in conjunction with the &quot;-l&quot; (&quot;--loop&quot;) option.</p>  </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option instructs the icmp6 tool to be verbose. When the option is set twice, the tool is &quot;very verbose&quot;, and the tool also informs which packets have been accepted or discarded as a result of applying the specified filters.</p>  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>icmp6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>icmp6</b> tool.</p>
<p><b>Example #1</b></p>
<p># icmp6 -i eth0 -L -p TCP -v</p>
<p>The tool employs the network interface &quot;eth0&quot;, and operates in &quot;Listening&quot; mode (&quot;-L&quot; option). Each ICMPv6 error message will contain the ICMPv6 Payload as many bytes from the captured packet without exceeding the minimum IPv6 MTU (1280 bytes). The tool will print detailed information about the attack (&quot;-v&quot; option).</p>
<p><b>Example #2</b></p>
<p># icmp6 --icmp6-packet-too-big -p ICMP6 -d 2001:db8:10::1 --peer-addr 2001:db8:11::2 -m 1240 -v</p>
<p>The tool will send an ICMPv6 Packet Too Big error message that advertises an MTU of 1240 bytes. The ICMPv6 error message will be sent to the address &quot; &quot;2001:db8:10::1&quot;. The ICMPv6 error message will embed an ICMPv6 Echo Request message with the Source Address set to &quot;2001:db8:10::1&quot; (i.e., Destination Address of the error message), and the Destination Address set to &quot;2001:db8:11::2) (&quot;--peer-addr&quot; option). The value of the &quot;Identifier&quot; and &quot;Sequence Number&quot; fields of the embedded ICMPv6 Echo Request message will be randomized. The tool will provide detailed information about the attack (&quot;-v&quot; option).</p>
 <h2>SEE ALSO</h2>
<p>RFC 5927 (available at &lt;http://www.rfc-editor.org/rfc/rfc5927.txt&gt;) and &quot;Security Assessment of the Transmission Control Protocol (TCP)&quot; (available at &lt;http://www.si6networks.com/publications/tn-03-09-security-assessment-TCP.pdf&gt;) for a discussion of ICMPv6 attacks against TCP.</p>
 <h2>AUTHOR</h2>
<p>The <b>icmp6</b> tool and the corresponding manual pages were produced by Fernando Gont &lt;fgont@si6networks.com&gt; for SI6 Networks.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
