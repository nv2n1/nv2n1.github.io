---
title: "libpipewire-module-roc-source(7)"
name: "libpipewire-module-roc-source"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-roc-source/"
description: "libpipewire-module-roc-source – ROC source"
---

<p>libpipewire-module-roc-source – ROC source</p> <h2>DESCRIPTION</h2>
<p>The roc-source module creates a PipeWire source that receives samples from ROC sender and passes them to the sink it is connected to.</p>

<p>One can then connect it to any audio device.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-roc-source</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>source.props = {}: properties to be passed to the source stream</li> <li>source.name = &lt;str&gt;: node.name of the source</li> <li>local.ip = &lt;str&gt;: local sender ip</li> <li>local.source.port = &lt;str&gt;: local receiver TCP/UDP port for source packets</li> <li>local.repair.port = &lt;str&gt;: local receiver TCP/UDP port for receiver packets</li> <li>local.control.port = &lt;str&gt;: local receiver TCP/UDP port for control packets</li> <li>sess.latency.msec = &lt;str&gt;: target network latency in milliseconds</li> <li>roc.resampler.backend = &lt;str&gt;: Possible values: default, builtin, speex, speexdec.</li> <li>roc.resampler.profile = &lt;str&gt;: Possible values: default, high, medium, low.</li> <li>roc.latency-tuner.backend = &lt;str&gt;: Possible values: default, niq</li> <li>roc.latency-tuner.profile = &lt;str&gt;: Possible values: default, intact, responsive, gradual</li> <li>fec.code = &lt;str&gt;: Possible values: default, disable, rs8m, ldpc</li> <li>resampler.profile = &lt;str&gt;: Deprecated, use roc.resampler.profile</li> <li>log.level = &lt;str&gt;: log level for roc-toolkit. Possible values: DEFAULT, NONE, ERROR, INFO, DEBUG, TRACE; DEFAULT follows the log level of the PipeWire context.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>audio.position</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-roc-source.conf
 context.modules = [
  {   name = libpipewire-module-roc-source
      args = {
          local.ip = 0.0.0.0
          #roc.resampler.backend = default
          roc.resampler.profile = medium
          #roc.latency-tuner.backend = default
          #roc.latency-tuner.profile = default
          fec.code = disable
          sess.latency.msec = 5000
          local.source.port = 10001
          local.repair.port = 10002
          local.control.port = 10003
          source.name = &quot;ROC Source&quot;
          source.props = {
             node.name = &quot;roc-source&quot;
          }
          audio.position = [ FL FR ]
          log.level = DEFAULT
      }
  }
]</pre>
