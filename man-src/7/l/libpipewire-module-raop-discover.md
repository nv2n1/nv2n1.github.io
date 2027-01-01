---
title: "libpipewire-module-raop-discover(7)"
name: "libpipewire-module-raop-discover"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-raop-discover/"
description: "libpipewire-module-raop-discover – RAOP Discover"
---

<p>libpipewire-module-raop-discover – RAOP Discover</p> <h2>DESCRIPTION</h2>
<p>Automatically creates RAOP (Airplay) sink devices based on zeroconf information.</p>

<p>This module will load module-raop-sink for each announced stream that matches the rule with the create-stream action.</p>

<p>If no stream.rules are given, it will create a sink for all announced streams.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-raop-discover</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>raop.discover-local = allow discovery of local services as well. false by default.</li> <li>raop.latency.ms = latency for all streams in microseconds. This can be overwritten in the stream rules.</li> <li>stream.rules = &lt;rules&gt;: match rules, use create-stream actions. See <b>AirPlay Sink</b> for module properties.</li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-raop-discover.conf
context.modules = [
{   name = libpipewire-module-raop-discover
    args = {
        #raop.discover-local = false;
        #raop.latency.ms = 1000
        stream.rules = [
            {   matches = [
                    {    raop.ip = &quot;~.*&quot;
                         #raop.port = 1000
                         #raop.name = &quot;&quot;
                         #raop.hostname = &quot;&quot;
                         #raop.domain = &quot;&quot;
                         #raop.device = &quot;&quot;
                         #raop.transport = &quot;udp&quot; | &quot;tcp&quot;
                         #raop.encryption.type = &quot;none&quot; | &quot;RSA&quot; | &quot;auth_setup&quot; | &quot;fp_sap25&quot;
                         #raop.audio.codec = &quot;PCM&quot; | &quot;ALAC&quot; | &quot;AAC&quot; | &quot;AAC-ELD&quot;
                         #audio.channels = 2
                         #audio.format = &quot;S16&quot; | &quot;S24&quot; | &quot;S32&quot;
                         #audio.rate = 44100
                         #device.model = &quot;&quot;
                    }
                ]
                actions = {
                    create-stream = {
                        #raop.password = &quot;&quot;
                        stream.props = {
                            #target.object = &quot;&quot;
                            #media.class = &quot;Audio/Sink&quot;
                        }
                    }
                }
            }
        ]
    }
}
]</pre> <h2>SEE ALSO</h2>
<p><b>AirPlay Sink</b></p>
