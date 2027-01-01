---
title: "libpipewire-modules(7)"
name: "libpipewire-modules"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-modules/"
description: "libpipewire-modules – PipeWire modules"
---

<p>libpipewire-modules – PipeWire modules</p>
 <h2>DESCRIPTION</h2>
<p>A PipeWire module is effectively a PipeWire client running inside <a href="/docs/linux/man/1-pipewire/">pipewire</a>(1) which can host multiple modules. Usually modules are loaded when they are listed in the configuration files. For example the default configuration file loads several modules:</p>

<pre>context.modules = [
    ...
    # The native communication protocol.
    {   name = libpipewire-module-protocol-native }
    # The profile module. Allows application to access profiler
    # and performance data. It provides an interface that is used
    # by pw-top and pw-profiler.
    {   name = libpipewire-module-profiler }
    # Allows applications to create metadata objects. It creates
    # a factory for Metadata objects.
    {   name = libpipewire-module-metadata }
    # Creates a factory for making devices that run in the
    # context of the PipeWire server.
    {   name = libpipewire-module-spa-device-factory }
    ...
]
</pre> <h2>KNOWN MODULES</h2>
<ul> <li><b>libpipewire-module-access(7)</b></li> <li><b>libpipewire-module-adapter(7)</b></li> <li><b>libpipewire-module-avb(7)</b></li> <li><b>libpipewire-module-client-device(7)</b></li> <li><b>libpipewire-module-client-node(7)</b></li> <li><b>libpipewire-module-combine-stream(7)</b></li> <li><b>libpipewire-module-echo-cancel(7)</b></li> <li><b>libpipewire-module-example-filter(7)</b></li> <li><b>libpipewire-module-example-sink(7)</b></li> <li><b>libpipewire-module-example-source(7)</b></li> <li><b>libpipewire-module-fallback-sink(7)</b></li> <li><b>libpipewire-module-ffado-driver(7)</b></li> <li><b>libpipewire-module-filter-chain(7)</b></li> <li><b>libpipewire-module-jack-tunnel(7)</b></li> <li><b>libpipewire-module-jackdbus-detect(7)</b></li> <li><b>libpipewire-module-link-factory(7)</b></li> <li><b>libpipewire-module-loopback(7)</b></li> <li><b>libpipewire-module-metadata(7)</b></li> <li><b>libpipewire-module-netjack2-driver(7)</b></li> <li><b>libpipewire-module-netjack2-manager(7)</b></li> <li><b>libpipewire-module-parametric-equalizer(7)</b></li> <li><b>libpipewire-module-pipe-tunnel(7)</b></li> <li><b>libpipewire-module-portal(7)</b></li> <li><b>libpipewire-module-profiler(7)</b></li> <li><b>libpipewire-module-protocol-native(7)</b></li> <li><b>libpipewire-module-protocol-pulse(7)</b></li> <li><b>libpipewire-module-protocol-simple(7)</b></li> <li><b>libpipewire-module-pulse-tunnel(7)</b></li> <li><b>libpipewire-module-rt(7)</b></li> <li><b>libpipewire-module-raop-discover(7)</b></li> <li><b>libpipewire-module-raop-sink(7)</b></li> <li><b>libpipewire-module-rtp-sap(7)</b></li> <li><b>libpipewire-module-rtp-session(7)</b></li> <li><b>libpipewire-module-rtp-source(7)</b></li> <li><b>libpipewire-module-rtp-sink(7)</b></li> <li><b>libpipewire-module-spa-node(7)</b></li> <li><b>libpipewire-module-spa-node-factory(7)</b></li> <li><b>libpipewire-module-spa-device(7)</b></li> <li><b>libpipewire-module-spa-device-factory(7)</b></li> <li><b>libpipewire-module-snapcast-discover(7)</b></li> <li><b>libpipewire-module-vban-recv(7)</b></li> <li><b>libpipewire-module-vban-send(7)</b></li> <li><b>libpipewire-module-session-manager(7)</b></li> <li><b>libpipewire-module-zeroconf-discover(7)</b></li> <li><b>libpipewire-module-roc-source(7)</b></li> <li><b>libpipewire-module-roc-sink(7)</b></li> <li><b>libpipewire-module-x11-bell(7)</b></li>
</ul> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pipewire/">pipewire</a>(1)</b>, <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b></p>
