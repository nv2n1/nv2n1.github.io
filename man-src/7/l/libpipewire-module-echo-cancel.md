---
title: "libpipewire-module-echo-cancel(7)"
name: "libpipewire-module-echo-cancel"
section: "7"
letter: "l"
url: "/docs/linux/man/7-libpipewire-module-echo-cancel/"
description: "libpipewire-module-echo-cancel – Echo Cancel"
---

<p>libpipewire-module-echo-cancel – Echo Cancel</p> <h2>DESCRIPTION</h2>
<p>The echo-cancel module performs echo cancellation.</p>

<p>The module creates virtual echo-cancel-capture source and echo-cancel-playback sink nodes and the associated streams.</p>

<p>The echo-cancel module is mostly used in video or audio conference applications. When the other participants talk and the audio is going out to the speakers, the signal will be picked up again by the microphone and sent back to the other participants (along with your talking), resulting in an echo. This is annoying because the other participants will hear their own echo from you.</p>

<p>Conceptually the echo-canceler is composed of 4 streams:</p>

<pre>.--------.     .---------.     .--------.     .----------.     .-------.
|  mic   | --&gt; | capture | --&gt; |        | --&gt; |  source  | --&gt; |  app  |
                               | cancel |
.--------.     .---------.     |        |     .----------.     .---------.
|  app   | --&gt; |  sink   | --&gt; |        | --&gt; | playback | --&gt; | speaker |</pre>
<ul> <li>A capture stream that captures audio from a microphone.</li> <li>A Sink that takes the signal containing the data that should be canceled out from the capture stream. This is where the application (video conference application) send the audio to and it contains the signal from the other participants that are speaking and that needs to be cancelled out.</li> <li>A playback stream that just passes the signal from the Sink to the speaker. This is so that you can hear the other participants. It is also the signal that gets picked up by the microphone and that eventually needs to be removed again.</li> <li>A Source that exposes the echo-canceled data captured from the capture stream. The data from the sink stream and capture stream are correlated and the signal from the sink stream is removed from the capture stream data. This data then goes into the application (the conference application) and does not contain the echo from the other participants anymore.</li>
</ul> <h2>MODULE NAME</h2>
<p>libpipewire-module-echo-cancel</p>
 <h2>MODULE OPTIONS</h2>
<p>Options specific to the behavior of this module</p>

<ul> <li>capture.props = {}: properties to be passed to the capture stream</li> <li>source.props = {}: properties to be passed to the source stream</li> <li>sink.props = {}: properties to be passed to the sink stream</li> <li>playback.props = {}: properties to be passed to the playback stream</li> <li>library.name = &lt;str&gt;: the echo cancellation library Currently supported: aec/libspa-aec-webrtc. Leave unset to use the default method (aec/libspa-aec-webrtc).</li> <li>aec.args = &lt;str&gt;: arguments to pass to the echo cancellation method</li> <li>monitor.mode: Instead of making a sink, make a stream that captures from the monitor ports of the default sink.</li>
</ul> <h2>GENERAL OPTIONS</h2>
<p>Options with well-known behavior:</p>

<ul> <li><b>audio.rate</b></li> <li><b>audio.channels</b></li> <li><b>audio.layout</b></li> <li><b>audio.position</b></li> <li><b>media.class</b></li> <li><b>node.latency</b></li> <li><b>node.name</b></li> <li><b>node.description</b></li> <li><b>node.group</b></li> <li><b>node.link.group</b></li> <li><b>node.virtual</b></li> <li><b>node.latency</b></li> <li><b>remote.name</b></li>
</ul> <h2>EXAMPLE CONFIGURATION</h2>
<pre> # ~/.config/pipewire/pipewire.conf.d/my-echo-cancel.conf
 context.modules = [
  {   name = libpipewire-module-echo-cancel
      args = {
          # library.name  = aec/libspa-aec-webrtc
          # node.latency = 1024/48000
          # monitor.mode = false
          capture.props = {
             node.name = &quot;Echo Cancellation Capture&quot;
          }
          source.props = {
             node.name = &quot;Echo Cancellation Source&quot;
          }
          sink.props = {
             node.name = &quot;Echo Cancellation Sink&quot;
          }
          playback.props = {
             node.name = &quot;Echo Cancellation Playback&quot;
          }
      }
  }
]</pre>
