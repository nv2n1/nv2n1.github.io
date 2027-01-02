---
title: "jumbo6(1)"
name: "jumbo6"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jumbo6/"
description: "jumbo6 – A security assessment tool for attack vectors based on IPv6 jumbograms"
---

<p>jumbo6 – A security assessment tool for attack vectors based on IPv6 jumbograms</p> <h2>SYNOPSIS</h2>
<pre><code>jumbo6 [-i INTERFACE] [-S LINK_SRC_ADDR] [-D LINK-DST-ADDR] [-s SRC_ADDR[/LEN]] [-d DST_ADDR] [-A HOP_LIMIT] [-H HBH_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-q IPV6_LENGTH] [-Q JUMBO_LENGTH] [-P PAYLOAD_SIZE] [-l] [-z SECONDS] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>jumbo6</b> allows the assessment of IPv6 implementations with respect to attack vectors based on IPv6 jumbograms. It is part of the SI6 Networks' IPv6 Toolkit : a security assessment suite for the IPv6 protocols.</p>
<p>This tool has only one mode of operation: active mode. In active mode, the tool sends IPv6 jumbograms to the specified target, and informs the user of any received ICMPv6 error messages (typically &quot;ICMPv6 Parameter Problem&quot; error messages).</p>
 <h2>OPTIONS</h2>
<p><b>jumbo6</b> takes its parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>jumbo6 supports IPv6 Extension Headers, including the IPv6 Fragmentation Header, which might be of use to circumvent layer-2 filtering and/or Network Intrusion Detection Systems (NIDS). However, IPv6 extension headers are not employed by default, and must be explicitly enabled with the corresponding options.</p>

<dl> 
<dt><b>-i </b><i>INTERFACE</i><b>, --interface </b><i>INTERFACE</i></dt> 
<dd>This option specifies the network interface that the tool will use. If the destination address (&quot;-d&quot; option) is a link-local address, the interface must be explicitly specified. The interface may also be specified along with a destination address, with the &quot;-d&quot; option.  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Source Address of the probe packets. If left unspecified, the link-layer Source Address of the packets is set to the real link-layer address of the network interface.</p>  </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option specifies the link-layer Destination Address of the probe packets (currently, only Ethernet is supported). By default, the link-layer Destination Address is automatically set to the link-layer address of the destination host (for on-link destinations) or to the link-layer address of the first-hop router.</p>  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the outgoing packets. If an IPv6 prefix is specified, the IPv6 Source Address of the outgoing packets will be randomized from that prefix.</p>  </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the target node. This option cannot be left unspecified.</p>  </dd> 
<dt>--hop-limit, -A</dt> 
<dd> <p>This option specifies the Hop Limit to be used for the IPv6 packets. By default, the Hop Limit is randomized.</p>  </dd> 
<dt><b>-y </b><i>SIZE</i><b>, --frag-hdr </b><i>SIZE</i></dt> 
<dd> <p>This option specifies that the resulting packet must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the resulting packet. The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options. This option is only valid if the &quot;-y&quot; option is specified (as the concept of &quot;unfragmentable part&quot; only makes sense when fragmentation is employed).</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the resulting packet. The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt>--ipv6-length, -q</dt> 
<dd> <p>This option specifies the value that the &quot;Total Length&quot; field of the IPv6 header should be set to. If this option is left unspecified, the &quot;Total Length&quot; field is set to 0, as required by the IPv6 jumbograms specification.</p>  </dd> 
<dt>--jumbo-length, -Q</dt> 
<dd> <p>This option specifies the value to which the &quot;Jumbo Payload Length&quot; field of the Jumbo Payload option should be set. If this option is left unspecified, the &quot;Jumbo Payload Length&quot; field is set according to the real size of the jumbo payload (see the &quot;-p&quot; option).</p>  </dd> 
<dt>--payload-size, -P</dt> 
<dd> <p>This options specifies the size of the jumbo payload. If left unspecified, the payload size is set to 0.</p>  </dd> 
<dt>--loop, -l</dt> 
<dd> <p>This option instructs the jumbo6 tool to send periodic IPv6 jumbograms to the victim node. The amount of time to pause between sending IPv6 jumbograms can be specified by means of the &quot;-z&quot; option, and defaults to 1 second.</p>  </dd> 
<dt>--sleep, -z</dt> 
<dd> <p>This option specifies the amount of time to pause between sending IPv6 jumbograms (when the &quot;--loop&quot; option is set). If left unspecified, it defaults to 1 second.</p>  </dd> 
<dt>--verbose, -v</dt> 
<dd> <p>This option instructs the jumbo6 tool to be verbose. When the option is set twice, the tool is &quot;very verbose&quot;, and the tool also informs which packets have been accepted or discarded as a result of applying the specified filters.</p>  </dd> 
<dt>--help, -h</dt> 
<dd> <p>Print help information for the jumbo6 tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>jumbo6</b> tool.</p>
<p><b>Example #1</b></p>
<p># jumbo6 -s fc00:1::/64 -d fc00:1::1 -P 100</p>
<p>Send an IPv6 jumbogram to the host fc00:1::1. The IPv6 Source Address will be randomly selected from the prefix fc00:1::/64, and a the payload of 100 bytes is included in the packet.</p>
 <h2>AUTHOR</h2>
<p>The <b>jumbo6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2013 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
