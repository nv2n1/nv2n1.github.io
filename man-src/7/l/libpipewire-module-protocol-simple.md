---
title: "libpipewire-module-protocol-simple(7)"
name: "libpipewire-module-protocol-simple"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-protocol-simple/"
description: "libpipewire-module-protocol-simple – Protocol Simple"
---

<p>libpipewire-module-protocol-simple – Protocol Simple</p> <h2>DESCRIPTION</h2>
<p>The simple protocol provides a bidirectional audio stream on a network socket.</p>

<p>It is meant to be used with the simple protocol player app, available on Android to play and record a stream.</p>

<p>Each client that connects will create a capture and/or playback stream, depending on the configuration options.</p>

<p>You can also use it to feed audio data to other clients such as the snapcast server.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-protocol-simple</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>capture: boolean if capture is enabled. This will create a capture stream or sink for each connected client.</li> <li>playback: boolean if playback is enabled. This will create a playback or source stream for each connected client.</li> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>local.ifaddress = &lt;str&gt;: interface address to use</li> <li>server.address = []: an array of server addresses to listen on as tcp:(&lt;ip&gt;:)&lt;port&gt;.</li> <li>capture.props: optional properties for the capture stream</li> <li>playback.props: optional properties for the playback stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.rate</b></li> <li><b>audio.format</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.latency</b></li> <li><b>node.rate</b></li> <li><b>stream.capture.sink</b></li> <li><b>node.name</b></li> <li><b>target.object</b></li>
</ul>
<p>By default the server will work with stereo 16 bits samples at 44.1KHz.</p>
 <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-protocol-simple.conf
context.modules = [
{   name = libpipewire-module-protocol-simple
    args = {
        # Provide capture stream, clients can capture data from PipeWire
        capture = true
        #
        # Provide playback stream, client can send data to PipeWire for playback
        playback = true
        #
        #audio.rate = 44100
        #audio.format = S16
        #audio.channels = 2
        #audio.position = [ FL FR ]
        #
        # The addresses this server listens on for new
        # client connections
        server.address = [
            &quot;tcp:4711&quot;
        ]
        capture.props = {
            # The node name or id to use for capture.
            #target.object = null
            #
            # To make the capture stream capture the monitor ports
            #stream.capture.sink = false
            #
            # Make this a sink instead of a capture stream
            #media.class = Audio/Sink
        }
        playback.props = {
            # The node name or id to use for playback.
            #target.object = null
            #
            # Make this a source instead of a playback stream
            #media.class = Audio/Source
        }
    }
}
]</pre> <h2>EXAMPLE CONFIGURATION FOR A SNAPCAST SERVER</h2>
<pre> context.modules = [
 {   name = libpipewire-module-protocol-simple
     args = {
         # Provide sink
         capture = true
         audio.rate = 48000
         audio.format = S16
         audio.channels = 2
         audio.position = [ FL FR ]
         # The addresses this server listens on for new
         # client connections
         server.address = [
             &quot;tcp:4711&quot;
         ]
         capture.props = {
             # Make this a sink instead of a capture stream
             media.class = Audio/Sink
         }
     }
 }
 ]
 On the snapcast server, add the following to the `snapserver.conf` file:
\code{.unparsed}
 [stream]
 sampleformat =  48000:16:2
 source = tcp://127.0.0.1:4711?name=PipeWireSnapcast&amp;mode=client</pre>
<p>Snapcast will try to connect to the protocol-simple server and fetch the samples from it. Snapcast tries to reconnect when the connection is somehow broken.</p>
