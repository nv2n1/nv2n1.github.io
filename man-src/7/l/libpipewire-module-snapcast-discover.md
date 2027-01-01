---
title: "libpipewire-module-snapcast-discover(7)"
name: "libpipewire-module-snapcast-discover"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-snapcast-discover/"
description: "libpipewire-module-snapcast-discover – Snapcast Discover"
---

<p>libpipewire-module-snapcast-discover – Snapcast Discover</p> <h2>DESCRIPTION</h2>
<p>Automatically creates a Snapcast sink device based on zeroconf information.</p>

<p>This module will load module-protocol-simple for each announced stream that matches the rule with the create-stream action and passes the properties to the module.</p>

<p>If no stream.rules are given, it will create a sink for all announced snapcast servers.</p>

<p>A new stream will be created on the snapcast server with the given snapcast.stream-name or PipeWire-&lt;hostname&gt;. You will need to route this new stream to clients with the snapcast control application.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-snapcast-discover</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>snapcast.discover-local = allow discovery of local services as well. false by default.</li> <li>stream.rules = &lt;rules&gt;: match rules, use create-stream actions. See <b>Protocol Simple</b> for module properties.</li>
</ul> <h3>stream.rules matches</h3>
<ul> <li>snapcast.ip: the IP address of the snapcast server</li> <li>snapcast.port: the port of the snapcast server</li> <li>snapcast.ifindex: the interface index where the snapcast announcement was received.</li> <li>snapcast.ifname: the interface name where the snapcast announcement was received.</li> <li>snapcast.name: the name of the snapcast server</li> <li>snapcast.hostname: the hostname of the snapcast server</li> <li>snapcast.domain: the domain of the snapcast server</li>
</ul> <h3>stream.rules create-stream</h3>
<p>In addition to all the properties that can be passed to <b>Protocol Simple</b>, you can also set:</p>

<ul> <li>snapcast.stream-name: The name of the stream on a snapcast server.</li> <li>node.name: The name of the sink that is created on the sender.</li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-snapcast-discover.conf
context.modules = [
{   name = libpipewire-module-snapcast-discover
    args = {
        stream.rules = [
            {   matches = [
                    {    snapcast.ip = &quot;~.*&quot;
                         #snapcast.port = 1000
                         #snapcast.ifindex = 1
                         #snapcast.ifname = eth0
                         #snapcast.name = &quot;&quot;
                         #snapcast.hostname = &quot;&quot;
                         #snapcast.domain = &quot;&quot;
                    }
                ]
                actions = {
                    create-stream = {
                        #audio.rate = 44100
                        #audio.format = S16LE   # S16LE, S24_32LE, S32LE
                        #audio.channels = 2
                        #audio.position = [ FL FR ]
                        #
                        # The stream name as is appears on the snapcast
                        # server:
                        #snapcast.stream-name = &quot;PipeWire&quot;
                        #
                        # The name of the sink on the sender:
                        #node.name = &quot;Snapcast Sink&quot;
                        #
                        #capture = true
                        #server.address = [ &quot;tcp:4711&quot; ]
                        #capture.props = {
                            #target.object = &quot;&quot;
                            #node.latency = 2048/48000
                            #media.class = &quot;Audio/Sink&quot;
                        #}
                    }
                }
            }
        ]
    }
}
]</pre> <h2>SEE ALSO</h2>
<p><b>Protocol Simple</b></p>
