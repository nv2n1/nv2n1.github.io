---
title: "libpipewire-module-pulse-tunnel(7)"
name: "libpipewire-module-pulse-tunnel"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-pulse-tunnel/"
description: "libpipewire-module-pulse-tunnel – Pulse Tunnel"
---

<p>libpipewire-module-pulse-tunnel – Pulse Tunnel</p> <h2>DESCRIPTION</h2>
<p>The pulse-tunnel module provides a source or sink that tunnels all audio to a remote PulseAudio connection.</p>

<p>It is usually used with the PulseAudio or module-protocol-pulse on the remote end to accept the connection.</p>

<p>This module is usually used together with module-zeroconf-discover that will automatically load the tunnel with the right parameters based on zeroconf information.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-pulse-tunnel</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>tunnel.mode: the desired tunnel to create, must be source or sink. (Default sink)</li> <li>pulse.server.address: the address of the PulseAudio server to tunnel to.</li> <li>pulse.latency: the latency to end-to-end latency in milliseconds to maintain (Default 200).</li> <li>reconnect.interval.ms: when the remote connection is broken, retry to connect with this interval in millisconds. A value of 0 disables recovery and will result in a module unload. (Default 0) (Since 1.1.0)</li> <li>stream.props: Extra properties for the local stream.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.latency</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>target.object</b> to specify the remote node.name or serial.id to link to</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A VIRTUAL SINK</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-pulse-tunnel.conf
context.modules = [
{   name = libpipewire-module-pulse-tunnel
    args = {
        tunnel.mode = sink
        # Set the remote address to tunnel to
        pulse.server.address = &quot;tcp:192.168.1.126&quot;
        #pulse.latency = 200
        #reconnect.interval.ms = 0
        #audio.rate=&lt;sample rate&gt;
        #audio.channels=&lt;number of channels&gt;
        #audio.position=&lt;channel map&gt;
        #target.object=&lt;remote target name&gt;
        stream.props = {
            # extra sink properties
        }
    }
}
]</pre>
