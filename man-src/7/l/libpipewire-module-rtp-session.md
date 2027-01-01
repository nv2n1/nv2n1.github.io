---
title: "libpipewire-module-rtp-session(7)"
name: "libpipewire-module-rtp-session"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-rtp-session/"
description: "libpipewire-module-rtp-session – RTP session"
---

<p>libpipewire-module-rtp-session – RTP session</p> <h2>DESCRIPTION</h2>
<p>The rtp-session module creates a media session that is announced with avahi/mDNS/Bonjour.</p>

<p>Other machines on the network that run a compatible session will see each other and will be able to send audio/midi between each other.</p>

<p>The session setup is based on apple-midi and is compatible with apple-midi when the session is using midi.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-rtp-session</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>control.ip =&lt;str&gt;: control IP address, default &quot;0.0.0.0&quot;</li> <li>control.port =&lt;int&gt;: control port, default &quot;0&quot;</li> <li>net.mtu = &lt;int&gt;: MTU to use, default 1280</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false sess.discover-local: discover local services as well, default false</li> <li>sess.min-ptime = &lt;int&gt;: minimum packet time in milliseconds, default 2</li> <li>sess.max-ptime = &lt;int&gt;: maximum packet time in milliseconds, default 20</li> <li>sess.latency.msec = &lt;int&gt;: receiver latency in milliseconds, default 100</li> <li>sess.name = &lt;str&gt;: a session name</li> <li>sess.ts-offset = &lt;int&gt;: an offset to apply to the timestamp, default -1 = random offset</li> <li>sess.ts-refclk = &lt;string&gt;: the name of a reference clock</li> <li>sess.media = &lt;string&gt;: the media type audio|midi|opus, default midi</li> <li>stream.props = {}: properties to be passed to the stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>media.name</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-rtp-session.conf
 context.modules = [
 {   name = libpipewire-module-rtp-session
     args = {
         #local.ifname = &quot;eth0&quot;
         #control.ip = &quot;0.0.0.0&quot;
         #control.port = 0
         #net.mtu = 1280
         #net.ttl = 1
         #net.loop = false
         #sess.discover-local = false
         #sess.min-ptime = 2
         #sess.max-ptime = 20
         #sess.name = &quot;PipeWire RTP stream&quot;
         #sess.media = &quot;audio&quot;
         stream.props = {
             node.name = &quot;rtp-sink&quot;
             #audio.format = &quot;S16BE&quot;
             #audio.rate = 48000
             #audio.channels = 2
             #audio.position = [ FL FR ]
         }
     }
}
]</pre>
<p><b>Since</b></p>
<p>0.3.60</p>
