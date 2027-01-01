---
title: "libpipewire-module-combine-stream(7)"
name: "libpipewire-module-combine-stream"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-combine-stream/"
description: "libpipewire-module-combine-stream – Combine Stream"
---

<p>libpipewire-module-combine-stream – Combine Stream</p> <h2>DESCRIPTION</h2>
<p>The combine stream can make:</p>

<ul> <li>a new virtual sink that forwards audio to other sinks</li> <li>a new virtual source that combines audio from other sources</li>
</ul>
<p>The sources and sink that need to be combined can be selected using generic match rules. This makes it possible to combine static nodes or nodes based on certain properties.</p>
 <h2>MODULE NAME</h2>
<p>libpipewire-module-combine-stream</p>
 <h2>MODULE OPTIONS</h2>
<ul> <li>node.name: a unique name for the stream</li> <li>node.description: a human readable name for the stream</li> <li>combine.mode = capture | playback | sink | source, default sink</li> <li>combine.latency-compensate: use delay buffers to match stream latencies</li> <li>combine.on-demand-streams: use metadata to create streams on demand</li> <li>combine.props = {}: properties to be passed to the sink/source</li> <li>stream.props = {}: properties to be passed to the streams</li> <li>stream.rules = {}: rules for matching streams, use create-stream actions</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior.</p>

<ul> <li><b>remote.name</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.name</b></li> <li><b>node.latency</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.virtual</b></li> <li><b>media.class</b></li>
</ul> <h2>STREAM OPTIONS</h2>
<ul> <li>audio.position: Set the stream channel map. By default this is the same channel map as the combine stream. You can also use audio.layout</li> <li>combine.audio.position: map the combine audio positions to the stream positions. combine input channels are mapped one-by-one to stream output channels. You can also use combine.audio.layout.</li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre># ~/.config/pipewire/pipewire.conf.d/my-combine-stream-1.conf
context.modules = [
{   name = libpipewire-module-combine-stream
    args = {
        combine.mode = sink
        node.name = &quot;combine_sink&quot;
        node.description = &quot;My Combine Sink&quot;
        combine.latency-compensate = false
        combine.props = {
            audio.position = [ FL FR ]
        }
        stream.props = {
        }
        stream.rules = [
            {
                matches = [
                    # any of the items in matches needs to match, if one does,
                    # actions are emitted.
                    {
                        # all keys must match the value. ! negates. ~ starts regex.
                        #node.name = &quot;~alsa_input.*&quot;
                        media.class = &quot;Audio/Sink&quot;
                    }
                ]
                actions = {
                    create-stream = {
                        #combine.audio.position = [ FL FR ]
                        #audio.position = [ FL FR ]
                    }
                }
            }
        ]
    }
}
]</pre>
<p>Below is an example configuration that makes a 5.1 virtual audio sink from 3 separate stereo sinks.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-combine-stream-2.conf
context.modules = [
{   name = libpipewire-module-combine-stream
    args = {
        combine.mode = sink
        node.name = &quot;combine_sink_5_1&quot;
        node.description = &quot;My 5.1 Combine Sink&quot;
        combine.latency-compensate = false
        combine.props = {
            audio.position = [ FL FR FC LFE SL SR ]
        }
        stream.props = {
                stream.dont-remix = true      # link matching channels without remixing
        }
        stream.rules = [
            {   matches = [
                    {   media.class = &quot;Audio/Sink&quot;
                        node.name = &quot;alsa_output.usb-Topping_E30-00.analog-stereo&quot;
                    } ]
                actions = { create-stream = {
                        combine.audio.position = [ FL FR ]
                        audio.position = [ FL FR ]
                } } }
            {   matches = [
                    {   media.class = &quot;Audio/Sink&quot;
                        node.name = &quot;alsa_output.usb-BEHRINGER_UMC404HD_192k-00.pro-output-0&quot;
                    } ]
                actions = { create-stream = {
                        combine.audio.position = [ FC LFE ]
                        audio.position = [ AUX0 AUX1 ]
                } } }
            {   matches = [
                    {   media.class = &quot;Audio/Sink&quot;
                        node.name = &quot;alsa_output.pci-0000_00_1b.0.analog-stereo&quot;
                    } ]
                actions = { create-stream = {
                        combine.audio.position = [ SL SR ]
                        audio.position = [ FL FR ]
                } } }
        ]
    }
}
]</pre>
<p>Below is an example configuration that makes a 4.0 virtual audio source from 2 separate stereo sources.</p>

<pre># ~/.config/pipewire/pipewire.conf.d/my-combine-stream-3.conf
context.modules = [
{   name = libpipewire-module-combine-stream
    args = {
        combine.mode = source
        node.name = &quot;combine_source_4_0&quot;
        node.description = &quot;My 4.0 Combine Source&quot;
        combine.props = {
            audio.position = [ FL FR SL SR ]
        }
        stream.props = {
                stream.dont-remix = true
        }
        stream.rules = [
            {   matches = [
                    {   media.class = &quot;Audio/Source&quot;
                        node.name = &quot;alsa_input.usb-046d_HD_Pro_Webcam_C920_09D53E1F-02.analog-stereo&quot;
                    } ]
                actions = { create-stream = {
                        audio.position = [ FL FR ]
                        combine.audio.position = [ FL FR ]
                } } }
            {   matches = [
                    {   media.class = &quot;Audio/Source&quot;
                        node.name = &quot;alsa_input.usb-046d_0821_9534DE90-00.analog-stereo&quot;
                    } ]
                actions = { create-stream = {
                        audio.position = [ FL FR ]
                        combine.audio.position = [ SL SR ]
                } } }
        ]
    }
}
]</pre>
