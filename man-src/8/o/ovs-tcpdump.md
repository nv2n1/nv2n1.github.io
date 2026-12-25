---
title: "ovs-tcpdump(8)"
name: "ovs-tcpdump"
section: "8"
letter: "o"
url: "/docs/linux/man/8-ovs-tcpdump/"
description: "ovs-tcpdump – Dump traffic from an Open vSwitch port using tcpdump"
---

<p>ovs-tcpdump – Dump traffic from an Open vSwitch port using tcpdump</p> <h2>SYNOPSIS</h2>
<pre><code>ovs-tcpdump -i &lt;port&gt; &lt;tcpdump options&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>ovs-tcpdump</b> creates switch mirror ports in the <b>ovs-vswitchd</b> daemon and executes <b>tcpdump</b> to listen against those ports. When the <b>tcpdump</b> instance exits, it then cleans up the mirror port it created.</p>
<p><b>ovs-tcpdump</b> will not allow multiple mirrors for the same port. It has some logic to parse the current configuration and prevent duplicate mirrors.</p>
<p>The <b>-i</b> option may not appear multiple times.</p>
<p>It is important to note that under Linux-based kernels, tap devices do not receive packets unless the specific tuntap device has been opened by an application. This requires <b>CAP_NET_ADMIN</b> privileges, so the <b>ovs-tcpdump</b> command must be run as a user with such permissions (this is usually a super-user).</p> <h2>OPTIONS</h2> <ul> <li><b>-h</b> or <b>--help</b> <p>Prints a brief help message to the console.</p> </li> <li><b>-V</b> or <b>--version</b> <p>Prints version information to the console.</p> </li> <li><b>--db-sock &lt;socket&gt;</b> <p>The Open vSwitch database socket connection string. The default is <b>unix:&lt;rundir&gt;/db.sock</b>.</p> </li> <li><b>--dump-cmd &lt;command&gt;</b> <p>The command to run instead of <b>tcpdump</b>.</p> </li> <li><b>-i</b> or <b>--interface</b> <p>The interface for which a mirror port should be created, and packets should be dumped.</p> </li> <li><b>--mirror-to</b> <p>The name of the interface which should be the destination of the mirrored packets. If the specified interface does not exist, it will be created as part of the setup process. If the interface already exists, it must be a port type that can be used with the <b>tcpdump</b> utility. Mirror ports cannot be used for normal traffic. The default value is <b>mi&lt;port&gt;</b>.</p> </li> <li><b>--span</b> <p>If specified, mirror all ports (optional).</p> </li> <li><b>--filter &lt;flow&gt;</b> <p>If specified, only mirror packets that match the provided OpenFlow filter. The available fields are documented in <b><a href="/docs/linux/man/7-ovs-fields/">ovs-fields</a>(7)</b>.</p> </li>
</ul><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ovs-appctl/">ovs-appctl</a>(8)</b>, <b><a href="/docs/linux/man/8-ovs-vswitchd/">ovs-vswitchd</a>(8)</b>, <b><a href="/docs/linux/man/1-ovs-pcap/">ovs-pcap</a>(1)</b>, <b><a href="/docs/linux/man/7-ovs-fields/">ovs-fields</a>(7)</b>, <b><a href="/docs/linux/man/1-ovs-tcpundump/">ovs-tcpundump</a>(1)</b>, <b><a href="/docs/linux/man/8-tcpdump/">tcpdump</a>(8)</b>, <b>wireshark(8)</b>.</p> <h2>Author</h2>
<p>The Open vSwitch Development Community</p> <h2>Copyright</h2>
<p>2016-2024, The Open vSwitch Development Community</p>
