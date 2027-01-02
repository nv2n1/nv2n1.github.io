---
title: "ni6(1)"
name: "ni6"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ni6/"
description: "nI6 – A security assessment tool for attack vectors based on ICMPv6 Node Information messages"
---

<p>nI6 – A security assessment tool for attack vectors based on ICMPv6 Node Information messages</p> <h2>SYNOPSIS</h2>
<pre><code>ni6 [-i INTERFACE] [-S LINK_SRC_ADDR | -R] [-D LINK_DST_ADDR] [-s SRC_ADDR[/LEN] | -r] [-d DST_ADDR] [-c HOP_LIMIT] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-H HBH_OPT_HDR_SIZE] [-P SIZE | -6 IPV6_ADDR | -4 IPV4_ADDR | -n NAME | -N LEN | -x LEN -o TYPE] [-Z SIZE] [-e] [-C ICMP6_CODE] [-q NI_QTYPE] [-X NI_FLAGS] [-P SIZE | -w IPV6_ADDR | -W IPV4_ADDR | -a NAME | -A LEN | -Q LEN -O TYPE] [-E] [-j PREFIX[/LEN]] [-k PREFIX[/LEN]] [-J LINK_ADDR] [-K LINK_ADDR] [-b PREFIX[/LEN]] [-g PREFIX[/LEN]] [-B LINK_ADDR] [-G LINK_ADDR] [-L | -l] [-z] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>ni6</b> allows the assessment of IPv6 implementations with respect to a variety of attack vectors based on ICMPv6 Node Information messages. This tool is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 protocols.</p>
<p>This tool has two modes of operation: &quot;active&quot; and &quot;listening&quot;. In &quot;active&quot; mode, the tool attacks a specific target, while in &quot;listening&quot; mode the tool listens to ICMPv6 Node Information Query messages on the local network, and sends ICMPv6 Node Information Reply messages in response to such traffic. Active mode is employed if an IPv6 Destination Address is specified. Listening mode is employed if the &quot;-L&quot; option (or its long counterpart &quot;--listen&quot;) is set. If both an attack target and the &quot;-L&quot; option are specified, the attack is launched against the specified target, and then the tool enters listening mode to respond incoming packets with TCP segments.</p>
<p>The tool supports filtering of incoming packets based on the Ethernet Source Address, the Ethernet Destination Address, the IPv6 Source Address, and the IPv6 Destination Address. There are two types of filters: &quot;block filters&quot; and &quot;accept filters&quot;. If any &quot;block filter&quot; is specified, and the incoming packet matches any of those filters, the message is discarded (and thus no ICMPv6 NI Reply messages are sent in response). If any &quot;accept filter&quot; is specified, incoming packets must match any of the specified &quot;accept filters&quot; in order for the tool to respond with ICMPv6 NI Reply messages.</p>
 <h2>OPTIONS</h2>
<p><b>ni6</b> takes it parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>ni6 supports IPv6 Extension Headers, including the IPv6 Fragmentation Header, which might be of use to circumvent layer-2 filtering and/or Network Intrusion Detection Systems (NIDS). However, IPv6 extension headers are not employed by default, and must be explicitly enabled with the corresponding options.</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. If the destination address (&quot;-d&quot; option) is a link-local address, or the &quot;listening&quot; (&quot;-L&quot;) mode is selected, the interface must be explicitly specified. The interface may also be specified along with a destination address, with the &quot;-d&quot; option.  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the attack packets. If an IPv6 prefix is specified, the IPv6 Source Address of the ICMPv6 packets will be randomized from the specified prefix.</p> <p>Note: When operating in &quot;listening&quot; mode, the Source Address is automatically selected depending on the IPv6 Destination Address of the ICMPv6 NI Query (unless a specific IPv6 Source Address has been specified with the &quot;-s&quot; option).</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the victim. It can be left unspecified only if the &quot;-L&quot; option is selected (i.e., if the tool is to operate in &quot;listening&quot; mode).</p> <p>Note: When operating in &quot;listening&quot; mode, the Destination Address is automatically set to the Source Address of the incoming ICMPv6 NI Query message.</p>  </dd> 
<dt>--hop-limit, -A</dt> 
<dd> <p>This option specifies the Hop Limit to be used for the IPv6 packets. It is randomized by default.</p>  </dd> 
<dt><b>-y </b><i>SIZE</i><b>, --frag-hdr </b><i>SIZE</i></dt> 
<dd> <p>This option specifies that the resulting packet must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the resulting packet. The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options. This option is only valid if the &quot;-y&quot; option is specified (as the concept of &quot;unfragmentable part&quot; only makes sense when fragmentation is employed).</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the TCP segments. If left unspecified, the link-layer Source Address is set to the real link-layer address of the network interface.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the ICMPv6 NI packets. By default, the link-layer Destination Address is automatically set to the link-layer address of the destination host (for on-link destinations) or to the link-layer of the first-hop router.</p>  </dd> 
<dt>--payload-size, -P</dt> 
<dd> <p>This options specifies the size (in bytes) of the ICMPv6 NI payload.</p>  </dd> 
<dt>--subject-ipv6, -6</dt> 
<dd> <p>This option specifies an IPv6 Address to be used as the Subject of ICMPv6 Node Information Query messages.</p>  </dd> 
<dt>--subject-ipv4, -4</dt> 
<dd> <p>This option specifies an IPv4 Address to be used as the Subject of ICMPv6 Node Information Query messages.</p>  </dd> 
<dt>--subject-name, -n</dt> 
<dd> <p>This option specifies a Name to be used as the Subject of ICMPv6 Node Information Query messages. By default, the specified name is considered to be a Fully-Qualified Domain Name (FQDN). Please consult the &quot;--sname-slabel&quot; option for instructions on how to specify &quot;single-label&quot; names.</p>  </dd> 
<dt>--subject-fname, -N</dt> 
<dd> <p>This option instructs the ni6 tool to set the Subject of ICMPv6 NI Query messages to a forged name of the specified length.</p> <p>Note: The forged name is a sequence of labels of 'a' characters, with the maximum label size being specified by means of the &quot;--max-label-size&quot; option.</p>  </dd> 
<dt>--subject-ename, -x</dt> 
<dd> <p>This option instructs the ni6 tool to set the Subject of an ICMPv6 NI Query message to a malformed label of the specified length. This option is useful for including a malformed label that &quot;spans past the end of the ICMPv6 NI Query&quot;.</p>  </dd> 
<dt>--subject-nloop, -O</dt> 
<dd> <p>This option specifies that the Data field should be set to a Name that contains a DNS compression loop. The loop type is specified with this option, with valid values being in the range 0-1.</p>  </dd> 
<dt>--sname-slabel, -e</dt> 
<dd> <p>This option specifies that the specified Subject Name is a single-label name, and hence should be terminated with two (rather than one) NULL labels.</p>  </dd> 
<dt>--max-label-size, -Z</dt> 
<dd> <p>This option specifies the maximum Name label size. It defaults to 63.</p>  </dd> 
<dt>--code, -C</dt> 
<dd> <p>This option specified the ICMPv6 code. For ICMPv6 NI Query messages, if specific Subject type is specified, the ICMPv6 code is automatically set to the corresponding value.</p>  </dd> 
<dt>--qtype, -q</dt> 
<dd> <p>This option specifies the Qtype value of ICMPv6 NI messages. For ICMPv6 NI Reply messages, if specific Data type is specified, the ICMPv6 Qtype is automatically set to the corresponding value.</p>  </dd> 
<dt>--flags, -X</dt> 
<dd> <p>This option specified the &quot;Flags&quot; field of the ICMPv6 NI messages.</p> <p>For ICMPv6 NI Query messages of Qtype 3 (Node IPv6 Addresses), the &quot;Flags&quot; field defaults to &quot;GSLCA&quot;. For ICMPv6 NI Query messages of Qtype 4 (Node IPv4 Addresses), the &quot;Flags&quot; field defaults to &quot;A&quot;. For other ICMPv6 NI Query messages it defaults to 0. For ICMPv6 Reply messages, the &quot;Flags&quot; field is copied from the corresponding ICMPv6 NI Query message.</p>  </dd> 
<dt>--data-ipv6, -w</dt> 
<dd> <p>This option specifies an IPv6 Address to be used as the Data of ICMPv6 Node Information Reply messages.</p>  </dd> 
<dt>--data-ipv4, -W</dt> 
<dd> <p>This option specifies an IPv4 Address to be used as the Data of ICMPv6 Node Information Reply messages.</p>  </dd> 
<dt>--data-name, -a</dt> 
<dd> <p>This option specifies a Name to be used as the Data of ICMPv6 Node Information Reply messages. By default, the specified name is considered to be a Fully-Qualified Domain Name (FQDN). Please consult the &quot;--dname-slabel&quot; option for instructions on how to specify &quot;single-label&quot; names.</p>  </dd> 
<dt>--data-fname, -A</dt> 
<dd> <p>This option instructs the ni6 tool to set the Data of the ICMPv6 NI Reply messages to a forged name of the specified length.</p> <p>Note: The forged name is a sequence of labels of 'a' characters, with the maximum label size being specified by means of the &quot;--max-label-size&quot; option.</p>  </dd> 
<dt>--data-ename, -Q</dt> 
<dd> <p>This option instructs the ni6 tool to set the Data of ICMPv6 NI Reply messages to a malformed label of the specified length. This option is useful for including a malformed label that &quot;spans past the end of the ICMPv6 NI Reply&quot;.</p>  </dd> 
<dt>--data-nloop, -O</dt> 
<dd> <p>This option specifies that the Data field should be set to a Name that contains a DNS compression loop. The loop type is specified with this option, with valid values being in the range 0-2.</p>  </dd> 
<dt>--dname-slabel, -E</dt> 
<dd> <p>This option specifies that the specified Data Name is a single-label name, and hence should be terminated with two (rather than one) NULL labels.</p>  </dd> 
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
<dt>--forge-src-addr, -r</dt> 
<dd> <p>This option instructs the ni6 tool to forge the IPv6 Source Address of ICMPv6 NI messages. Note that when operating in listening mode, unless this tool is set, ni6 will not impersonate other nodes.</p>  </dd> 
<dt>--forge-link-src-addr, -R</dt> 
<dd> <p>This option instructs the ni6 tool to forge the link-layer Source Address of ICMPv6 NI messages.</p> <p>Note: Some interface cards (or their corresponding drivers) may silently discard packets that contain a forged link-layer Source Address.</p>  </dd> 
<dt>--loop, -l</dt> 
<dd> <p>This option instructs the tcp6 tool to send periodic TCP segments to the victim node. The amount of time to pause between sending TCP segments can be specified by means of the &quot;-z&quot; option, and defaults to 1 second. Note that this option cannot be set in conjunction with the &quot;-L&quot; (&quot;--listen&quot;) option.</p>  </dd> 
<dt>--sleep, -z</dt> 
<dd> <p>This option specifies the amount of time to pause between sending ICMPv6 Node Information Query messages (when the &quot;--loop&quot; option is set). If left unspecified, it defaults to 1 second.</p>  </dd> 
<dt>--listen, -L</dt> 
<dd> <p>This instructs the ni6 tool to operate in listening mode (possibly after attacking a specified target). Note that this option cannot be used in conjunction with the &quot;-l&quot; (&quot;--loop&quot;) option.</p>  </dd> 
<dt>--verbose, -v</dt> 
<dd> <p>This option instructs the ni6 tool to be verbose. When the option is set twice, the tool is &quot;very verbose&quot;, and the tool also informs which packets have been discarded as a result of applying the specified filters.</p>  </dd> 
<dt>--help, -h</dt> 
<dd> <p>Print help information for the ni6 tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>ni6</b> tool.</p>
<p><b>Example #1</b></p>
<p># ni6 -i eth0 --subject-ipv6 ff02::1 -d ff02::1 -q 2 -v</p>
<p>Send an ICMPv6 Node Information Query to the multicast address ff02::1 (&quot;-d&quot; option), with a Subject IPv6 Address of &quot;ff02::1&quot; (&quot;--subject-ipv6&quot; option), querying for Node names (&quot;-q&quot; option). Be verbose.</p>
<p><b>Example #2</b></p>
<p># ni6 -i eth0 --data-fname 1000 -L --forge-src-addr -v</p>
<p>Listen to incoming ICMPv6 Node Information Query messages querying for node names, and respond with ICMPv6 NI Reply messages that contain a forged name of 700 bytes. Forge the IPv6 Source Address of the packets. Be verbose.</p>
 <h2>AUTHOR</h2>
<p>The <b>ni6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
