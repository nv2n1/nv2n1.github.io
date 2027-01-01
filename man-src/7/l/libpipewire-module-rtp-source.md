---
title: "libpipewire-module-rtp-source(7)"
name: "libpipewire-module-rtp-source"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-rtp-source/"
description: "libpipewire-module-rtp-source – RTP source"
---

<p>libpipewire-module-rtp-source – RTP source</p> <h2>DESCRIPTION</h2>
<p>The rtp-source module creates a PipeWire source that receives audio RTP packets.</p>

<p>These RTP packets may contain raw PCM data, Opus encoded audio, or midi audio.</p>

<p>This module is usually loaded from the <b>SAP Announce and create RTP streams</b> so that the source.ip and source.port and format parameters matches that of the sender that is announced via SAP.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-rtp-source</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>local.ifname = &lt;str&gt;: interface name to use</li> <li>source.ip = &lt;str&gt;: the source ip address, default 224.0.0.56. Set this to the IP address you want to receive packets from or 0.0.0.0 to receive from any source address.</li> <li>source.port = &lt;int&gt;: the source port</li> <li>node.always-process = &lt;bool&gt;: true to receive even when not running</li> <li>sess.latency.msec = &lt;float&gt;: target network latency in milliseconds, default 100</li> <li>sess.ignore-ssrc = &lt;bool&gt;: ignore SSRC, default false</li> <li>sess.media = &lt;string&gt;: the media type audio|midi|opus, default audio</li> <li>sess.ts-direct = &lt;bool&gt;: use direct timestamp mode, default false (see the Buffer Modes section below)</li> <li>stream.may-pause = &lt;bool&gt;: pause the stream when no data is reveived, default false</li> <li>stream.props = {}: properties to be passed to the stream</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.format</b></li> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>media.class</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.latency</b></li> <li><b>node.virtual</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-rtp-source.conf
context.modules = [
{   name = libpipewire-module-rtp-source
    args = {
        #local.ifname = eth0
        #source.ip = 224.0.0.56
        #source.port = 0
        sess.latency.msec = 100
        #sess.ignore-ssrc = false
        #node.always-process = false
        #sess.media = &quot;audio&quot;
        #audio.format = &quot;S16BE&quot;
        #audio.rate = 48000
        #audio.channels = 2
        #audio.position = [ FL FR ]
        stream.props = {
           #media.class = &quot;Audio/Source&quot;
           node.name = &quot;rtp-source&quot;
        }
    }
}
]</pre> <h2>BUFFER MODES</h2>
<p>RTP source nodes created by this module use an internal ring buffer. Received RTP audio data is written into this ring buffer. When the node's process callback is run, it reads from that ring buffer and provides audio data from it to the graph.</p>

<p>The sess.ts-direct option controls the <i>buffer mode</i>, which defines how this ring buffer is used. The RTP source nodes created by this module can operate in one of two of these buffer modes. In both modes, the RTP source node uses the timestamps of incoming RTP packets to write into the ring buffer (more specifically, at the position timestamp + latency from the sess.latency.msec option). The modes are:</p>

<dl> 
<dt>1.</dt> 
<dd><i>Constant latency mode</i>: This is the default mode. It is used when sess.ts-direct is set to false. sess.latency.msec then defines the ideal fill level of the ring buffer. If the fill level is above or below this, then a DLL is used to adjust the consumption of the buffer contents. If the fill level is below a critical value (that's the amount of data that is needed in a cycle), or if the fill level equals the total buffer size (meaning that no more data can be fed into the buffer), the buffer contents are resynchronized, meaning that the existing contents are thrown away, and the ring buffer is reset. This buffer mode is useful for when a constant latency is desired, and the actual moment playback starts is unimportant (meaning that playback is not necessarily in sync with other devices). This mode requires no special graph driver.</dd> 
<dt>2.</dt> 
<dd><i>Direct timestamp mode</i>: This is an alternate mode, used when sess.ts-direct is set to true. In this mode, ring buffer over- and underrun and fill level are not directly tracked; instead, they are handled implicitly. There is no constant latency maintained. The current time (more specifically, the <b>spa_io_clock::position</b> field of <b>spa_io_position::clock</b>) is directly used during playback to retrieve audio data. This assumes that a graph driver is used whose time is somehow synchronized to the sender's. Since the current time is directly used as an offset within the ring buffer, the correct data is always pulled from the ring buffer, that is, the data that shall be played now, in sync with the sender (and with other receivers). This buffer mode is useful for when receivers shall play in sync with each other, and shall use one common synchronized time, provided through the <b>spa_io_clock</b> . sess.latency.msec functions as a configurable assumed maximum transport delay instead of a constant latency quantity in this mode. The DLL is not used in this mode, since the graph driver is assumed to be synchronized to the sender, as said, so any output sinks in the graph will already adjust their consumption pace to match the pace of the graph driver. AES67 sessions use this mode, for example.</dd>
</dl>
<p><b>Since</b></p>
<p>0.3.60</p>
