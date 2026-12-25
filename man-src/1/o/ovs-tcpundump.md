---
title: "ovs-tcpundump(1)"
name: "ovs-tcpundump"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ovs-tcpundump/"
description: "ovs-tcpundump – convert \"tcpdump -xx\" output to hex strings"
---

<p>ovs-tcpundump – convert &quot;tcpdump -xx&quot; output to hex strings</p> <h2>SYNOPSIS</h2>
<p>ovs-tcpundump &lt; &lt;file&gt;</p><p>ovs-tcpundump -h | --help</p><p>ovs-tcpundump -V | --version</p><p>The ovs-tcpundump program reads tcpdump -xx output from stdin, looking for hexadecimal packet data, and dumps each Ethernet as a single hexadecimal string on stdout. This format is suitable for use with the ofproto/trace command supported by <a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a>(8) via <a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a>(8).</p><p>At least two -x or -X options must be given, otherwise the output will omit the Ethernet header, which prevents the output from being used with ofproto/trace.</p><h2>OPTIONS</h2> <ul> <li><b>-h</b> or <b>--help</b> <p>Prints a brief help message to the console.</p> </li> <li><b>-V</b> or <b>--version</b> <p>Prints version information to the console.</p> </li>
</ul><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a>(8)</b>, <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a>(8)</b>, <b>ovs-pcap(1)</b>, <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</b>, <b>wireshark(8)</b>.</p> <h2>Author</h2>
<p>The Open vSwitch Development Community</p> <h2>Copyright</h2>
<p>2016-2024, The Open vSwitch Development Community</p>
