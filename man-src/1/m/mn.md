---
title: "mn(1)"
name: "mn"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mn/"
description: "mn – create a Mininet network."
---

<p>mn – create a Mininet network.</p> <h2>SYNOPSIS</h2>
<pre><code>mn [options]</code></pre><h2>DESCRIPTION</h2>
<p>(type mn <b>-h</b> for details)</p>
<p>The mn utility creates Mininet network from the command line. It can create parametrized topologies, invoke the Mininet CLI, and run tests.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--switch</b>=<i>SWITCH</i></dt> 
<dd>default|ivs|lxbr|ovs|ovsbr|ovsk|user[,param=value...] user=UserSwitch ovs=OVSSwitch ovsbr=OVSBridge ovsk=OVSSwitch ivs=IVSSwitch lxbr=LinuxBridge default=OVSSwitch</dd> 
<dt><b>--host</b>=<i>HOST</i></dt> 
<dd>cfs|proc|rt[,param=value...] proc=Host rt=CPULimitedHost{'sched': 'rt'} cfs=CPULimitedHost{'sched': 'cfs'}</dd> 
<dt><b>--controller</b>=<i>CONTROLLER</i></dt> 
<dd>default|none|nox|ovsc|ref|remote|ryu[,param=value...] ref=Controller ovsc=OVSController nox=NOX remote=RemoteController ryu=Ryu default=DefaultController none=NullController</dd> 
<dt><b>--link</b>=<i>LINK</i></dt> 
<dd>default|ovs|tc|tcu[,param=value...] default=Link tc=TCLink tcu=TCULink ovs=OVSLink</dd> 
<dt><b>--topo</b>=<i>TOPO</i></dt> 
<dd>linear|minimal|reversed|single|torus|tree[,param=value ...] minimal=MinimalTopo linear=LinearTopo reversed=SingleSwitchReversedTopo single=SingleSwitchTopo tree=TreeTopo torus=TorusTopo</dd> 
<dt><b>-c</b>, <b>--clean</b></dt> 
<dd>clean and exit</dd> 
<dt><b>--custom</b>=<i>CUSTOM</i></dt> 
<dd>read custom classes or params from .py file(s)</dd> 
<dt><b>--test</b>=<i>TEST</i></dt> 
<dd>pingall|pingpair|iperf|iperfudp|all|none|build</dd> 
<dt><b>-x</b>, <b>--xterms</b></dt> 
<dd>spawn xterms for each node</dd> 
<dt><b>-i</b> IPBASE, <b>--ipbase</b>=<i>IPBASE</i></dt> 
<dd>base IP address for hosts</dd> 
<dt><b>--mac</b></dt> 
<dd>automatically set host MACs</dd> 
<dt><b>--arp</b></dt> 
<dd>set all-pairs ARP entries</dd> 
<dt><b>-v</b> VERBOSITY, <b>--verbosity</b>=<i>VERBOSITY</i></dt> 
<dd>debug|info|output|warning|warn|error|critical</dd> 
<dt><b>--innamespace</b></dt> 
<dd>sw and ctrl in namespace?</dd> 
<dt><b>--listenport</b>=<i>LISTENPORT</i></dt> 
<dd>base port for passive switch listening</dd> 
<dt><b>--nolistenport</b></dt> 
<dd>don't use passive listening port</dd> 
<dt><b>--pre</b>=<i>PRE</i></dt> 
<dd>CLI script to run before tests</dd> 
<dt><b>--post</b>=<i>POST</i></dt> 
<dd>CLI script to run after tests</dd> 
<dt><b>--pin</b></dt> 
<dd>pin hosts to CPU cores (requires <b>--host</b> cfs or <b>--host</b> rt)</dd> 
<dt><b>--nat</b></dt> 
<dd>[option=val...] adds a NAT to the topology that connects Mininet hosts to the physical network. Warning: This may route any traffic on the machine that uses Mininet's IP subnet into the Mininet network. If you need to change Mininet's IP subnet, see the <b>--ipbase</b> option.</dd> 
<dt><b>--version</b></dt> 
<dd>prints the version and exits</dd> 
<dt><b>-w</b>, <b>--wait</b></dt> 
<dd>wait for switches to connect</dd> 
<dt><b>-t</b> WAIT, <b>--twait</b>=<i>WAIT</i></dt> 
<dd>timed wait (s) for switches to connect</dd> 
<dt><b>--cluster</b>=<i>server1</i>,server2...</dt> 
<dd>run on multiple servers (experimental!)</dd> 
<dt><b>--placement</b>=<i>block</i>|random</dt> 
<dd>node placement for <b>--cluster</b> (experimental!)</dd>
</dl>
