---
title: "libpipewire-module-rtp-sink(7)"
name: "libpipewire-module-rtp-sink"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-rtp-sink/"
description: "libpipewire-module-rtp-sink – RTP sink"
---

<p>libpipewire-module-rtp-sink – RTP sink</p> <h2>DESCRIPTION</h2>
<p>The rtp-sink module creates a PipeWire sink that sends audio RTP packets.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-rtp-sink</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>source.ip =&lt;str&gt;: source IP address, default &quot;0.0.0.0&quot;</li> <li>destination.ip =&lt;str&gt;: destination IP address, default &quot;224.0.0.56&quot;</li> <li>destination.port =&lt;int&gt;: destination port, default random between 46000 and 47024</li> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>net.mtu = &lt;int&gt;: MTU to use, default 1280</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false</li> <li>sess.min-ptime = &lt;float&gt;: minimum packet time in milliseconds, default 2</li> <li>sess.max-ptime = &lt;float&gt;: maximum packet time in milliseconds, default 20</li> <li>sess.name = &lt;str&gt;: a session name</li> <li>rtp.ptime = &lt;float&gt;: size of the packets in milliseconds, default up to MTU but between sess.min-ptime and sess.max-ptime</li> <li>rtp.framecount = &lt;int&gt;: number of samples per packet, default up to MTU but between sess.min-ptime and sess.max-ptime</li> <li>sess.latency.msec = &lt;float&gt;: target node latency in milliseconds, default as rtp.ptime</li> <li>sess.ts-offset = &lt;int&gt;: an offset to apply to the timestamp, default -1 = random offset</li> <li>sess.ts-refclk = &lt;string&gt;: the name of a reference clock</li> <li>sess.media = &lt;string&gt;: the media type audio|midi|opus, default audio</li> <li>stream.props = {}: properties to be passed to the stream</li> <li>aes67.driver-group = &lt;string&gt;: for AES67 streams, can be specified in order to allow the sink to be driven by a different node than the PTP driver.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>media.name</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-rtp-sink.conf
 context.modules = [
 {   name = libpipewire-module-rtp-sink
     args = {
         #local.ifname = &quot;eth0&quot;
         #source.ip = &quot;0.0.0.0&quot;
         #destination.ip = &quot;224.0.0.56&quot;
         #destination.port = 46000
         #net.mtu = 1280
         #net.ttl = 1
         #net.loop = false
         #sess.min-ptime = 2
         #sess.max-ptime = 20
         #sess.name = &quot;PipeWire RTP stream&quot;
         #sess.media = &quot;audio&quot;
         #audio.format = &quot;S16BE&quot;
         #audio.rate = 48000
         #audio.channels = 2
         #audio.position = [ FL FR ]
         stream.props = {
             node.name = &quot;rtp-sink&quot;
         }
     }
}
]</pre>
<p><b>Since</b></p>
<p>0.3.60</p>
