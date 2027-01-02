---
title: "lnetctl(8)"
name: "lnetctl"
section: "8"
letter: "l"
url: "/docs/linux/man/8-lnetctl/"
description: "lnetctl is used to configure LNet parameters allowing various configuration and debugging features to be accessed."
---

<pre><code>lnetctl
lnetctl --list-commands
lnetctl &lt;cmd&gt; &lt;subcmd&gt; [optional parameters]</code></pre><h2>DESCRIPTION</h2>
<p><b>lnetctl</b> is used to configure LNet parameters allowing various configuration and debugging features to be accessed.</p>
<p><b>lnetctl</b> can be invoked in interactive mode by issuing lnetctl command. After that, commands are issued as below.</p>
<p>To get a complete listing of available commands, type <b>--list-commands</b> at the lnetctl prompt. To get basic help on the meaning and syntax of a command type <b>&lt;command&gt;</b> --help.</p>
<p>For non-interactive use the <b>lnetctl</b> utility can be invoked from the command line as follows:</p>
<p>lnetctl <i>command</i> <i>subcommand</i> [optional parameters]</p> <h3>LNet Initialization:</h3>
<dl> 
<dt><b>lnetctl lnet</b> configure [--all]</dt> 
<dd>Brings up the LNet Network Interface (NI) system. If the --all option is provided it will load network interfaces defined in the modprobe files. Otherwise, it doesn´t initialize any networks by default.</dd> 
<dt><b>lnetctl lnet</b> unconfigure</dt> 
<dd>Brings down the LNet Network Interface (NI) system including any configured networks.</dd>
</dl> <h3>Network Configuration</h3>
<dl> 
<dt><b>lnetctl net</b> add</dt> 
<dd>Configures a network interface either given the network name and physical interface device name, or given the ip2net parameter. Other parameters are optional. <br/> --net: net name (e.g. tcp0) <br/> --if: physical interface (e.g. eth0) <br/> --nid: LNet network address to bring up. Cannot be combined with --net. <br/> --ip2net: specify networks based on IP address patterns <br/> --peer-timeout: time to wait before declaring a peer dead (in seconds). Default value for o2iblnd and socklnd is 180 seconds. <br/> --peer-credits: define the max number of in-flight messages per peer. <br/> --peer-buffer-credits: the max number of routed in-flight messages per peer. <br/> --credits: The total number of in-flight messages over a network interface. <br/> --cpt: The CPU partitions on which the created network interface is bound to. Refer to the Lustre Manual Section &quot;Binding Network Interface Against CPU Partitions&quot; for more details. For example to bind a Network Interface to CPU partitions 0 and 1, you would specify this parameter as --cpt [0, 1]  </dd> 
<dt><b>lnetctl net</b> del</dt> 
<dd>Delete a network interface given the network name. <br/> --net: net name (e.g. tcp0) <br/> --nid: lnet network address to bring up. Cannot be combined with --net.</dd> 
<dt><b>lnetctl net</b> show</dt> 
<dd>Show all currently configured network interfaces if no parameters given or filter on the network name. More details can be shown by specifying the --verbose parameter. <br/> --net: net name (e.g. tcp0) to filter on <br/> --verbose: display detailed output per network  </dd>
</dl> <h3>Peer Configuration</h3>
<dl> 
<dt><b>lnetctl peer</b> add</dt> 
<dd>Configure an LNET peer with at least one supplied NID. The primary NID must be specified. By default, peers are marked as multi-rail capable. <br/> --nid: one or more peer NIDs to add to the peer. <br/> --prim_nid: Primary NID of the peer. <br/> --non_mr: create this peer as not Multi-Rail capable. <br/> --lock_prim: lock primary NID of the peer for the purpose of identification with Lustre.  </dd> 
<dt><b>lnetctl peer</b> del</dt> 
<dd>Delete a peer NID. The primary NID must be specified. If the removed NID is the primary NID, the peer entry will be deleted. <br/> --nid: one or more peer NIDs to remove from the peer. <br/> --prim_nid: Primary NID of the peer. <br/> --force: optional, use to delete a peer with primary NID locked.  </dd> 
<dt><b>lnetctl peer</b> show</dt> 
<dd>Show configured peers. By default, lists all peers and associated NIDs. <br/> --nid: list of primary nids to filter on <br/> --verbose: Include extended statistics, including credits and counters.  </dd>
</dl> <h3>Route Configuration</h3>
<dl> 
<dt><b>lnetctl route</b> add</dt> 
<dd>Add a route. <br/> --net: net name (e.g. tcp0) <br/> --gateway: gateway nid (e.g. 10.1.1.2@tcp) <br/> --hop: number to final destination (1 &lt; hops &lt; 255) <br/> --priority: priority of route (0 - highest prio)  </dd> 
<dt><b>lnetctl route</b> del</dt> 
<dd>Delete a route specified via the network and gateway. <br/> --net: net name (e.g. tcp0) <br/> --gateway: gateway nid (e.g. 10.1.1.2@tcp)  </dd> 
<dt><b>lnetctl route</b> show</dt> 
<dd>Show all currently configured routes if no parameters given, or filter on given parameters. More details can be shown by specifying the --verbose parameter. <br/> --net: net name (e.g. tcp0) to filter on <br/> --gateway: gateway nid (e.g. 10.1.1.2@tcp) to filter on <br/> --hop: number to final destination (1 &lt; hops &lt; 255) to filter on <br/> --priority: priority of route (0 - highest prio to filter on) <br/> --verbose: display detailed output per route  </dd>
</dl> <h3>Routing Information</h3>
<dl> 
<dt><b>lnetctl routing</b> show</dt> 
<dd>Show router buffers values as well as show the status of routing (IE: whether the node is set to be a router)</dd>
</dl> <h3>Value Setting</h3>
<p>Individual values can be set using the <b>lnetctl set</b> command.</p>
<dl> 
<dt><b>lnetctl set</b> tiny_buffers <i>value</i></dt> 
<dd>Set the number of tiny buffers in the system. This is the total number of tiny buffers for all CPU partitions.</dd> 
<dt><b>lnetctl set</b> small_buffers <i>value</i></dt> 
<dd>Set the number of small buffers in the system. This is the total number of small buffers for all CPU partitions.</dd> 
<dt><b>lnetctl set</b> large_buffers <i>value</i></dt> 
<dd>Set the number of large buffers in the system. This is the total number of large buffers for all CPU partitions.</dd> 
<dt><b>lnetctl set</b> routing <i>[0, 1]</i></dt> 
<dd>0 value indicates to disable routing. 1 value indicates to enable routing. When routing is disabled the values of the buffers that might have been changed are not remembered, and the next time routing is enabled the default buffer count will be used.</dd> 
<dt><b>lnetctl set</b> drop_asym_route <i>[0, 1]</i></dt> 
<dd>0 value indicates to accept asymmetrical route messages. 1 value indicates to drop them. Asymmetrical route is when a message from a remote peer is coming through a router that would not be used by this node to reach the remote peer.</dd> 
<dt><b>lnetctl set</b> latency_stats <i>[0, 1]</i></dt> 
<dd>0 value indicates to stop accumulating per-operation latency statistics. 1 value indicates to accumulate them (default). The latency statistics are reported by <b>lnetctl net show -v</b> and <b>lnetctl peer show -v</b>. The global counters and the per-interface element statistics are not affected by this setting.</dd> 
<dt><b>lnetctl set</b> response_tracking <i>[0, 1, 2, 3]</i></dt> 
<dd>Set the behavior of response tracking. <br/> 0 - Only LNet pings and discovery pushes utilize response tracking. <br/> 1 - GETs are eligible for response tracking. <br/> 2 - PUTs are eligible for response tracking. <br/> 3 - Both PUTs and GETs are eligible for response tracking (default). <br/> Note: Regardless of the value of the response_tracking parameter LNet <br/> pings and discovery pushes always utilize response tracking.</dd> 
<dt><b>lnetctl set</b> recovery_limit <i>value</i></dt> 
<dd>Set how long LNet will attempt to recover unhealthy peer interfaces. <br/> 0 - Recover indefinitely (default). <br/> &gt;0 - Recover for the specified number of seconds.</dd> 
<dt><b>lnetctl set</b> max_recovery_ping_interval <i>value</i></dt> 
<dd>Set the maximum recovery ping interval. The recovery ping mechanism increases the next scheduled recovery ping attempt timeout exponentially (base 2) until it is equal to the value set. The default value is 900.</dd>
</dl> <h3>Import and Export YAML Configuration Files</h3>
<p>LNet configuration can be represented in YAML format. A YAML configuration file can be passed to the lnetctl utility via the <b>import</b> command. The lnetctl utility will attempt to configure all elements defined in the YAML file.</p>
<p>Similarly the <b>export</b> command can be used to dump all supported LNet configuration to stdout. The output can be redirected to a file.</p>
<dl> 
<dt><b>lnetctl import</b> <i>FILE</i>:</dt> 
 
<dt><b>lnetctl import</b> &lt; <i>FILE</i></dt> 
<dd><b>import</b> command uses the specified YAML configuration file to configure LNet parameters defined within. The import command by default adds the LNet parameters defined in the YAML file, but this default behavior can be overwritten by specifying the desired behavior. <br/> --add: add configuration <br/> --del: delete configuration <br/> --show: show configuration <br/> --exec: execute command <br/> --help: display this help</dd> 
<dt><b>lnetctl export</b> <i>FILE</i>:</dt> 
 
<dt><b>lnetctl export</b> &gt; <i>FILE</i></dt> 
<dd><b>export</b> command dumps the LNet configuration, state information, and stats in YAML format to stdout, which can be redirected to a normal file. The output of the <b>export</b> command can be used as input to the <b>import</b> command. <br/> --backup: dump only elements necessary to recreate the current configuration. <br/> --help: display this help</dd>
</dl> <h3>LNet Statistics</h3>
<dl> 
<dt><b>lnetctl stats</b> show</dt> 
<dd>Show LNET statistics <br/> -&gt; Number of messages allocated <br/> -&gt; Maximum number of messages allocated <br/> -&gt; Number of errors encountered <br/> -&gt; Number of messages sent <br/> -&gt; Number of messages received <br/> -&gt; Number of messages routed <br/> -&gt; Total size in bytes of messages sent <br/> -&gt; Total size in bytes of messages received <br/> -&gt; Total size in bytes of messages routed <br/> -&gt; Total size in bytes of messages dropped  </dd>
</dl> <h3>Showing Peer Credits</h3>
<dl> 
<dt><b>lnetctl peer_credits</b></dt> 
<dd>Show details on configured peer credits <br/> -&gt; Peer nid <br/> -&gt; State <br/> -&gt; Reference count on the peer <br/> -&gt; Maximum transmit credits <br/> -&gt; Available transmit credits <br/> -&gt; Available router credits <br/> -&gt; Minimum router credits.</dd>
</dl> <h3>UDSP Configuration</h3>
<dl> 
<dt><b>lnetctl udsp</b> add</dt> 
<dd>Add user-defined selection policy.</dd> 
<dt>Adding a local network udsp.</dt> 
<dd>If multiple local networks are available, each one can be assigned a priority. The one with the highest priority is selected to send on. NID and network matching is using NID-range syntax, please see the manual for more detail. <br/> --src : network in NID-range syntax (e.g. tcp0 or tcp[1-3]) <br/> --&lt;priority&gt; &lt;priority value&gt;: optional priority value in [0-255], 0 as the highest <br/> --&lt;idx&gt;: The index of where to insert the rule. By default append to the end of the list</dd> 
<dt>Adding a local NID udsp.</dt> 
<dd>Assign priority to local NIDs. After a local network is chosen, the NI with highest priority is selected. <br/> --src: NID in NID-range syntax (e.g. 10.1.1.2@tcp or 10.1.1.*@tcp) <br/> --&lt;priority&gt; &lt;priority value&gt;: optional priority value in [0-255], 0 as the highest <br/> --&lt;idx&gt;: The index of where to insert the rule. By default append to the end of the list</dd> 
<dt>Adding a peer NID udsp.</dt> 
<dd>Assign priority to peer NIDs. Peer NID with highest priority is selected to send to. <br/> --dst: NID in NID-range syntax (e.g. 10.1.1.2@tcp) <br/> --&lt;priority&gt; &lt;priority value&gt;: optional priority value in [0-255], 0 as the highest <br/> --&lt;idx&gt;: The index of where to insert the rule. By default append to the end of the list</dd> 
<dt>Adding a NID pair udsp.</dt> 
<dd>The local NIDs which match the rule are added on a list on the peer NIs matching the rule. When selecting the peer NI, the one with the local NID being used on its list is preferred. <br/> --dst: NID in NID-range syntax (e.g. 10.1.1.1@tcp) <br/> --src: NID in NID-range syntax (e.g. 10.1.1.2@tcp) <br/> --&lt;idx&gt;: The index of where to insert the rule. By default append to the end of the list</dd> 
<dt>Adding a Peer Router udsp.</dt> 
<dd>The router NIDs matching the rule are added on a list on the peer NIs matching the rule. When sending to a remote peer, the router which has its nid on the peer NI list is preferred. <br/> --dst: peer NID in NID-range syntax (e.g. 10.1.1.1@tcp) <br/> --rte: router NID in NID-range syntax (e.g. 10.1.2.1@tcp) <br/> --&lt;idx&gt;: The index of where to insert the rule. By default append to the end of the list</dd> 
<dt><b>lnetctl udsp</b> del</dt> 
<dd>Delete user-defined selection policy. <br/> --idx: The index of the rule to delete.</dd> 
<dt><b>lnetctl udsp</b> show</dt> 
<dd>Show all user-defined selection policies in the system. The policies are dumped in YAML form.</dd>
</dl> <h3>Debugging</h3>
<dl> 
<dt><b>lnetctl debug</b> recovery</dt> 
<dd>List NIDs on recovery queue <br/> --local : list NIDs on local recovery queue <br/> --peer : list NIDs on peer recovery queue</dd> 
<dt><b>lnetctl debug</b> peer</dt> 
<dd>Dump peer debug info to debug log and console <br/> --nid : peer's NID</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>--list-commands</b></dt> 
<dd>Output a list of the commands supported by the lnetctl utility</dd>
</dl> <h2>EXAMPLES</h2> <h3>Initializing LNet after load</h3>
<ul> <li>lnetctl lnet configure</li> <li>lnetctl lnet configure --all</li>
</ul>
<dl> 
 

</dl> <h3>Shutting down LNet</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl lnet unconfigure</dd>
</dl> <h3>Add network</h3>
<ul> <li>lnetctl net add --net tcp0 --if eth0</li> <li>lnetctl net add --ip2net &quot;tcp0(eth0) 192.168.0.[2,4]; tcp0 192.168.0.*; o2ib0 132.6.[1-3].[2-8/2]&quot;</li>
</ul>
<dl> 
 

</dl> <h3>Delete network</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl net del --net tcp0</dd>
</dl> <h3>Show network</h3>
<dl> 
<dt>lnetctl net show --verbose:</dt> 

</dl>
<p>net: <br/> - nid: 0@lo <br/> status: up <br/> tunables: <br/> peer_timeout: 0 <br/> peer_credits: 0 <br/> peer_buffer_credits: 0 <br/> credits: 0 <br/> - nid: 192.168.205.130@tcp1 <br/> status: up <br/> interfaces: <br/> 0: eth3 <br/> 1: eth4 <br/> tunables: <br/> peer_timeout: 180 <br/> peer_credits: 8 <br/> peer_buffer_credits: 0 <br/> credits: 256 <br/>
</p> <h3>Add route</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl route add --net tcp0 --gateway 10.10.10.1@tcp1 --hop 1 --priority 1</dd>
</dl> <h3>Delete route</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl route del --net tcp0 --gateway 10.10.10.1@tcp1</dd>
</dl> <h3>Show route</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl route show --verbose</dd>
</dl>
<p>route: <br/> - net: tcp <br/> gateway: 192.168.205.131@tcp1 <br/> hop: 1 <br/> priority: 0 state: down <br/>
</p> <h3>Show routing</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl routing show</dd>
</dl>
<p>routing: <br/> - cpt[0]: <br/> tiny: <br/> npages: 0 <br/> nbuffers: 2048 <br/> credits: 2048 <br/> mincredits: 2048 <br/> small: <br/> npages: 1 <br/> nbuffers: 16384 <br/> credits: 16384 <br/> mincredits: 16384 <br/> large: <br/> npages: 256 <br/> nbuffers: 1024 <br/> credits: 1024 <br/> mincredits: 1024 <br/> - enable: 1</p> <h3>Setting variables</h3>
<ul> <li>lnetctl set tiny_buffers 2048</li> <li>lnetctl set small_buffers 16384</li> <li>lnetctl set large_buffers 256</li> <li>lnetctl set routing 1</li>
</ul>
<dl> 
 

</dl> <h3>Importing YAML files for configuring</h3>
<ul> <li>lnetctl import lnet.conf</li> <li>lnetctl import &lt; lnet.conf</li>
</ul>
<dl> 
 

</dl> <h3>Exporting LNet Configuration</h3>
<ul> <li>lnetctl export lnet.conf</li> <li>lnetctl export &gt; lnet.conf</li>
</ul>
<dl> 
 

</dl> <h3>Showing LNet Stats</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl stats show</dd>
</dl>
<p>statistics: <br/> msgs_alloc: 0 <br/> msgs_max: 1 <br/> errors: 0 <br/> send_count: 89 <br/> recv_count: 0 <br/> route_count: 0 <br/> drop_count: 19 <br/> send_length: 0 <br/> recv_length: 0 <br/> route_length: 0 <br/> drop_length: 0 <br/>
</p> <h3>Showing peer information</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl peer show</dd>
</dl>
<p>peer: <br/> - primary nid: 10.148.0.8@o2ib <br/> Multi-Rail: True <br/> peer ni: <br/> - nid: 10.148.0.8@o2ib <br/> state: NA <br/> - primary nid: 10.148.0.20@o2ib <br/> Multi-Rail: True <br/> peer ni: <br/> - nid: 10.148.0.20@o2ib <br/> state: NA <br/> - nid: 10.148.0.25@o2ib <br/> state: NA <br/>
</p> <h3>Adding a UDSP</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl udsp add --src tcp --priority 1</dd>
</dl> <h3>Deleting a UDSP</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl udsp del --idx 0</dd>
</dl> <h3>Show UDSPs</h3>
<dl> 
<dt>•</dt> 
<dd>lnetctl udsp show</dd>
</dl>
<p>udsp: <br/> - idx: 0 <br/> src: tcp <br/> dst: NA <br/> rte: NA <br/> action: <br/> priority: 0</p>
 <h2>SEE ALSO</h2>
<p><b>lustre</b>(7)</p>
