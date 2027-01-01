---
title: "libpipewire-module-jack-tunnel(7)"
name: "libpipewire-module-jack-tunnel"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-jack-tunnel/"
description: "libpipewire-module-jack-tunnel – JACK Tunnel"
---

<p>libpipewire-module-jack-tunnel – JACK Tunnel</p> <h2>DESCRIPTION</h2>
<p>The jack-tunnel module provides a source or sink that tunnels all audio to a JACK server.</p>

<p>This module is usually used together with <b>JACK DBus detect</b> that will automatically load the tunnel with the right parameters based on dbus information.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-jack-tunnel</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>jack.library: the libjack to load, by default libjack.so.0 is searched in LIBJACK_PATH directories and then some standard library paths.</li> <li>jack.server: the name of the JACK server to tunnel to.</li> <li>jack.client-name: the name of the JACK client.</li> <li>jack.connect: if jack ports should be connected automatically. Can also be placed per stream.</li> <li>jack.connect-audio: An array of audio ports to connect to. Can also be placed per stream. An empty array will not connect anything, even when jack.connect is true.</li> <li>jack.connect-midi: An array of midi ports to connect to. Can also be placed per stream. An empty array will not connect anything, even when jack.connect is true.</li> <li>tunnel.mode: the tunnel mode, sink|source|duplex, default duplex</li> <li>midi.ports: the number of midi ports. Can also be added to the stream props.</li> <li>source.props: Extra properties for the source filter.</li> <li>sink.props: Extra properties for the sink filter.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>target.object</b> to specify the remote node.name or serial.id to link to</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A DUPLEX SINK/SOURCE</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-jack-tunnel.conf
context.modules = [
{   name = libpipewire-module-jack-tunnel
    args = {
        #jack.library     = libjack.so.0
        #jack.server      = null
        #jack.client-name = PipeWire
        #jack.connect     = true
        #jack.connect-audio = [ playback_1 playback_2 ]
        #jack.connect-midi = [ midi_playback_1 ]
        #tunnel.mode      = duplex
        #midi.ports       = 0
        #audio.channels   = 2
        #audio.position   = [ FL FR ]
        source.props = {
            # extra sink properties
        }
        sink.props = {
            # extra sink properties
        }
    }
}
]</pre>
