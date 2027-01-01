---
title: "libpipewire-module-vban-send(7)"
name: "libpipewire-module-vban-send"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-vban-send/"
description: "libpipewire-module-vban-send – VBAN sender"
---

<p>libpipewire-module-vban-send – VBAN sender</p> <h2>DESCRIPTION</h2>
<p>The vban-send module creates a PipeWire sink that sends audio and midi VBAN packets.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-vban-send</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>source.ip =&lt;str&gt;: source IP address, default &quot;0.0.0.0&quot;</li> <li>destination.ip =&lt;str&gt;: destination IP address, default &quot;127.0.0.1&quot;</li> <li>destination.port =&lt;int&gt;: destination port, default 6980</li> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>net.mtu = &lt;int&gt;: MTU to use, default 1500</li> <li>net.ttl = &lt;int&gt;: TTL to use, default 1</li> <li>net.loop = &lt;bool&gt;: loopback multicast, default false</li> <li>sess.min-ptime = &lt;int&gt;: minimum packet time in milliseconds, default 2</li> <li>sess.max-ptime = &lt;int&gt;: maximum packet time in milliseconds, default 20</li> <li>sess.name = &lt;str&gt;: a session name</li> <li>sess.media = &lt;string&gt;: the media type audio|midi, default audio</li> <li>stream.props = {}: properties to be passed to the stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>media.name</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-vban-send.conf
 context.modules = [
 {   name = libpipewire-module-vban-send
     args = {
         #local.ifname = &quot;eth0&quot;
         #source.ip = &quot;0.0.0.0&quot;
         #destination.ip = &quot;127.0.0.1&quot;
         #destination.port = 6980
         #net.mtu = 1500
         #net.ttl = 1
         #net.loop = false
         #sess.min-ptime = 2
         #sess.max-ptime = 20
         #sess.name = &quot;PipeWire VBAN stream&quot;
         #sess.media = &quot;audio&quot;
         #audio.format = &quot;S16LE&quot;
         #audio.rate = 44100
         #audio.channels = 2
         #audio.position = [ FL FR ]
         stream.props = {
             node.name = &quot;vban-sender&quot;
         }
     }
}
]</pre>
<p><b>Since</b></p>
<p>0.3.76</p>
