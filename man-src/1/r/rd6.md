---
title: "rd6(1)"
name: "rd6"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rd6/"
description: "rd6 – A security assessment tool for attack vectors based on ICMPv6 Redirect messages"
---

<p>rd6 – A security assessment tool for attack vectors based on ICMPv6 Redirect messages</p> <h2>SYNOPSIS</h2>
<pre><code>rd6 [-i INTERFACE] [-s SRC_ADDR[/LEN]] [-d DST_ADDR] [-S LINK_SRC_ADDR] [-D LINK-DST-ADDR] [-A HOP_LIMIT] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-H HBH_OPT_HDR_SIZE] [-r RD_DESTADDR/LEN] [-t RD_TARGETADDR/LEN] [-p PAYLOAD_TYPE] [-P PAYLOAD_SIZE] [-n] [-c HOP_LIMIT] [-x SRC_ADDR] [-a SRC_PORT] [-o DST_PORT] [-X TCP_FLAGS] [-q TCP_SEQ] [-Q TCP_ACK] [-V TCP_URP] [-w TCP_WIN] [-M] [-O] [-N] [-E LINK_ADDR] [-e] [-j PREFIX[/LEN]] [-k PREFIX[/LEN]] [-J LINK_ADDR] [-K LINK_ADDR] [-b PREFIX[/LEN]] [-g PREFIX[/LEN]] [-B LINK_ADDR] [-G LINK_ADDR] [-f] [-R N_DESTS] [-T N_TARGETS] [-F N_SOURCES] [-L | -l] [-z] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>rd6</b> allows the assessment of IPv6 implementations with respect to a variety of attack vectors based on ICMPv6 Redirect messages. This tool is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 protocols.</p>
<p>This tool has two modes of operation: active and passive. In active mode, the tool attacks a specific target, while in passive mode the tool listens to traffic on the local network, and launches an attack in response to such traffic. Active mode is employed if an IPv6 Destination Address, a Redirect Destination Address, and a Redirect Target Address are specified. Passive mode is employed if the &quot;-L&quot; option (or its long counterpart &quot;--listen&quot;) is set. If both an attack target and the &quot;-L&quot; option are specified, the attack is launched against the specified target, and then the tool enters passive mode to respond incoming packets with ICMPv6 Redirect messages.</p>
<p>The tool supports filtering of incoming packets based on the Ethernet Source Address, the Ethernet Destination Address, the IPv6 Source Address, and the IPv6 Destination Address. There are two types of filters: &quot;block filters&quot; and &quot;accept filters&quot;. If any &quot;block filter&quot; is specified, and the incoming packet matches any of those filters, the message is discarded (and thus no Redirect messages are sent in response). If any &quot;accept filter&quot; is specified, incoming packets must match the specified filters in order for the tool to respond with Redirect messages.</p>
 <h2>OPTIONS</h2>
<p><b>rd6</b> takes it parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>Depending on the amount of information (i.e., options) to be conveyed into the ICMPv6 Redirect messages, it may be necessary for the rd6 tool to split that information into more than one Redirect message. Also, if the tool is instructed to e.g. flood the victim with Redirect messages from different sources (&quot;--flood-sources&quot; option), multiple packets may need to be generated. rd6 supports IPv6 fragmentation, which might be of use to circumvent layer-2 filtering and/or Network Intrusion Detection Systems (NIDS). However, IPv6 fragmentation is not enabled by default, and must be explicitly enabled with the &quot;-y&quot; option.</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. If the destination address (&quot;-d&quot; option) is a link-local address, or the &quot;listening&quot; (&quot;-L&quot;) mode is selected, the interface must be explicitly specified. The interface may also be specified along with a destination address, with the &quot;-d&quot; option.  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the attack packets. This address typically corresponds to the IPv6 link-local address of the default router. If the &quot;-F&quot; (&quot;--flood-sources&quot;) option is specified, this option includes an IPv6 prefix, from which random addresses are selected. See the description of the &quot;-F&quot; option for further information on how the &quot;-s&quot; option is processed in that specific case.</p> <p>Note: Instead of specifying the &quot;Source Address&quot; with this option, the &quot;--learn-router&quot; option could be set, such that the tool automatically learns the IPv6 link-local address of the default router, and uses this address for the &quot;Source Address&quot; of the Redirect messages.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the victim. It can be left unspecified only if the &quot;-L&quot; option is selected (i.e., if the tool is to operate in &quot;Passive&quot; mode).</p> <p>When operating in passive mode (&quot;-L&quot; option), the IPv6 Destination Address is selected according to the IPv6 Source Address of the incoming packet.</p>  </dd> 
<dt>--hop-limit, -A</dt> 
<dd> <p>This option specifies the Hop Limit to be used for the Redirect messages. It defaults to 255. Note that IPv6 nodes are required to check that the Hop Limit of incoming Redirect messages is 255. Therefore, this option is only useful to assess whether an IPv6 implementation fails to enforce the aforementioned check.</p>  </dd> 
<dt><b>-y </b><i>SIZE</i><b>, --frag-hdr </b><i>SIZE</i></dt> 
<dd> <p>This option specifies that the resulting packet must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the resulting packet. The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options. This option is only valid if the &quot;-y&quot; option is specified (as the concept of &quot;unfragmentable part&quot; only makes sense when fragmentation is employed).</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the Redirect messages (this option is only valid for Ethernet interfaces). If left unspecified, the link-layer Source Address is randomized. However, if this option is left unspecified, but the &quot;--learn-router&quot; option is set, the link-layer Source Address is set to that of the default router for the local network.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the Redirect messages (this option is only valid for Ethernet interfaces). If left unspecified, it is set to the &quot;all-nodes link-local multicast&quot; address (ff02::1).</p> <p>When operating in passive mode, the link-layer Destination Address is set according to the link-layer Source Address of the incoming packet.</p>  </dd> 
<dt>--redir-target, -t</dt> 
<dd> <p>This option specifies the Target Address of the Redirect messages. If the &quot;-T&quot; (&quot;--flood-targets&quot;) option is specified, this option specifies an IPv6 prefix in the form &quot;-t prefix/prefixlen&quot;. See the description of the &quot;-T&quot; option for further information on how the &quot;-t&quot; option is processed in that specific case.</p> <p>This option can be left unspecified only if the &quot;--make-onlink&quot; option is selected, in which case the Redirect Target Address is set to the same value as the Redirect Destination address.</p>  </dd> 
<dt>--redir-dest, -r</dt> 
<dd> <p>This option specifies the Redirect Destination Address. If the &quot;-R&quot; (&quot;--flood-dests&quot;) option is specified, this option specifies an IPv6 prefix in the form &quot;-r prefix/prefixlen&quot;. See the description of the &quot;-R&quot; option for further information on how the &quot;-t&quot; option is processed in that specific case.</p>  </dd> 
<dt>--payload-type, -p</dt> 
<dd> <p>This option specifies the payload type to be included in the Redirect Payload. Currently supported payloads are &quot;TCP&quot;, &quot;UDP&quot;, and &quot;ICMP6&quot;. The payload-type defaults to &quot;TCP&quot;.</p>  </dd> 
<dt>--payload-size, -P</dt> 
<dd> <p>Size of the payload to be included in the Redirect message (with the payload type being specified by the &quot;-p&quot; option). By default, as many bytes as possible are included, without exceeding the minimum IPv6 MTU (1280 bytes).</p>  </dd> 
<dt>--no-payload, -n</dt> 
<dd> <p>This option specifies that no payload (i-e-, no Redirected Header option) should be included in the Redirect message.</p>  </dd> 
<dt>--ipv6-hlim, -c</dt> 
<dd> <p>This option specifies the Hop Limit of the IPv6 packet included in the payload of the Redirect message. It defaults to 255.</p>  </dd> 
<dt>--peer-addr, -x</dt> 
<dd> <p>This option specifies the IPv6 Source Address of the Redirect payload. If left unspecified, the IPv6 Source Address of the Redirect payload is set to the same value as the IPv6 Destination Address of the packet. This option is only employed for packets sent in &quot;active&quot; mode.</p> <p>Note: this option might be useful to check whether an implementation validates the contents of the Redirect message.</p>  </dd> 
<dt>--redir-port, -o</dt> 
<dd> <p>This option specifies the Destination Port of the TCP or UDP packet contained in the Redirect payload.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; or &quot;UDP&quot; have been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--peer-port, -a</dt> 
<dd> <p>This option specifies the Source Port of the TCP or UDP packet contained in the Redirect payload.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; or &quot;UDP&quot; have been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--tcp-flags, -X</dt> 
<dd> <p>This option specifies the flags of the TCP header contained in the Redirect payload. The flags are specified as &quot;F&quot; (FIN), &quot;S&quot; (SYN), &quot;R&quot; (RST), &quot;P&quot; (PSH), &quot;A&quot; (ACK), &quot;U&quot; (URG), &quot;X&quot; (no flags). If left uspecified, only the &quot;ACK&quot; bit is set.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--tcp-seq, -q</dt> 
<dd> <p>This option specifies the Sequence Number of the TCP header contained in the Redirect payload. If left unspecified, the Sequence Number is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--tcp-ack, -Q</dt> 
<dd> <p>This option specifies the Acknowledgment Number of the TCP header contained in the Redirect payload. If left unspecified, the Acknowledgment Number is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--tcp-urg, -V</dt> 
<dd> <p>This option specifies the Urgent Pointer of the TCP header contained in the Redirect payload. If left unspecified, the Urgent Pointer is set to 0.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--tcp-win, -w</dt> 
<dd> <p>This option specifies the Window of the TCP header contained in the Redirect payload. If left unspecified, the Window is randomized.</p> <p>Note: This option is meaningful only if &quot;TCP&quot; has been specified with the &quot;-p&quot; option.</p>  </dd> 
<dt>--resp-mcast, -M</dt> 
<dd> <p>This option specifies that, when operating in &quot;passive&quot; mode, the tool should also respond to packets sent to multicast addresses. By default, the tool does not send Redirects in response to packets sent to multicast addresses.</p>  </dd> 
<dt>--make-onlink, -O</dt> 
<dd> <p>This option instructs the tool to set the Redirect Target Address to the same value as the Redirect Destination Address, thus causing the specified address to be considered &quot;on-link&quot;.</p>  </dd> 
<dt>--learn-router, -N</dt> 
<dd> <p>This option instructs the tool to learn the link-layer and the (link-local) IPv6 addresses of the local router by means of Router Solicitation and Router Advertisement messages. If the IPv6 Source Address or the link-layer Source Address are left unspecified, the corresponding values learned with this option will be used.</p> <p>Note: This option is very useful to avoid having to manually enter the IPv6 and/or Ethernet addresses of the router.</p>  </dd> 
<dt>--target-lla-opt, -E</dt> 
<dd> <p>This option specifies the contents of a target link-layer address option to be included in the Redirect messages. If a single option is specified, it is included in all the outgoing Redirect messages. If more than one target link-layer address is specified (by means of multiple &quot;-E&quot; options), and all the resulting options cannot be conveyed into a single Redirect message, multiple Redirect messages will be sent as needed.</p>  </dd> 
<dt>--add-tlla-opt, -e</dt> 
<dd> <p>This option instructs the rd6 tool to include a target link-layer address option in the Redirect messages that it sends. When this option is employed, the link-layer Source Address must be specified, and such value will be used for the target link-layer address option. The difference between this option and the &quot;-E&quot; option is that the &quot;-e&quot; option does not specify the actual value of the option, but just instructs the tool to include a target link-layer address option (the actual value of the option is selected as explained before).</p>  </dd> 
<dt><b>-j </b><i>SRC_ADDR</i><b>, --block-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-j prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-k </b><i>DST_ADDR</i><b>, --block-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming Neighbor Solicitation messages, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-k prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-J </b><i>SRC_ADDR</i><b>, --block-link-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Source Address. The option must be followed by a link-layer address (this option is only valid for Ethernet interfaces).</p>  </dd> 
<dt><b>-K </b><i>DST_ADDR</i><b>, --block-link-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a block filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (this option is only valid for Ethernet interfaces).</p>  </dd> 
<dt><b>-b </b><i>SRC_ADDR</i><b>, --accept-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their IPv6 Source Address. It allows the specification of an IPv6 prefix in the form &quot;-b prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-g </b><i>DST_ADDR</i><b>, --accept-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets a accept filter for the incoming packets, based on their IPv6 Destination Address. It allows the specification of an IPv6 prefix in the form &quot;-g prefix/prefixlen&quot;. If the prefix length is not specified, a prefix length of &quot;/128&quot; is selected (i.e., the option assumes that a single IPv6 address, rather than an IPv6 prefix, has been specified).</p>  </dd> 
<dt><b>-B </b><i>SRC_ADDR</i><b>, --accept-link-src </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming Neighbor Solicitation messages, based on their link-layer Source Address. The option must be followed by a link-layer address (this option is only valid for Ethernet interfaces).</p>  </dd> 
<dt><b>-G </b><i>DST_ADDR</i><b>, --accept-link-dst </b><i>DST_ADDR</i></dt> 
<dd> <p>This option sets an accept filter for the incoming packets, based on their link-layer Destination Address. The option must be followed by a link-layer address (this option is only valid for Ethernet interfaces).</p>  </dd> 
<dt>--sanity-filters, -w</dt> 
<dd> <p>This option automatically adds an &quot;accept filter&quot; for the link-layer Destination Address corresponding to the local router (either learned as a result of the &quot;--learn-router&quot; option, or specified by the &quot;-S&quot; option), and a block filter for the IPv6 Source Address fe80::/16.</p> <p>Note: This option is desirable in virtually all scenarios, such that the tool does not respond to link-local traffic, etc.</p>  </dd> 
<dt>--flood-dests, -R</dt> 
<dd> <p>This option instructs the rd6 tool to send multiple Redirect messages for different Redirect Destination Addresses. The number of different Redirect Destination Addresses is specified as &quot;-R number&quot;. The Redirect Destination Address of each packet is randomly selected from the prefix ::/0, unless a different prefix has been specified by means of the &quot;-r&quot; option.</p>  </dd> 
<dt>--flood-targets, -T</dt> 
<dd> <p>This option instructs the rd6 tool to send multiple Redirect messages for different Redirect Target Addresses. The number of different Target Addresses is specified as &quot;-T number&quot;. The Target Address of each packet is randomly selected from the prefix fe80::/64, unless a different prefix has been specified by means of the &quot;-t&quot; option.</p>  </dd> 
<dt>--flood-sources, -F</dt> 
<dd> <p>This option instructs the tool to send multiple Redirect messages with different Source Addresses. The number of different sources is specified as &quot;-F number&quot;. The Source Address of each Redirect message is randomly selected from the prefix specified by the &quot;-s&quot; option. If the &quot;-F&quot; option is specified but the &quot;-s&quot; option is left unspecified, the Source Address of the packets is randomly selected from the prefix fe80::/64 (link-local unicast). It should be noted that hosts are required to discard Redirect messages whose IPv6 Source address does not match the (link-local) IPv6 address of the router used for the Redirect Destination Address.</p>  </dd> 
<dt>--loop, -l</dt> 
<dd> <p>This option instructs the rd6 tool to send periodic Redirect messages to the victim node. The amount of time to pause between sending Redirect messages can be specified by means of the &quot;-z&quot; option, and defaults to 1 second. Note that this option cannot be set in conjunction with the &quot;-L&quot; (&quot;--listen&quot;) option.</p>  </dd> 
<dt>--sleep, -z</dt> 
<dd> <p>This option specifies the amount of time to pause between sending Redirect messages (when the &quot;--loop&quot; option is set). If left unspecified, it defaults to 1 second.</p>  </dd> 
<dt>--listen, -L</dt> 
<dd> <p>This instructs the rd6 tool to operate in passive mode (possibly after attacking a given node). Note that this option cannot be used in conjunction with the &quot;-l&quot; (&quot;--loop&quot;) option.</p>  </dd> 
<dt>--verbose, -v</dt> 
<dd> <p>This option instructs the rd6 tool to be verbose. When the option is set twice, the tool is &quot;very verbose&quot;, and the tool also informs which packets have been accepted or discarded as a result of applying the specified filters.</p>  </dd> 
<dt>--help, -h</dt> 
<dd> <p>Print help information for the rd6 tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>rd6</b> tool.</p>
<p><b>Example #1</b></p>
<p># rd6 -i eth0 --learn-router --sanity-filters -L --make-onlink -v</p>
<p>The tool uses the network interface &quot;eth0&quot;, and operates in passive mode (&quot;-L&quot; option). The IPv6 and Ethernet address of the local router is automatically learned by means of RS/RA messages. Basic filters are employed to avoid responding to incorrect/unnecessary packets (&quot;--sanity-filters&quot;). Each Redirect message will contain the Redirect Target Address set to the same value as the Redirect Destination Address, thus causing the corresponding address to be considered &quot;on-link&quot; (&quot;--make-onlink&quot; option). The tool will print detailed information about the attack (&quot;-v&quot; option).</p>
<p><b>Example #2</b></p>
<p># rd6 -i eth0 --learn-router -d 2001:db8::1 -r 2001:db8::/64 -t fe80::bad -R 100 -l -v</p>
<p>Flood the victim host (specified with the &quot;-d&quot; option) with batches of 100 Redirect messages (&quot;-R 100&quot; option). Each Redirect message redirects a random address from the prefix &quot;2001:db8::/64&quot; to the address &quot;fe80::bad&quot;. The IPv6 and link-layer addresses of the current local router is dynamically learned by means of RS/RA messages (&quot;--learn-router&quot; option). The process is repeated every second (&quot;-l&quot; option, with the default delay of 1 second).</p>
 <h2>SEE ALSO</h2>
<p>&quot;Security/Robustness Assessment of IPv6 Neighbor Discovery Implementations&quot; (available at: &lt;http://www.si6networks.com/tools/ipv6toolkit/si6networks-ipv6-nd-assessment.pdf&gt;) for a discussion of Neighbor Discovery vulnerabilities, and additional examples of how to use the na6 tool to exploit them.</p>
 <h2>AUTHOR</h2>
<p>The <b>rd6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
