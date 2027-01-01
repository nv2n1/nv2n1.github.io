---
title: "libpipewire-module-roc-sink(7)"
name: "libpipewire-module-roc-sink"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-roc-sink/"
description: "libpipewire-module-roc-sink – ROC sink"
---

<p>libpipewire-module-roc-sink – ROC sink</p> <h2>DESCRIPTION</h2>
<p>The roc-sink module creates a PipeWire sink that sends samples to a preconfigured receiver address.</p>

<p>One can then connect an audio stream of any running application to that sink or make it the default sink.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-roc-sink</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>sink.props = {}: properties to be passed to the sink stream</li> <li>sink.name = &lt;str&gt;: node.name of the sink</li> <li>remote.ip = &lt;str&gt;: remote receiver ip</li> <li>remote.source.port = &lt;str&gt;: remote receiver TCP/UDP port for source packets</li> <li>remote.repair.port = &lt;str&gt;: remote receiver TCP/UDP port for receiver packets</li> <li>remote.control.port = &lt;str&gt;: remote receiver TCP/UDP port for control packets</li> <li>fec.code = &lt;str&gt;: Possible values: disable, rs8m, ldpc</li> <li>log.level = &lt;str&gt;: log level for roc-toolkit. Possible values: DEFAULT, NONE, ERROR, INFO, DEBUG, TRACE; DEFAULT follows the log level of the PipeWire context.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>audio.position</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-roc-sink.conf
 context.modules = [
  {   name = libpipewire-module-roc-sink
      args = {
          fec.code = disable
          remote.ip = 192.168.0.244
          remote.source.port = 10001
          remote.repair.port = 10002
          remote.control.port = 10003
          sink.name = &quot;ROC Sink&quot;
          sink.props = {
             node.name = &quot;roc-sink&quot;
          }
          audio.position = [ FL FR ]
          log.level = DEFAULT
      }
  }
]</pre>
