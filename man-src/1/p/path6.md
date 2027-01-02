---
title: "path6(1)"
name: "path6"
section: "1"
letter: "p"
url: "/docs/linux/man/1-path6/"
description: "path6 – A versatile IPv6-based traceroute tool"
---

<p>path6 – A versatile IPv6-based traceroute tool</p> <h2>SYNOPSIS</h2>
<pre><code>path6 [-d] [-i INTERFACE] [-s SRC_ADDR[/LEN]] [-S LINK_SRC_ADDR] [-D LINK_DST_ADDR] [-y FRAG_SIZE] [-u DST_OPT_HDR_SIZE] [-U DST_OPT_U_HDR_SIZE] [-H HBH_OPT_HDR_SIZE] [-r LIMIT] [-p PROBE_TYPE] [-P PAYLOAD_SIZE] [-a DST_PORT] [-X TCP_FLAGS] [-v] [-h]</code></pre><h2>DESCRIPTION</h2>
<p><b>path6</b> is an IPv6 traceroute tool, with full support for IPv6 Extension Headers. It is part of the SI6 Networks' IPv6 Toolkit: a security assessment suite for the IPv6 protocols.</p>

 <h2>OPTIONS</h2>
<p><b>path6</b> takes its parameters as command-line options. Each of the options can be specified with a short name (one character preceded with the hyphen character, as e.g. &quot;-i&quot;) or with a long name (a string preceded with two hyphen characters, as e.g. &quot;--interface&quot;).</p>
<p>Most of probe packet details can be specified by means of the available options. When TCP or UDP probe packets are employed, the Source Port of the probe packets is used to encode the probe packet number.</p>
<p>The current version of the tool will only print IPv6 addresses and will not try to reverse-map such IPv6 addresses into hostnames.</p>

<dl> 
<dt><b>-i </b><i>interface</i><b>, --interface </b><i>interface</i></dt> 
<dd> <p>This option specifies the network interface to be used by the <b>path6 tool. It can be used for overriding the output interface selected based on the local routing table.</b></p>  </dd> 
<dt><b>-s </b><i>SRC_ADDR</i><b>, --src-address </b><i>SRC_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 source address (or IPv6 prefix) to be used for the Source Address of the attack packets. If a prefix is specified, the Source Address is randomly selected from that prefix.</p>   </dd> 
<dt><b>-d </b><i>DST_ADDR</i><b>, --dst-address </b><i>DST_ADDR</i></dt> 
<dd> <p>This option specifies the IPv6 Destination Address of the target.</p>  </dd> 
<dt><b>-S </b><i>SRC_LINK_ADDR</i><b>, --src-link-address </b><i>SRC_LINK_ADDR</i></dt> 
<dd> <p>This option can be used to override the link-layer Source Address of the packets.</p>   </dd> 
<dt><b>-D </b><i>DST_LINK_ADDR</i><b>, --dst-link-address </b><i>DST_LINK_ADDR</i></dt> 
<dd> <p>This option can be used to override the link-layer Destination Address of the outgoing packets.</p>   </dd> 
<dt><b>-y </b><i>SIZE</i><b>, --frag-hdr </b><i>SIZE</i></dt> 
<dd> <p>This option specifies that the probe packets must be fragmented. The fragment size must be specified as an argument to this option.</p>  </dd> 
<dt><b>-u </b><i>HDR_SIZE</i><b>, --dst-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Destination Options header is to be included in the outgoing packet(s). The extension header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-u&quot; options.</p>  </dd> 
<dt><b>-U </b><i>HDR_SIZE</i><b>, --dst-opt-u-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies a Destination Options header to be included in the &quot;unfragmentable part&quot; of the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Destination Options headers may be specified by means of multiple &quot;-U&quot; options.</p>  </dd> 
<dt><b>-H </b><i>HDR_SIZE</i><b>, --hbh-opt-hdr </b><i>HDR_SIZE</i></dt> 
<dd> <p>This option specifies that a Hop-by-Hop Options header is to be included in the outgoing packet(s). The header size must be specified as an argument to this option (the header is filled with padding options). Multiple Hop-by-Hop Options headers may be specified by means of multiple &quot;-H&quot; options.</p>  </dd> 
<dt><b>-p </b><i>PROBE_TYPE</i><b>, --probe-type </b><i>PROBE_TYPE</i></dt> 
<dd> <p>This option specifies the protocol to be used for the probe packets. Possible arguments are: &quot;icmp&quot; (for ICMPv6 Echo Request), &quot;tcp&quot; (for TCP), and &quot;udp&quot; (for UDP). If left unspecified, the probe packets default to ICMPv6 Echo Request.</p>  </dd> 
<dt><b>-P </b><i>PAYLOAD_SIZE</i><b>, --payload-size </b><i>PAYLOAD_SIZE</i></dt> 
<dd> <p>This option specifies the payload size of the probe packets.</p>  </dd> 
<dt><b>-o </b><i>SRC_PORT</i><b>, --src-port </b><i>SRC_PORT</i></dt> 
<dd> <p>This option specifies the TCP/UDP Source Port. If left unspecified, the Source Port is randomized from the range 1024-65535.</p>  </dd> 
<dt><b>-a </b><i>DST_PORT</i><b>, --dst-port </b><i>DST_PORT</i></dt> 
<dd> <p>This option specifies the TCP/UDP Destination Port. If left unspecified, the Destination Port defaults to 80 for the TCP case, and a randomized value (in the range 60000-65000) for the UDP case.</p>   </dd> 
<dt><b>-X </b><i>TCP_FLAGS</i><b>, --tcp-flags </b><i>TCP_FLAGS</i></dt> 
<dd> <p>This option is used to set specific the TCP flags. The flags are specified as &quot;F&quot; (FIN), &quot;S&quot; (SYN), &quot;R&quot; (RST), &quot;P&quot; (PSH), &quot;A&quot; (ACK), &quot;U&quot; (URG), &quot;X&quot; (no flags).</p> <p>If this option is left unspecified, the ACK bit is set on all probe packets.</p>    </dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd> <p>This option selects the &quot;verbosity&quot; of the tool. If this option is left unspecified, only minimum information is printed.</p>   </dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>path6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>path6</b> tool.</p>
<p><b>Example #1</b></p>
<p># scan6 -i eth0 -L -e -v</p>
<p>Perform host scanning on the local network (&quot;-L&quot; option) using interface &quot;eth0&quot; (&quot;-i&quot; option). Use both ICMPv6 echo requests and unrecognized IPv6 options of type 10xxxxxx (default). Print link-link layer addresses along with IPv6 addresses (&quot;-e&quot; option). Be verbose (&quot;-v&quot; option).</p>

<p><b>Example #2</b></p>
<p># scan6 -d 2001:db8::/64 --tgt-virtual-machines all --ipv4-host 10.10.10.0/24</p>
<p>Scan for virtual machines (both VirtualBox and vmware) in the prefix 2001:db8::/64. The additional information about the IPv4 prefix employed by the host system is leveraged to reduce the search space.</p>
<p><b>Example #3</b></p>
<p># scan6 -d 2001:db8::/64 --tgt-ipv4-embedded ipv4-32 --ipv4-host 10.10.10.0/24</p>
<p>Scan for IPv6 addresses of the network 2001:db8::/64 that embed the IPv4 prefix 10.10.10.0/24 (with the 32-bit encoding).</p>
<p><b>Example #4</b></p>
<p># scan6 -d 2001:db8:0-500:0-1000</p>
<p>Scan for IPv6 addresses of the network 2001:db8::/64, varying the two lowest order 16-bit words of the addresses in the range 0-500 and 0-1000, respectively.</p>
<p><b>Example #5</b></p>
<p># scan6 -d fc00::/64 --tgt-vendor 'Dell Inc' -p tcp</p>
<p>Scan for network devices manufactured by 'Dell Inc' in the target prefix fc00::/64. The tool will employ TCP segments as the probe packets (rather than the default ICMPv6 echo requests).</p>

 <h2>SEE ALSO</h2>
<p><b>ipv6toolkit.conf</b>(5)</p>
<p>draft-ietf-opsec-ipv6-host-scanning (available at: <i>&lt;http://tools.ietf.org/html/draft-gont-v6ops-ipv6-ehs-in-eal-world&gt;</i>) for a discussion of support of IPv6 packets with extension headers in the IPv6 Internet.</p>

 <h2>AUTHOR</h2>
<p>The <b>path6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
