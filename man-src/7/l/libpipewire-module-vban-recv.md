---
title: "libpipewire-module-vban-recv(7)"
name: "libpipewire-module-vban-recv"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-vban-recv/"
description: "libpipewire-module-vban-recv – VBAN receiver"
---

<p>libpipewire-module-vban-recv – VBAN receiver</p> <h2>DESCRIPTION</h2>
<p>The vban-recv module creates a PipeWire source that receives audio and midi VBAN packets.</p>

<p>The receive will listen on a specific port (6980) and create a stream for each VBAN stream received on the port.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-vban-recv</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>source.ip = &lt;str&gt;: the source ip address to listen on, default 127.0.0.1</li> <li>source.port = &lt;int&gt;: the source port to listen on, default 6980</li> <li>node.always-process = &lt;bool&gt;: true to receive even when not running</li> <li>sess.latency.msec = &lt;str&gt;: target network latency in milliseconds, default 100</li> <li>stream.props = {}: properties to be passed to all the stream</li> <li>stream.rules = &lt;rules&gt;: match rules, use create-stream actions.</li>
</ul> <h3>stream.rules matches</h3>
<ul> <li>vban.ip: the IP address of the VBAN sender</li> <li>vban.port: the port of the VBAN sender</li> <li>sess.name: the name of the VBAN stream</li>
</ul> <h3>stream.rules create-stream</h3>
<p>In addition to all the properties that can be passed to a stream, you can also set:</p>

<dl> 
<dt>•</dt> 
<dd>sess.latency.msec = &lt;str&gt;: target network latency in milliseconds, default 100</dd>
</dl> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>media.class</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-vban-recv.conf
context.modules = [
{   name = libpipewire-module-vban-recv
    args = {
        #local.ifname = eth0
        #source.ip = 127.0.0.1
        #source.port = 6980
        sess.latency.msec = 100
        #node.always-process = false
        #audio.position = [ FL FR ]
        stream.props = {
           #media.class = &quot;Audio/Source&quot;
           #node.name = &quot;vban-receiver&quot;
        }
        stream.rules = [
            {   matches = [
                    {    sess.name = &quot;~.*&quot;
                         #sess.media = &quot;audio&quot; | &quot;midi&quot;
                         #vban.ip = &quot;&quot;
                         #vban.port = 1000
                         #audio.channels = 2
                         #audio.format = &quot;U8&quot; | &quot;S16LE&quot; | &quot;S24LE&quot; | &quot;S32LE&quot; | &quot;F32LE&quot; | &quot;F64LE&quot;
                         #audio.rate = 44100
                    }
                ]
                actions = {
                    create-stream = {
                        stream.props = {
                            #sess.latency.msec = 100
                            #target.object = &quot;&quot;
                            #audio.position = [ FL FR ]
                            #media.class = &quot;Audio/Source&quot;
                            #node.name = &quot;vban-receiver&quot;
                        }
                    }
                }
            }
        ]
    }
}
]</pre>
<p><b>Since</b></p>
<p>0.3.76</p>
