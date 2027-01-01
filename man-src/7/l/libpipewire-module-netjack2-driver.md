---
title: "libpipewire-module-netjack2-driver(7)"
name: "libpipewire-module-netjack2-driver"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-netjack2-driver/"
description: "libpipewire-module-netjack2-driver – Netjack2 driver"
---

<p>libpipewire-module-netjack2-driver – Netjack2 driver</p> <h2>DESCRIPTION</h2>
<p>The netjack2-driver module provides a source or sink that is following a netjack2 manager.</p>

<p>It is meant to be used over stable (ethernet) network connections with minimal latency and jitter.</p>

<p>The driver normally decides how many ports it will send and receive from the manager. By default however, these values are set to -1 so that the manager decides on the number of ports.</p>

<p>With the global or per stream audio.port and midi.ports properties this behaviour can be adjusted.</p>

<p>The driver will send out UDP messages on a (typically) multicast address to inform the manager of the available driver. This will then instruct the manager to configure and start the driver.</p>

<p>On the driver side, a sink and/or source with the specified numner of audio and midi ports will be created. On the manager side there will be a corresponding source and/or sink created respectively.</p>

<p>The driver will be scheduled with exactly the same period as the manager but with a configurable number of periods of delay (see netjack2.latency, default 2).</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-netjack2-driver</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>driver.mode: the driver mode, sink|source|duplex, default duplex. This set the per stream audio.port and midi.ports default from -1 to 0. sink mode defaults to no source ports, source mode to no sink ports and duplex leaves the defaults as they are.</li> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>net.ip =&lt;str&gt;: multicast IP address, default &quot;225.3.19.154&quot;</li> <li>net.port =&lt;int&gt;: control port, default 19000</li> <li>net.mtu = &lt;int&gt;: MTU to use, default 1500</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false</li> <li>source.ip =&lt;str&gt;: IP address to bind to, default &quot;0.0.0.0&quot;</li> <li>source.port =&lt;int&gt;: port to bind to, default 0 (allocate)</li> <li>netjack2.client-name: the name of the NETJACK2 client.</li> <li>netjack2.latency: the latency in cycles, default 2</li> <li>audio.ports: the number of audio ports. Can also be added to the stream props. A value of -1 will configure to the number of audio ports on the manager.</li> <li>midi.ports: the number of midi ports. Can also be added to the stream props. A value of -1 will configure to the number of midi ports on the manager.</li> <li>source.props: Extra properties for the source filter.</li> <li>sink.props: Extra properties for the sink filter.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>target.object</b> to specify the remote node.name or serial.id to link to</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A DUPLEX SINK/SOURCE</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-netjack2-driver.conf
context.modules = [
{   name = libpipewire-module-netjack2-driver
    args = {
        #netjack2.client-name = PipeWire
        #netjack2.latency     = 2
        #midi.ports           = 0
        #audio.ports          = -1
        #audio.channels       = 2
        #audio.position       = [ FL FR ]
        source.props = {
            # extra source properties
        }
        sink.props = {
            # extra sink properties
        }
    }
}
]</pre>
