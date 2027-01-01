---
title: "libpipewire-module-netjack2-manager(7)"
name: "libpipewire-module-netjack2-manager"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-netjack2-manager/"
description: "libpipewire-module-netjack2-manager – Netjack2 manager"
---

<p>libpipewire-module-netjack2-manager – Netjack2 manager</p> <h2>DESCRIPTION</h2>
<p>The netjack2 manager module listens for new netjack2 driver messages and will start a communication channel with them.</p>

<p>Messages are received on a (typically) multicast address.</p>

<p>Normally, the driver will specify the number of send and receive channels it wants to set up with the manager. If the driver however specifies a don't-care value of -1, the audio.ports and midi.ports configuration values of the manager are used.</p>

<p>The manager will create the corresponding streams to send and receive data to/from the drivers. These are usually sink and sources but with the netjack2.connect property, these will be streams that will be autoconnected to the default source and sink by the session manager.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-netjack2-manager</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>net.ip =&lt;str&gt;: multicast IP address, default &quot;225.3.19.154&quot;</li> <li>net.port =&lt;int&gt;: control port, default &quot;19000&quot;</li> <li>net.mtu = &lt;int&gt;: MTU to use, default 1500</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false</li> <li>netjack2.connect: if jack ports should be connected automatically. Can also be placed per stream, default false.</li> <li>netjack2.sample-rate: the sample rate to use, default 48000</li> <li>netjack2.period-size: the buffer size to use, default 1024</li> <li>netjack2.encoding: the encoding, float|opus|int, default float</li> <li>netjack2.kbps: the number of kilobits per second when encoding, default 64</li> <li>audio.ports: the number of audio ports. Can also be added to the stream props. This is the default suggestion for drivers that don't specify any number of audio channels.</li> <li>midi.ports: the number of midi ports. Can also be added to the stream props. This is the default suggestion for drivers that don't specify any number of midi channels.</li> <li>audio.position: default channel position for the number of audio.ports.</li> <li>source.props: Extra properties for the source filter.</li> <li>sink.props: Extra properties for the sink filter.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>target.object</b> to specify the remote node.name or serial.id to link to</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A DUPLEX SINK/SOURCE</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-netjack2-manager.conf
context.modules = [
{   name = libpipewire-module-netjack2-manager
    args = {
        #netjack2.connect     = true
        #netjack2.sample-rate = 48000
        #netjack2.period-size = 1024
        #netjack2.encoding    = float # float|opus
        #netjack2.kbps        = 64
        #audio.ports          = 0
        #midi.ports           = 0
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
