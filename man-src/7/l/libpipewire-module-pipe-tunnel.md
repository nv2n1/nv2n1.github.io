---
title: "libpipewire-module-pipe-tunnel(7)"
name: "libpipewire-module-pipe-tunnel"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-pipe-tunnel/"
description: "libpipewire-module-pipe-tunnel – Unix Pipe Tunnel"
---

<p>libpipewire-module-pipe-tunnel – Unix Pipe Tunnel</p> <h2>DESCRIPTION</h2>
<p>The pipe-tunnel module provides a source or sink that tunnels all audio to or from a unix pipe respectively.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-pipe-tunnel</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>tunnel.mode: the desired tunnel to create. (Default playback)</li> <li>tunnel.may-pause: if the tunnel stream is allowed to pause on xrun</li> <li>pipe.filename: the filename of the pipe.</li> <li>stream.props: Extra properties for the local stream.</li>
</ul>
<p>When tunnel.mode is capture, a capture stream on the default source is created. The samples captured from the source will be written to the pipe.</p>

<p>When tunnel.mode is sink, a sink node is created. Samples played on the sink will be written to the pipe.</p>

<p>When tunnel.mode is playback, a playback stream on the default sink is created. The samples read from the pipe will be played on the sink.</p>

<p>When tunnel.mode is source, a source node is created. Samples read from the the pipe will be made available on the source.</p>

<p>tunnel.may-pause allows the tunnel stream to become inactive (paused) when there is no data in the fifo or when the fifo is full. For capture and playback tunnel.mode this is by default true. For source and sink tunnel.mode, this is by default false. A paused stream will consume no CPU and will resume when the fifo becomes readable or writable again.</p>

<p>When pipe.filename is not given, a default fifo in /tmp/fifo_input or /tmp/fifo_output will be created that can be written and read respectively, depending on the selected tunnel.mode.</p>
 <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>node.latency</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li> <li><b>target.object</b> to specify the remote name or serial id to link to</li>
</ul>
<p>When not otherwise specified, the pipe will accept or produce a 16 bits, stereo, 48KHz sample stream.</p>
 <h2>EXAMPLE CONFIGURATION OF A PIPE PLAYBACK STREAM</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-pipe-tunnel.conf
context.modules = [
{   name = libpipewire-module-pipe-tunnel
    args = {
        tunnel.mode = playback
        #tunnel.may-pause = true
        # Set the pipe name to tunnel to
        pipe.filename = &quot;/tmp/fifo_output&quot;
        #audio.format=&lt;sample format&gt;
        #audio.rate=&lt;sample rate&gt;
        #audio.channels=&lt;number of channels&gt;
        #audio.position=&lt;channel map&gt;
        #target.object=&lt;remote target node&gt;
        stream.props = {
            # extra sink properties
        }
    }
}
]</pre>
