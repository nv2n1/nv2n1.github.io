---
title: "libpipewire-module-jackdbus-detect(7)"
name: "libpipewire-module-jackdbus-detect"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-jackdbus-detect/"
description: "libpipewire-module-jackdbus-detect – JACK DBus detect"
---

<p>libpipewire-module-jackdbus-detect – JACK DBus detect</p> <h2>DESCRIPTION</h2>
<p>Automatically creates a sink/source when a jackdbus server is started and connect to JACK.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-jackdbus-detect</p>
 <h2>MODULE OPTIONS</h2>
<p>There are no module-specific options, all arguments are passed to <b>JACK Tunnel</b>.</p>
 <h2>CONFIG OVERRIDE</h2>
<p>A module.jackdbus-detect.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-jack-dbus-detect-args.conf
module.jackdbus-detect.args = {
    #tunnel.mode    = duplex
}</pre> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-jack-dbus-detect.conf
context.modules = [
 {   name = libpipewire-module-jackdbus-detect
     args {
        #jack.server    = null
        #tunnel.mode    = duplex
        #audio.channels = 2
        #audio.position = [ FL FR ]
        source.props = {
            # extra sink properties
        }
        sink.props = {
            # extra sink properties
        }
     }
 }
]</pre>
