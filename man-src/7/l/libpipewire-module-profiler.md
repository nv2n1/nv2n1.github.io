---
title: "libpipewire-module-profiler(7)"
name: "libpipewire-module-profiler"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-profiler/"
description: "libpipewire-module-profiler – Profiler"
---

<p>libpipewire-module-profiler – Profiler</p> <h2>DESCRIPTION</h2>
<p>The profiler module provides a Profiler interface for applications that can be used to receive profiling information.</p>

<p>Use tools like pw-top and pw-profiler to collect profiling information about the pipewire graph.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-profiler</p>
 <h2>MODULE OPTIONS</h2>
<dl> 
<dt>•</dt> 
<dd>profile.interval.ms: Can be used to avoid gathering profiling information on every processing cycle. This allows trading off CPU usage for profiling accuracy. Default 0</dd>
</dl> <h2>CONFIG OVERRIDE</h2>
<p>A module.profiler.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-profiler-args.conf
module.profiler.args = {
    #profile.interval.ms = 10
}</pre> <h2>EXAMPLE CONFIGURATION</h2>
<p>The module is usually added to the config file of the main pipewire daemon.</p>

<pre>context.modules = [
{ name = libpipewire-module-profiler
  args = {
      #profile.interval.ms = 0
  }
}
]</pre> <h2>SEE ALSO</h2>
<ul> <li>pw-top: a tool to display realtime profiler data</li> <li>pw-profiler: a tool to collect and render profiler data</li>
</ul>
