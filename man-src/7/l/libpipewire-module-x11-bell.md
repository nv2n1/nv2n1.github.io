---
title: "libpipewire-module-x11-bell(7)"
name: "libpipewire-module-x11-bell"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-x11-bell/"
description: "libpipewire-module-x11-bell – X11 Bell"
---

<p>libpipewire-module-x11-bell – X11 Bell</p> <h2>DESCRIPTION</h2>
<p>The x11-bell module intercept the X11 bell events and uses libcanberra to play a sound.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-x11-bell</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>sink.name = &lt;str&gt;: node.name of the sink to connect to</li> <li>sample.name = &lt;str&gt;: the name of the sample to play, default 'bell-window-system'</li> <li>x11.display = &lt;str&gt;: the X11 display to use</li> <li>x11.xauthority = &lt;str&gt;: the X11 XAuthority string placed in XAUTHORITY env</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>There are no general options for this module.</p>
 <h2>EXAMPLE CONFIGURATION</h2>
<pre>context.modules = [
 {   name = libpipewire-module-x11-bell }
     args = {
         #sink.name = @DEFAULT_SINK@
         sample.name = &quot;bell-window-system&quot;
         #x11.display = &quot;:1&quot;
         #x11.xauthority = &quot;test&quot;
]</pre>
