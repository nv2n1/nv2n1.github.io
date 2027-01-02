---
title: "alfred(8)"
name: "alfred"
section: "8"
letter: "a"
url: "/docs/linux/man/8-alfred/"
description: "alfred – Almighty Lightweight Fact Remote Exchange Daemon"
---

<p>alfred – Almighty Lightweight Fact Remote Exchange Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>alfred [options]</code></pre><h2>DESCRIPTION</h2>
<p>alfred is a user space daemon for distributing arbitrary local information over the mesh/network in a decentralized fashion. This data can be anything which appears to be useful - originally designed to replace the batman-adv visualization (vis), you may distribute hostnames, phone books, administration information, DNS information, the local weather forecast ...</p>
<p>alfred runs as daemon in the background of the system. A user may insert information by using the alfred binary on the command line, or use special programs to communicate with alfred (done via unix sockets). alfred then takes care of distributing the local information to other alfred servers on other nodes. This is done via IPv6 link-local multicast, and does not require any configuration. A user can request data from alfred, and will receive the information available from all alfred servers in the network.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>Print the version</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a brief help message.</dd> 
<dt><b>-u</b>, <b>--unix-path</b> <i>path</i></dt> 
<dd>path to unix socket used for client-server communication.</dd>
</dl> <h2>CLIENT OPTIONS</h2>
<dl> 
<dt><b>-s</b>, <b>--set-data</b> <i>data-type</i></dt> 
<dd>Sets new data to distribute from stdin for the supplied data type (0-255). <p>Note that 0 - 63 are reserved (please send an e-mail to the authors if you want to register a datatype), and can not be used on the commandline. Information must be periodically written again to alfred, otherwise it will timeout and alfred will forget about it (after 10 minutes).</p> </dd> 
<dt><b>-r</b>, <b>--request</b> <i>data-type</i></dt> 
<dd>Collect data from the network and print on stdout</dd> 
<dt><b>-d</b>, <b>--verbose</b></dt> 
<dd>Show extra information in the data output</dd> 
<dt><b>-d</b>, <b>--force</b></dt> 
<dd>Start server even when batman-adv or interface(s) are not yet available.</dd> 
<dt><b>-V</b>, <b>--req-version</b> <i>version</i></dt> 
<dd>Specify the data version set for <b>-s</b> <p>Skipping the parameter entirely has the same effect as setting the parameter to 0 ('<b>-V</b> 0').</p> </dd> 
<dt><b>-M</b>, <b>--modeswitch</b> <i>mode</i></dt> 
<dd> <pre><b>primary</b>
    Switch daemon to mode primary
<b>secondary</b>
    Switch daemon to mode secondary</pre> </dd> 
<dt><b>-I</b>, <b>--change-interface</b> <i>interface</i></dt> 
<dd>Change the alfred server to use the new <b>interface</b>(s)</dd> 
<dt><b>-B</b>, <b>--change-bat-iface</b> <i>interface</i></dt> 
<dd>Change the alfred server to use the new <b>batman-adv interface</b></dd> 
<dt><b>-S</b>, <b>--server-status</b></dt> 
<dd>Request server status information such as mode &amp; interfaces<b></b></dd> 
<dt><b>-E</b>, <b>--event-monitor</b></dt> 
<dd>Start alfred event monitor connecting to the alfred server and reporting update events<b></b></dd>
</dl> <h2>SERVER OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--interface</b> <i>iface</i></dt> 
<dd>Specify the interface (or comma separated list of interfaces) to listen on. Use 'none' to disable interface operations.</dd> 
<dt><b>-b</b> <i>batmanif</i></dt> 
<dd>Specify the batman-adv interface configured on the system (default: bat0). Use 'none' to disable the batman-adv based best server selection. <p>The interface option <b>-i</b> is optional. If interface 'none' is specified, the alfred daemon will not communicate with other alfred instances on the network unless the interface list is modified at runtime via the unix socket. The <b>-b</b> option is optional, and only needed if you run alfred on a batman-adv interface not called bat0, or if you don't use batman-adv at all (use '<b>-b</b> none'). In this case, alfred will still work but will not be able to find the best next primary server based on metrics.</p> </dd> 
<dt><b>-m</b>, <b>--primary</b></dt> 
<dd>Start up the daemon in primary mode, which accepts data from secondaries and syncs it with other primaries. <p>alfred servers may either run as primary or secondary in the network. Primaries will announce their status via broadcast, so that secondaries can find them. Secondaries will then send their data to their nearest primary (based on TQ). Primaries will exchange their data (which they have received from secondaries or got on their own) with other primaries. By using primaries and secondaries, overhead can be reduced while still keeping redundancy (by having multiple primaries). Obviously, at least one primary must be present in the network to let any data exchange happen. Also having all nodes in primary mode is possible (for maximum decentrality and overhead).</p> </dd> 
<dt><b>-c</b>, <b>--update-command</b> <i>command</i></dt> 
<dd>Specify command to execute on data change. It will be called with data-type list as arguments.</dd> 
<dt><b>-p</b>, <b>--sync-period</b> <i>period</i></dt> 
<dd>Specify alfred synchronization period, in seconds. If not specified, the default ALFRED_INTERVAL setting of 10 seconds will be used. Fractional seconds are supported.</dd> 
<dt><b>-4 </b><i>group-address</i><b> </b><i></i></dt> 
<dd>Specify the IPv4 multicast group address and enable IPv4 data-sharing (disabling IPv6 communication). This option is required on systems that do not support IPv6 addressing.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Start an alfred server listening on bridge br0 (assuming that this bridge includes the batman interface bat0): <br/> <b> alfred -i br0 -m</b></p>
<p>Send data to the alfred server and store it under id 65: <br/> <b> cat /etc/hostname | alfred -s 65</b></p>
<p>Retrieve all data stored as id 65 from all connected alfred servers: <br/> <b> alfred -r 65</b></p>
<pre>     { &quot;fe:f1:00:00:01:01&quot;, &quot;OpenWRT-node-1\x0a&quot; },
     { &quot;fe:f1:00:00:02:01&quot;, &quot;OpenWRT-node-2\x0a&quot; },
     { &quot;fe:f1:00:00:03:01&quot;, &quot;OpenWRT-node-3\x0a&quot; },</pre> <h2>SEE ALSO</h2>
<p><b>batadv-vis</b>(8), <b><a href="/docs/linux/man/8-batctl/">batctl</a></b>(8)</p> <h2>AUTHOR</h2>
<p>alfred was written by Simon Wunderlich &lt;sw@simonwunderlich.de&gt; and Sven Eckelmann &lt;sven@open-mesh.com&gt;.</p>
<p>This manual page was written by Simon Wunderlich &lt;sw@simonwunderlich.de&gt; and Sven Eckelmann &lt;sven@open-mesh.com&gt;.</p>
