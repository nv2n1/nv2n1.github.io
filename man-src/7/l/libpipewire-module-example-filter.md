---
title: "libpipewire-module-example-filter(7)"
name: "libpipewire-module-example-filter"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-example-filter/"
description: "libpipewire-module-example-filter – Example Filter"
---

<p>libpipewire-module-example-filter – Example Filter</p> <h2>DESCRIPTION</h2>
<p>The example filter is a good starting point for writing a custom filter.</p>

<p>We refer to the source code for more information.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-example-filter</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>node.description: a human readable name for the filter streams</li> <li>capture.props = {}: properties to be passed to the input stream</li> <li>playback.props = {}: properties to be passed to the output stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior. Most options can be added to the global configuration or the individual streams:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>node.latency</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.link.group</b></li> <li><b>node.virtual</b></li> <li><b>node.name</b> : See notes below. If not specified, defaults to 'filter-PID-MODULEID'.</li>
</ul>
<p>Stream only properties:</p>

<ul> <li><b>media.class</b></li> <li><b>node.name</b> : if not given per stream, the global node.name will be prefixed with 'input.' and 'output.' to generate a capture and playback stream node.name respectively.</li>
</ul> <h2>EXAMPLE CONFIGURATION OF A VIRTUAL SOURCE</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-example-filter.conf
context.modules = [
{   name = libpipewire-module-example-filter
    args = {
      node.description = &quot;Example Filter&quot;
      capture.props = {
          audio.position = [ FL FR ]
          node.passive = true
      }
      playback.props = {
          node.name = &quot;Example Filter&quot;
          media.class = &quot;Audio/Source&quot;
          audio.position = [ FL FR ]
      }
    }
}
]</pre>

<pre>pw-cli -m lm libpipewire-module-example-filter '{ audio.position=[FL FR] }'</pre>
