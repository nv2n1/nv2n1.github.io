---
title: "libpipewire-module-zeroconf-discover(7)"
name: "libpipewire-module-zeroconf-discover"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-zeroconf-discover/"
description: "libpipewire-module-zeroconf-discover – Zeroconf Discover"
---

<p>libpipewire-module-zeroconf-discover – Zeroconf Discover</p> <h2>DESCRIPTION</h2>
<p>Use zeroconf to detect and load module-pulse-tunnel with the right parameters.</p>

<p>This will automatically create sinks and sources to stream audio to/from remote PulseAudio servers. It also works with module-protocol-pulse.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-zeroconf-discover</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>pulse.discover-local = allow discovery of local services as well. false by default.</li> <li>pulse.latency: the latency to end-to-end latency in milliseconds to maintain (Default 200ms).</li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-zeroconf-discover.conf
context.modules = [
{   name = libpipewire-module-zeroconf-discover
    args = { }
}
]</pre>
