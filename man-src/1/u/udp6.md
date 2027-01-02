---
title: "udp6(1)"
name: "udp6"
section: "1"
letter: "u"
url: "/docs/linux/man/1-udp6/"
description: "udp6 – A security assessment tool for UDP/IPv6 implementations"
---

<p>udp6 – A security assessment tool for UDP/IPv6 implementations</p> <h2>SYNOPSIS</h2>
<pre><code>udp6 -i INTERFACE [-S LINK_SRC_ADDR] [-D LINK-DST-ADDR] [-s SRC_ADDR[/LEN]] [-d DST_ADDR] [-A HOP_LIMIT] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-H HBH_OPT_HDR_SIZE] [-P PAYLOAD_SIZE] [-o SRC_PORT] [-a DST_PORT] [-Z DATA] [-j PREFIX[/LEN]] [-k PREFIX[/LEN]] [-J LINK_ADDR] [-K LINK_ADDR] [-b PREFIX[/LEN]] [-g PREFIX[/LEN]] [-B LINK_ADDR] [-G LINK_ADDR] [-F N_SOURCES] [-T N_PORTS] [-L] [-l] [-p PROBE_MODE] [-z SECONDS] [-r RATE] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>udp6</b> allows the assessment of IPv6 implementations with respect to a variety of attack vectors based on UDP/IPv6 datagrams. This tool is part of the SI6 Networks' IPv6 Toolkit: a security assessment and troubleshooting toolkit for the IPv6 protocols.</p>
<p><b>udp6</b> tool has two modes of operation: active and listening. In active mode, the tool attacks a specific target, while in listening mode the tool listens to UDP traffic on the local network, and launches an attack in response to such traffic. Active mode is employed if an IPv6 Destination Address is specified. Listening mode is employed if the &quot;-L&quot; option (or its long counterpart &quot;--listen&quot;) is set. If both an attack target and the &quot;-L&quot; option are specified, the attack is launched against the specified target, and then the tool enters listening mode to respond incoming packets with UDP datagrams.</p>
<p><b>udp6</b> supports filtering of incoming packets based on the Ethernet Source Address, the Ethernet Destination Address, the IPv6 Source Address, and the IPv6 Destination Address. There are two types of filters: &quot;block filters&quot; and &quot;accept filters&quot;. If any &quot;block filter&quot; is specified, and the incoming packet matches any of those filters, the message is discarded (and thus no UDP datagrams are sent in response). If any &quot;accept filter&quot; is specified, incoming packets must match the specified filters in order for the tool to respond with UDP datagrams.</p>
 <h2>OPTIONS</h2>
<p><b>udp6</b> takes itS parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>If the tool is instructed to e.g. flood the victim with UDP datagrams from different sources (&quot;--flood-sources&quot; option), multiple packets may need to be generated.</p>
<p>udp6 supports IPv6 Extension Headers, including the IPv6 Fragmentation Header, which might be of use to circumvent layer-2 filtering and/or Network Intrusion Detection Systems (NIDS). However, IPv6 extension headers are not employed by default, and must be explicitly enabled with the corresponding options.</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. The network interface must be specified (i.e., the tool does not select any network interface &quot;by default&quot;).  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the probe packets. If left unspecified, the link-layer Source Address of the packets is set to the real link-layer address of the network interface. Note: this option is meaningful only when the underlying link-layer technology is Ethernet.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the probe packets. By default, the link-layer Destination Address is automatically set to the link-layer address of the destination host (for on-link destinations) or to the link-layer address of the first-hop router. Note: this option is meaningful only when the underlying link-layer technology is Ethernet.</p>  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the attack packets. If the &quot;-F&quot; (&quot;--flood-sources&quot;) option is specified, this option includes an IPv6 prefix, from which random addresses are selected. See the description of the &quot;-F&quot; option for further information on how the &quot;-s&quot; option is processed in that specific case.</p> <p>Note: When operating in &quot;listening&quot; mode, the Source Address is automatically set to the Destination Address of the incoming packet.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the victim. It can be left unspecified only if the &quot;-L&quot; option is selected (i.e., if the tool is to operate in &quot;listening&quot; mode).</p> <p>Note: When operating in &quot;listening&quot; mode, the Destination Address is automatically set to the Source Address of the incoming packet.</p>  </dd> 
<dt><b>-A </b><i>HOP_LIMIT</i><b>, --hop-limit </b><i>HOP_LIMIT</i></dt> 
<dd> <p>This option specifies the Hop Limit to be used for the IPv6 packets. It defaults to 255.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the outgoing packet(s). The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options.</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt><b>-y </b><i>FRAG_SIZE</i><b>, --frag-hdr </b><i>FRAG_SIZE</i></dt> 
<dd> <p>This option specifies that the resulting packet must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-P </b><i>PAYLOAD_SIZE</i><b>, --payload-size </b><i>PAYLOAD_SIZE</i></dt> 
<dd> <p>This options specifies the size of the UDP payload. It defaults to 0 (i.e., empty UDP datagrams).</p>  </dd> 
<dt><b>-o </b><i>SRC_PORT</i><b>, --src-port </b><i>SRC_PORT</i></dt> 
<dd> <p>This option specifies the UDP Source Port.</p>  </dd> 
<dt><b>-a </b><i>DST_PORT</i><b>, --dst-port </b><i>DST_PORT</i></dt> 
<dd> <p>This option specifies the UDP Destination Port.</p>  </dd> 
<dt><b>-Z </b><i>DATA</i><b>, --data </b><i>DATA</i></dt> 
<dd> <p>This option is used to specify the UDP payload. It will typically include an application-layer request. Note: the string used for the DATA parameter can contain the &quot;\r&quot; and &quot;\n&quot; C-style escape senquenced for representing &quot;carriage return&quot; and &quot;line feed&quot; (respectively).</p> <p>As an example, this option could be employed to send an HTTP request if set as '--data &quot;GET / HTTP/1.0\r\n\r\n&quot;'.</p>  </dd> 
<dt><b>-j </b><i>SRC_ADDR</i><b>, --block-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-j prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-k </b><i>DST_ADDR</i><b>, --block-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-k prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-J </b><i>LINK_ADDR</i><b>, --block-link-src </b><i>LINK_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Source Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-K </b><i>LINK_ADDR</i><b>, --block-link-dst </b><i>LINK_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-b </b><i>SRC_ADDR</i><b>, --accept-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-b prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-g </b><i>DST_ADDR</i><b>, --accept-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a accept filter for the incoming packets, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-g prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-B </b><i>LINK_ADDR</i><b>, --accept-link-src </b><i>LINK_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their link-layer Source Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-G </b><i>LINK_ADDR</i><b>, --accept-link-dst </b><i>LINK_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (currently, only Ethernet is supported).</p>  </dd> 
<dt><b>-F </b><i>N_SOURCES</i><b>, --flood-sources </b><i>N_SOURCES</i></dt> 
<dd> <p>This option instructs the tool to send multiple UDP datagrams with different Source Addresses. The number of different source addresses is specified as &quot;-F number&quot;. The Source Address of each UDP datagram is randomly selected from the prefix specified by the &quot;-s&quot; option. If the &quot;-F&quot; option is specified but the &quot;-s&quot; option is left unspecified, the Source Address of the packets is randomly selected from the prefix ::/0.</p>  </dd> 
<dt><b>-T </b><i>N_PORTS</i><b>, --flood-ports </b><i>N_PORTS</i></dt> 
<dd> <p>This option instructs the tool to send multiple UDP datagrams with different Source Ports. The Source Port of each UDP datagram is randomly selected from the whole port number space (0-65535).</p>  </dd> 
<dt><b>-l</b>, <b>--loop</b></dt> 
<dd> <p>This option instructs the udp6 tool to send periodic UDP datagrams to the victim node. The amount of time to pause between sending UDP datagrams can be specified by means of the &quot;-z&quot; option, and defaults to 1 second. Note that this option cannot be set in conjunction with the &quot;-L&quot; (&quot;--listen&quot;) option.</p>  </dd> 
<dt><b>-z</b>, <b>--sleep</b></dt> 
<dd> <p>This option specifies the amount of time to pause between sending UDP datagrams (when the &quot;--loop&quot; option is set). If left unspecified, it defaults to 1 second.</p>  </dd> 
<dt><b>-r </b><i>RATE</i><b>, --rate-limit </b><i>RATE</i></dt> 
<dd> <p>This option specifies the rate limit to use when performing a remote address scan. &quot;RATE&quot; should be specified as &quot;xbps&quot; or &quot;xpps&quot; (with &quot;x&quot; being an unsigned integer), for rate-limits in bits per second or packets per second, respectively.</p>  </dd> 
<dt><b>-L</b>, <b>--listen</b></dt> 
<dd> <p>This instructs the udp6 tool to operate in listening mode (possibly after attacking a given node). Note that this option cannot be used in conjunction with the &quot;-l&quot; (&quot;--loop&quot;) option.</p>  </dd> 
<dt><b>-p </b><i>PROBE_MODE</i><b>, --probe-mode </b><i>PROBE_MODE</i></dt> 
<dd> <p>This option instructs th too to operate in probe mode. The specific probe mode is specified as an argument to this option (currently, only &quot;script&quot; mode is supported). In probe mode, <b>the udp6</b> sends probe datagrams, and waits for response packets. The response packets are decoded based on the selected probe mode.</p> <p>In the &quot;script&quot; probe mode, the tool decodes UDP datagrams as follows:</p> <p> <br/> RESPONSE:RESPONSE_TYPE:RESPONSE_DECODE...</p> <p>Where the string RESPONSE is fixed, and RESPONSE_TYPE indicates the response received. As of this version of the tool, the following RESPONSE_TYPE values are supported:</p> <p> <br/> + UDP6: Indicates that the tool received a UDP/IPv6 packet <br/> + TIMEOUT: Indicates that the tool received no response</p> <p>Possibe output lines of the tool are:</p> <p> <br/> RESPONSE:TIMEOUT: <br/> RESPONSE:UDP6:</p> <p>Note: Future versions of the tool will also decode ICMPv6 error messages, and will include additional data regarding the incoming UDP datagrams (e.g., payload size).</p>   </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option instructs the udp6 tool to be verbose. When the option is set twice, the tool is &quot;very verbose&quot;, and the tool also informs which packets have been accepted or discarded as a result of applying the specified filters.</p>  </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>udp6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>udp6</b> tool.</p>
<p><b>Example #1</b></p>
<p># udp6 -s fc00:1::/64 -d fc00:1::1 -a 22 -F 100 -l -z 1 -v</p>
<p>In this example the <b>udp6</b> tool is essentially employed to flood port number 22 of the host fc00:1::1. The tool sends UDP datagrams from the prefix fc00:1::/64 (as specified by the &quot;-s&quot; option) to port 22 (specified by the &quot;-a&quot; option) at the destination address fc00:1::1 (specified by the &quot;-d&quot; option). The tool sends UDP datagrams from 100 different addresses (as specified by the &quot;-F&quot; option) every one second (as specified by the &quot;-l&quot; and &quot;-z&quot; options). The tool will be verbose (as specified by the &quot;-v&quot; option).</p>
<p><b>Example #3</b></p>
<p># udp6 -d fc00:1::1 -a 80 -l -r 1pps -v --data &quot;GET / HTTP/1.0\r\n\r\n&quot;</p>
<p>Flood the target system (fc00:1::1) with UDP datagrams at a rate of one packet per second. Each UDP datagram will contain (in the payload) the string specified via the &quot;--data&quot; option.</p>

<p><b>Example #4</b></p>
<p># udp6 -i eth0 -d fc00:1::1 -a 80 -L -s fc00:1::/112 -l -r 1000pps --udp-flags auto -v --data &quot;GET / HTTP/1.0\r\n\r\n&quot; --flood-ports 10 --window-mode close</p>
<p>Flood the target node (fc00:1::1) with UDP connections (on port 80). On each connection that is established, an HTTP request is sent, and the UDP window is immediately closed. For each forged IPv6 source address ten different UDP source ports are randomized. The bandwidth of the attack is limited to 1000 pps.</p>

<p><b>Example #5</b></p>
<p># udp6 -d fc00:1::1 -a 80 --udp-flags A --dst-opt-hdr 8 --payload-size 50 --probe-mode script</p>
<p>Send a probe UDP datagram to UDP port 80 at fc00:1::1. The probe packet consists of an IPv6 packet with a Destination Options header of 8 bytes, and an IPv6 payload consisting of a UDP datagram with the ACK bit set, and 50 data bytes. The probe mode is &quot;script&quot;.</p>

 <h2>AUTHOR</h2>
<p>The <b>udp6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
