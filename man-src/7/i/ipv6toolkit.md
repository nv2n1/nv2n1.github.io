---
title: "ipv6toolkit(7)"
name: "ipv6toolkit"
section: "7"
letter: "i"
url: "/docs/linux/man/7-ipv6toolkit/"
description: "ipv6toolkit – An IPv6 security assessment and trouble-shooting toolkit"
---

<p>ipv6toolkit – An IPv6 security assessment and trouble-shooting toolkit</p>
 <h2>DESCRIPTION</h2>
<p>The SI6 Networks' IPv6 Toolkit is a security assessment and trouble-shooting toolkit for IPv6 networks and implementations. It provides a number of tools to send abitrary IPv6 packets, perform IPv6 address-scans, analyze IPv6 addresses, etc.</p>
<p>This version of the toolkit (v2.0) includes the following tools:</p>
<p> <br/> * addr6 <br/> * blackhole6 <br/> * flow6 <br/> * frag6 <br/> * icmp6 <br/> * jumbo6 <br/> * na6 <br/> * ni6 <br/> * ns6 <br/> * path6 <br/> * ra6 <br/> * rd6 <br/> * rs6 <br/> * scan6 <br/> * script6 <br/> * tcp6 <br/> * udp6</p>
<p><b>addr6</b> is an IPv6 address analysis and manipulation tool. Given a list of IPv6 addresses, it can filter such list based on different criteria, such as IPv6 address type, IPv6 address scope, IPv6 prefix, etc. Additionally, given a list of IPv6 addresses <b>addr6</b> can produce statistics on such addresses, including address scopes, types, and type of IPv6 interface identifier. <b>addr6</b> can also analyze a single address, producing script-friendly output, such that its analysis can be leveraged by other tools or scripts.</p>
<p><b>blackhole6</b> is a troubleshooting tool which can find IPv6 where in the network topology packets with specific IPv6 Extension Headers are being dropped.</p>
<p><b>flow6</b> allows the security assessment of the IPv6 Flow Label. Essentially, it can be leveraged to assess the Flow Label generation policy of a terget implementation.</p>
<p><b>frag6</b> is a security assessment tool for the IPv6 fragmentation mechanism. It allows the exploitation of fragmentation-based attacks, and can also be employed to assess the Fragment Identification generation policy, assess support for IPv6 atomic fragments, etc.</p>
<p><b>icmp6</b> is a security assessment tool for the ICMPv6 protocol. It can easily produce arbitrary ICMPv6 error messages, and includes the capability to generate such messages in response to received traffic. <b>icmp6</b> can also be used to send crafted ICMPv6 messages of arbitrary type/code combinations.</p>
<p><b>jumbo6</b> is a secuity assessment tool for IPv6 Jumbograms.</p>
<p><b>na6</b> is a security assessment tool for attack vectors based on Neighbor Advertisement messages (including Neighbor Cache poisoning attacks, DAD attacks, etc.).</p>
<p><b>ni6</b> is a security assessment tool for attacks vectors and reconnaissance techniques based on ICMPv6 Node Information messages.</p>
<p><b>ns6</b> is a security assessment tool for attack vectors based on Neighbor Solicitation messages (including Neighbor Cache poisoning attacks, Neighbor Cahe exhaustion attacks, etc.).</p>
<p><b>path6</b> is a versatile IPv6-based traceroute tool (which supports extension headers, IPv6 fragmentation, and other features not present in existing traceroute implementations).</p>
<p><b>ra6</b> is a security assessment tool for attack vectors based on Router Advertisement messages (including various types of fooding attacks, man-in-the-middle attacks, and Denial of Service attacks, etc.).</p>
<p><b>rd6</b> is a security assessment tool for attack vectors based on ICMPv6 Redirect messages. It can easily produce arbitrary ICMPv6 Redirect messages, and also includes the capability to generate such messages in response to received traffic.</p>
<p><b>rs6</b> is a security assessment tool for attack vectors based on Router Solicitation messages.</p>
<p><b>scan6</b> is a full-fledged IPv6 address scanning tool, which can leverage specific IPv6 address patterns to greatly reduce the search space for &quot;alive&quot; nodes.</p>
<p><b>script6</b> is set of scripts/commands that make rather complex and frequent tasks easy.</p>
<p><b>tcp6</b> is a security assessment tool for attack vectors based on TCP/IPv6 packets. It can be easily employed to launch classic TCP-based attacks such as SYN-floods, but can also be employed to launch other more complex attacks such as TCP connection floods, etc.</p>
<p><b>udp6</b> is a tool for sending arbitrary IPv6-based UDP datagrams.</p>
 <h2>SEE ALSO</h2>
<p><b>ipv6toolkit.conf</b>(5), <b>addr6</b>(1), <b>blackhole6</b>(1), <b>flow6</b>(1), <b>frag6</b>(1), <b>icmp6</b>(1), <b>jumbo6</b>(1), <b>na6</b>(1), <b>ni6</b>(1), <b>ns6</b>(1), <b>path6</b>(1), <b>ra6</b>(1), <b>rd6</b>(1), <b>rs6</b>(1), <b>scan6</b>(1), <b>script6</b>(1), <b>tcp6</b>(1), <b>udp6</b>(1)</p>
 <h2>AUTHOR</h2>
<p>The SI6 Networks' IPv6 Toolkit and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2011-2015 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
