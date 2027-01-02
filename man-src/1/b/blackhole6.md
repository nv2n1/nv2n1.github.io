---
title: "blackhole6(1)"
name: "blackhole6"
section: "1"
letter: "b"
url: "/docs/linux/man/1-blackhole6/"
description: "blackhole6 – A tool to find IPv6 blackholes"
---

<p>blackhole6 – A tool to find IPv6 blackholes</p> <h2>SYNOPSIS</h2>
<pre><code>blackhole6 DESTINATION [PARAMETERS]</code></pre><h2>DESCRIPTION</h2>
<p><b>blackhole6</b> is a tool to isolate IPv6 blackholes.</p>
<p><b>SCRIPTS</b></p>

<p><b>get-mx</b></p>
<p>This script takes no further arguments, and operates as follows:</p>

 <pre>+ The tool reads domain names from standard-input (oner per line),
  and obtains the MX for the corresponding domain.
+ Lines where the first non-blank character is the numeral sign (#)
  are consdered to contain comments, and hence are ignored.
+ The format of the resulting output is:</pre> 
 <pre>  # DOMAIN_NAME (CANONIC_NAME)
  MX_RECORD_1
  MX_RECORD_2</pre> <p><b>get-ns</b></p>
<p>This script takes no further arguments, and operates as follows:</p>

 <pre>+ The tool reads domain names from standard-input (oner per line),
  and obtains the NS records for the corresponding domain.
+ Lines where the first non-blank character is the numeral sign (#)
  are consdered to contain comments, and hence are ignored.
+ The format of the resulting output is:</pre> 
 <pre>  # DOMAIN_NAME (CANONIC_NAME)
  MX_RECORD_1
  MX_RECORD_2</pre> <p><b>trace-do8-tcp</b> <b>trace-do8-icmp</b> <b>trace-do256-tcp</b> <b>trace-do256-icmp</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads and a Destination Options Header of 8 or 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops.</p>

<p><b>trace-hbh8-tcp</b> <b>trace-hbh8-icmp</b> <b>trace-hbh256-tcp</b> <b>trace-hbh256-icmp</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads and a Hop-by-Hop Options Header of 8 or 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops.</p>

<p><b>trace-fh256-tcp</b> <b>trace-fh256-icmp</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads resulting in IPv6 fragments of around 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops.</p>

<p><b>trace-do8-tcp-stdin</b> <b>trace-do8-icmp-stdin</b> <b>trace-do256-tcp-stdin</b> <b>trace-do256-icmp-stdin</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads and a Destination Options Header of 8 or 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops. These tools read one IPv6 address per line form standard input and, for each of those addresses, information is printed with the following syntax:</p>

<p><b>trace-hbh8-tcp-stdin</b> <b>trace-hbh8-icmp-stdin</b> <b>trace-hbh256-tcp-stdin</b> <b>trace-hbh256-icmp-stdin</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads and a Hop-by-Hop Options Header of 8 or 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops. These tools read one IPv6 address per line form standard input and, for each of those addresses, information is printed with the following syntax:</p>

<p><b>trace-fh256-tcp-stdin</b> <b>trace-fh256-icmp-stdin</b></p>
<p>These scripts are meant to obtain information about where in the network packets employing IPv6 Extension Headers are being dropped. They test the path with IPv6 packets containing TCP or ICMPv6 payloads resulting in IPv6 fragments of around 256 bytes. Based on the obtained results, the tool can infer what is the system causing the packet drops. These tools read one IPv6 address per line form standard input and, for each of those addresses, information is printed with the following syntax:</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd> <p>Print help information for the <b>scan6</b> tool.</p>  </dd>
</dl> <h2>EXAMPLES</h2>
<p>The following sections illustrate typical use cases of the <b>script6</b> tool.</p>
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
<p><b>Example #6</b></p>
<p># scan6 -i eth0 -L -S 66:55:44:33:22:11 -p unrec -P global -v</p>
<p>Use the &quot;eth0&quot; interface (&quot;-i&quot; option) to perform host-scanning on the local network (&quot;-L&quot; option). The Ethernet Source Address is set to &quot;66:55:44:33:22:11&quot; (&quot;-S&quot; option). The probe packets will be IPv6 packets with unrecognized options of type 10xxxxxx (&quot;-p&quot; option). The tool will only print IPv6 global addresses (&quot;-P&quot; option). The tool will be verbose.</p>
<p><b>Example #7</b></p>
<p># scan6 -d 2001:db8::/64 -w KNOWN_IIDS</p>
<p>Perform an address scan of a set of known hosts listed in the file KNOWN_IIDS, at remote network 2001:db8::/64. The target addresses are obtaining by concatenating the network prefix 2001:db8::/64 with the interface IDs of each of the addresses fund in the file KNOWN_IIDS.</p>
<p><b>Example #8</b></p>
<p># scan6 -i eth0 -L -P global --print-unique -e</p>
<p>Use the &quot;eth0&quot; interface (&quot;-i&quot; option) to perform host-scanning on the local network (&quot;-L&quot; option). Print only global unicast addresses (&quot;-P&quot; option), and at most one IPv6 address per Ethernet address (&quot;--print-unique&quot; option). Ethernet addresses will be printed along with the corresponiding IPv6 address (&quot;-e&quot; option).</p>
<p><b>Example #9</b></p>
<p># scan6 -m knownprefixes.txt -w knowniids.txt -l -z 60 -t -v</p>
<p>Build the list of targets from the IPv6 prefixes contained in the file 'knownprefixes.txt' and the Interface IDs (IIDs) contained in the file 'knowniids.txt'. Poll the targets periodically (&quot;-l&quot; option), and sleep 60 seconds after each iteration (&quot;-z&quot; option). Print a timestamp along the IPv6 address of each alive node (&quot;-t&quot; option). Be verbose (&quot;-v&quot; option).</p>

 <h2>AUTHOR</h2>
<p>The <b>script6</b> tool and the corresponding manual pages were produced by Fernando Gont <i>&lt;fgont@si6networks.com&gt;</i> for SI6 Networks <i>&lt;http://www.si6networks.com&gt;</i>.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (c) 2014-2015 Fernando Gont.</p>
<p>Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts, and no Back-Cover Texts. A copy of the license is available at <i>&lt;http://www.gnu.org/licenses/fdl.html&gt;</i>.</p>
