---
title: "libpipewire-module-raop-sink(7)"
name: "libpipewire-module-raop-sink"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-raop-sink/"
description: "libpipewire-module-raop-sink – AirPlay Sink"
---

<p>libpipewire-module-raop-sink – AirPlay Sink</p> <h2>DESCRIPTION</h2>
<p>Creates a new Sink to stream to an Airplay device.</p>

<p>Normally this sink is automatically created with <b>RAOP Discover</b> with the right parameters but it is possible to manually create a RAOP sink as well.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-raop-sink</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>raop.ip: The ip address of the remote end.</li> <li>raop.port: The port of the remote end.</li> <li>raop.name: The name of the remote end.</li> <li>raop.hostname: The hostname of the remote end.</li> <li>raop.transport: The data transport to use, one of &quot;udp&quot; or &quot;tcp&quot;. Defaults to &quot;udp&quot;.</li> <li>raop.encryption.type: The encryption type to use. One of &quot;none&quot;, &quot;RSA&quot; or &quot;auth_setup&quot;. Default is &quot;none&quot;.</li> <li>raop.audio.codec: The audio codec to use. Needs to be &quot;PCM&quot;. Defaults to &quot;PCM&quot;.</li> <li>raop.password: The password to use.</li> <li>stream.props = {}: properties to be passed to the sink stream</li>
</ul>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-raop-sink.conf
context.modules = [
{   name = libpipewire-module-raop-sink
    args = {
        # Set the remote address to tunnel to
        raop.ip = &quot;127.0.0.1&quot;
        raop.port = 8190
        raop.name = &quot;my-raop-device&quot;
        raop.hostname = &quot;My Service&quot;
        #raop.transport = &quot;udp&quot;
        raop.encryption.type = &quot;RSA&quot;
        #raop.audio.codec = &quot;PCM&quot;
        #raop.password = &quot;****&quot;
        #audio.format = &quot;S16&quot;
        #audio.rate = 44100
        #audio.channels = 2
        #audio.position = [ FL FR ]
        stream.props = {
            # extra sink properties
        }
    }
}
]</pre> <h2>SEE ALSO</h2>
<p><b>RAOP Discover</b></p>
