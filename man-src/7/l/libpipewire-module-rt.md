---
title: "libpipewire-module-rt(7)"
name: "libpipewire-module-rt"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-rt/"
description: "libpipewire-module-rt – RT"
---

<p>libpipewire-module-rt – RT</p> <h2>DESCRIPTION</h2>
<p>The rt modules can give real-time priorities to processing threads.</p>

<p>It uses the operating system's scheduler to enable realtime scheduling for certain threads to assist with low latency audio processing. This requires RLIMIT_RTPRIO to be set to a value that's equal to this module's rt.prio parameter or higher. Most distros will come with some package that configures this for certain groups or users. If this is not set up and DBus is available, then this module will fall back to using the Portal Realtime DBus API or RTKit.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-rt</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>nice.level: The nice value set for the application thread. It improves performance of the communication with the pipewire daemon.</li> <li>rt.prio: The realtime priority of the data thread. Higher values are higher priority.</li> <li>rt.time.soft, rt.time.hard: The amount of CPU time an RT thread can consume without doing any blocking calls before the kernel kills the thread. This is a safety measure to avoid lockups of the complete system when some thread consumes 100%.</li> <li>rlimits.enabled: enable the use of rtlimits, default true.</li> <li>rtportal.enabled: enable the use of realtime portal, default true</li> <li>rtkit.enabled: enable the use of rtkit, default true</li> <li>uclamp.min: the minimum utilisation value the scheduler should consider</li> <li>uclamp.max: the maximum utilisation value the scheduler should consider</li>
</ul>
<p>The nice level is by default set to an invalid value so that clients don't automatically have the nice level raised.</p>

<p>The PipeWire server processes are explicitly configured with a valid nice level.</p>
 <h2>CONFIG OVERRIDE</h2>
<p>A module.rt.args config section can be added to override the module arguments.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-rt-args.conf
module.rt.args = {
    #nice.level = 22
}</pre> <h2>EXAMPLE CONFIGURATION</h2>
<pre>context.modules = [
{   name = libpipewire-module-rt
    args = {
        #nice.level   = 20
        #rt.prio      = 88
        #rt.time.soft = -1
        #rt.time.hard = -1
        #rlimits.enabled = true
        #rtportal.enabled = true
        #rtkit.enabled = true
        #uclamp.min = 0
        #uclamp.max = 1024
    }
    flags = [ ifexists nofail ]
}
]</pre>
