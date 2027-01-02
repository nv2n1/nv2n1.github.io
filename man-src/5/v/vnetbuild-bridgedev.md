---
title: "vnetbuild-bridgedev(5)"
name: "vnetbuild-bridgedev"
section: "5"
letter: "v"
url: "/docs/linux/man/5-vnetbuild-bridgedev/"
description: "vnetbuild.conf – VNetBuild configuration file"
---

<p>vnetbuild.conf – VNetBuild configuration file</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>host *ID*
    dev *DEVICE* [ *ID*/*PAIRDEV* ] [ *IP*/*MASK*... ]
    ...
    bridgedev *BRIDGE* [ *DEVICE*... ] [ *IP*/*MASK*... ]
    ...
    route *ROUTECMD*
    ...
    pre_up *DEVICE* *CUSTOMCMD*
    ...
    exec *CUSTOMCMD*
    ...
...
switch *ID*
    dev *DEVICE* [ *ID*/*PAIRDEV* ]
    ...
    pre_up *DEVICE* *CUSTOMCMD*
    ...
    exec *CUSTOMCMD*
    ...
...
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>There is no default configuration file for vnetbuild(1); one must always be specified on the command line.</p>
<p>The configuration file defines a set of namespaces that will be operated on.</p>
<p>VNetBuild defines two types of namespace, a host and a switch. Any number of each may be specified, with any number of configuration statements in each.</p>
<dl> 
<dt>Note</dt> 
<dd>The Linux kernel does not see any difference between a host and a switch namespace. VNetBuild provides the distinction to make it easy build full virtual networks.</dd>
</dl> <h2>NAMESPACE DEFINITIONS</h2>
<p>Namespace definitions come in two types, host and switch. Simply provide a simple unique alphanumeric <i>ID</i>. Any subsequent statements apply to this namespace until the next host or switch statement.</p>
<p>A host definition is designed to work like a physical machine. It allows you to specify any number of dev entries for network interfaces, with their IP addresses. You can also define any number of Linux bridges with bridgedev to add your defined interfaces to.</p>
<p>A host also allows any number of custom exec commands for extensibility and provides a route statement to deal with the common case of wanting to add network routes to the host.</p>
<p>A switch definition is designed to work like a physical network switch. It allows you to add any number of dev entries (and also custom exec commands for extensibility) but nothing else.</p>
<p>In addition, dev entries in a switch may only specify device names, they cannot have an IP address associated. A switch has a bridge automatically created in it and all dev entries are automatically added to it.</p> <h2>CONFIGURATION STATEMENTS</h2>
<dl> 
<dt>dev <i>DEVICE</i> ...</dt> 
<dd>Define a virtual ethernet device, <i>DEVICE</i> in a host or switch.</dd>
</dl> <p>Devices must exist in pairs. A dev must first be defined unpaired in a namespace, then some subsequent dev must define the pair:</p>
<dl> 
 
<dd> <pre>host a
  dev veth0
host b
  dev vppp0 a/veth0
    </pre> </dd>
</dl>
<p>Any <i>DEVICE</i> name which is acceptable to the Linux kernel may be used. We recommend sticking to e.g. veth0, vppp0 etc. to make it clear that they are virtual and also how you are thinking of the device in terms of your setup. Devices will be created as type veth, irrespective of what you call them.</p>
<p>Hosts may optionally specify one or more <i>IP</i>/<i>MASK</i> values which will be applied (along with the calculated broadcast address) automatically, e.g.:</p>
<dl> 
 
<dd> <pre>host a
  dev veth0 10.0.0.1/8 192.168.1.2/24
host b
  dev vppp0 a/veth0 10.0.0.2/8 192.168.1.3/24
    </pre> </dd>
</dl>
<p>A dev may not specify an IP address if it is in a switch. Switches exist just to tie together multiple devices in hosts, just like a physical network switch.</p> <dl> 
<dt>bridgedev <i>BRIDGE</i> ...</dt> 
<dd>Define an ethernet bridge, <i>BRIDGE</i> in a host. These are setup automatically using <a href="/docs/linux/man/8-ip/">ip</a>(8) and shown with <a href="/docs/linux/man/8-bridge/">bridge</a>(8).</dd>
</dl> <p>A bridge can specify network devices from its own namespace to be automatically added, as well as its own IP address(es).</p>
<dl> 
 
<dd> <pre>host a
  dev veth0
  dev veth1 otherns/vdev0
  bridgedev vbr0 veth0 veth1 10.0.0.3/8
    </pre> </dd>
</dl>
<p>Devices included in a bridge generally do not need their own IP address (although that is permitted).</p>
<p>Bridges cannot have a pair themselves, but any devices added to a bridge need a pair as usual.</p> <dl> 
<dt>route <i>ROUTECMD</i></dt> 
<dd>Specify an additional network route for a host.</dd>
</dl> <p>Most commonly to add a default route from hosts on a “LAN” to the machine that acts as a gateway, e.g.:</p>
<dl> 
 
<dd> <pre>route default via 10.0.0.254
    </pre> </dd>
</dl>
<p>The syntax of <i>ROUTECMD</i> is anything that can fit this pattern:</p>
<dl> 
 
<dd> <pre>ip route add ROUTECMD
    </pre> </dd>
</dl>
<p>See <a href="/docs/linux/man/8-ip/">ip</a>(8) and <a href="/docs/linux/man/8-ip-route/">ip-route</a>(8) for help adding routes. If you want to do anything more complex than simply adding routes, use the exec configuration statement.</p> <dl> 
<dt>pre_up <i>DEVICE</i> <i>CUSTOMCMD</i></dt> 
<dd>Execute custom commands in a host or switch just before bringing up the specified device. All of the pre_up statements for a device are combined and executed in the namespace.</dd>
</dl> <p>In addition to any explicitly defined interfaces, switches have an implicit bridge device called switch which can also be used in pre_up commands.</p>
<p>Bridges always start after other devices, so to run a command after all everything has been created but before any interfaces are up, you can make use of pre_up on the first defined dev.</p>
<p>See below for some common uses for custom pre_up and exec commands.</p> <dl> 
<dt>exec <i>CUSTOMCMD</i></dt> 
<dd>Execute a custom command in a host or switch once the rest of the namespace setup is complete.</dd>
</dl> <p>Once all the namespaces are created, the final step in setting each one up is to have its exec statements combined and executed.</p>
<p>It is roughly the equivalent to writing your own script and executing it after vnetbuild start has finished:</p>
<dl> 
 
<dd> <pre>sudo ip netns exec myns ./myscript.sh
    </pre> </dd>
</dl>
<p>See below for some common uses for custom pre_up and exec commands.</p> <h2>COMMON CUSTOM COMMANDS</h2>
<p>For the most part it doesn’t matter whether these commands are used in pre_up or exec operations - the only difference is when they will execute, so e.g. if you want a firewall in place before any interfaces come up then start it from the pre_up of the first device. If you only want the firewall after all devices are up, put it in exec, e.g.:</p>
<dl> 
 
<dd> <pre>host myfirewall
    ...
    exec firehol myfirewall.conf start
    </pre> </dd>
</dl>
<p>Forwarding is not enabled by the Linux kernel when a namespace is first created. This can be easily done for any hosts that need to forward traffic:</p>
<dl> 
 
<dd> <pre>host mygateway
    ...
    exec echo 1 &gt; /proc/sys/net/ipv4/ip_forward
    </pre> </dd>
</dl>
<p>The exec operates in the mygateway namespace so your host is not affected.</p>
<p>Bridges are created without STP being enabled. To enable STP to ensure loops are not created, the following can be done:</p>
<dl> 
 
<dd> <pre>host myhost
    bridgedev vbr0 ...
    ...
    pre_up vbr0 echo 2 &gt; /sys/class/net/vbr0/bridge/stp_state
switch myswitch
    ...
    pre_up switch echo 2 &gt; /sys/class/net/vbr0/bridge/stp_state
    </pre> </dd>
</dl>
<p>You could also use brctl stp vbr0 on and brctl stp switch on instead of setting the values directly. To disable multicast snooping you can use exactly the same method e.g.:</p>
<dl> 
 
<dd> <pre>switch myswitch
    ...
    pre_up switch echo 0 &gt; /sys/class/net/switch/bridge/multicast_snooping
    </pre> </dd>
</dl>
<p>It is possible to run firehol within a namespace to set up custom</p>
<p>Logs from network namespaces are not included in the normal system logs. To enable iptables logging you must start an instance of ulogd(8) in the namespace and use <i>ULOG</i> or <i>NFLOG</i> logging. For FireHOL, that means set FIREHOL_LOG_MODE=ULOG or FIREHOL_LOG_MODE=NFLOG. Note that <i>NFLOG</i> only works with ulogd version 2.</p>
<p>The default configuration for ulogd(8) is /etc/ulogd.conf. Assuming the default place it will write iptables logs to is /var/log/ulog/syslogemu.log (otherwise change the sed command as required), it is simple to set up per-namespace logging:</p>
<dl> 
 
<dd> <pre>host mygateway
  ...
  exec sed 's:/var/log/ulog/syslogemu.log:/var/log/ulog/mygateway.log:' /etc/ulogd.conf &gt; $NSTMP/ulogd.conf
  exec /usr/sbin/ulogd -d -c $NSTMP/ulogd.conf
    </pre> </dd>
</dl>
<p>The -d flag to ulogd(8) makes it become a daemon; when vnetbuild stop executes it will automatically kill any programs running in the namespaces is is stopping, which includes the logging daemon.</p>
<p>The configuration file will get cleaned as soon as vnetbuild start is finished. To be able to access such files you need to write them to a location not under $NSTMP or create them outside the vnetbuild configuration altogether.</p> <h2>EXAMPLE</h2>
<p>A simple LAN arrangement with two hosts, one of which is a gateway to third host:</p>
<dl> 
 
<dd> <pre>host host01
  dev veth0 10.0.0.1/8
  dev vppp0 192.168.0.1/24
  exec echo 1 &gt; /proc/sys/net/ipv4/ip_forward
  route default via 192.168.0.1
host host02
  dev veth0 10.0.0.2/8
  route default via 10.0.0.1
switch lan
  dev d01 host01/veth0
  dev d02 host02/veth0
host extern01
  dev veth0 host01/vppp0 192.168.0.254/24
  route default via 192.168.0.1
  exec echo 1 &gt; /proc/sys/net/ipv4/ip_forward
    </pre> </dd>
</dl> <h2>LIMITATIONS</h2>
<p>When created, the namespaces setup by vnetbuild are completely disconnected from any real network. There is no way of defining such a connection in the vnetbuild configuration as allowing it would lead to conflicts with the normal network setup tools and configuration files in most distributions.</p>
<p>It is possible to arrange your network so you can connect real devices into one or more network namespaces. For the general approach see this http://lists.firehol.org/pipermail/firehol-support/2015-April/003043.html mailing list post.</p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>vnetbuild(1) - VNetBuild program</dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/">FireHOL Website</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/vnetbuild-manual.pdf">VNetBuild Online PDF Manual</a></dd> 
<dt>•</dt> 
<dd><a href="http://firehol.org/documentation/">VNetBuild Online Documentation</a></dd> 
<dt>•</dt> 
<dd><a href="http://manpages.ubuntu.com/manpages/trusty/man8/ip.8.html">ip(8)</a> - show/manipulate network devices</dd> 
<dt>•</dt> 
<dd><a href="http://manpages.ubuntu.com/manpages/trusty/man8/ip-route.8.html">ip-route(8)</a> - routing table management</dd> 
<dt>•</dt> 
<dd><a href="http://manpages.ubuntu.com/manpages/trusty/man8/bridge.8.html">bridge(8)</a> - routing table management</dd> 
<dt>•</dt> 
<dd><a href="http://manpages.ubuntu.com/manpages/trusty/man8/ulogd.8.html">ulogd(8)</a> - netfilter/iptables logging daemon</dd>
</dl> <h2>AUTHORS</h2>
<p>FireHOL Team.</p>
