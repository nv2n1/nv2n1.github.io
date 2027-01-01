---
title: "libpipewire-module-example-sink(7)"
name: "libpipewire-module-example-sink"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-example-sink/"
description: "libpipewire-module-example-sink – Example Sink"
---

<p>libpipewire-module-example-sink – Example Sink</p> <h2>DESCRIPTION</h2>
<p>The example sink is a good starting point for writing a custom sink.</p>

<p>We refer to the source code for more information.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-example-sink</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>node.name: a unique name for the stream</li> <li>node.description: a human readable name for the stream</li> <li>stream.props = {}: properties to be passed to the stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>node.latency</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-example-sink.conf
context.modules = [
{   name = libpipewire-module-example-sink
    args = {
        node.name = &quot;example_sink&quot;
        node.description = &quot;My Example Sink&quot;
        stream.props = {
            audio.position = [ FL FR ]
        }
    }
}
]</pre>
