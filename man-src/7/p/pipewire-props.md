---
title: "pipewire-props(7)"
name: "pipewire-props"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pipewire-props/"
description: "pipewire-props – PipeWire object property reference."
---

<p>pipewire-props – PipeWire object property reference.</p>
 <h2>DESCRIPTION</h2>
<p>PipeWire describes and configures audio and video elements with objects of the following main types:</p>

<p><b>Node</b></p>
<p>Audio or video sink/source endpoint</p>
<p><b>Device</b></p>
<p>Sound cards, bluetooth devices, cameras, etc. May have multiple nodes.</p>
<p><b>Monitor</b></p>
<p>Finding devices and handling hotplugging</p>
<p><b>Port</b></p>
<p>Audio/video endpoint in a node</p>
<p><b>Link</b></p>
<p>Connection between ports, that transporting audio/video between them.</p>
<p><b>Client</b></p>
<p>Application connected to PipeWire.</p>
<p>All objects have <i>properties</i> (&quot;props&quot;), most of which can be set in configuration files or at runtime when the object is created.</p>

<p>Some of the properties are &quot;common properties&quot; (for example node.description) and can be set on all objects of the given type. Other properties control settings of a specific kinds of device or node (ALSA, Bluetooth, ...), and have meaning only for those objects.</p> <h2>CUSTOMIZING PROPERTIES</h2>
<p>Usually, all device properties are configured in the session manager configuration, see the session manager documentation. Application properties are configured in client.conf (for native PipeWire and ALSA applications), pipewire-pulse.conf (for Pulseaudio applications), and jack.conf (for JACK applications).</p>

<p>In minimal PipeWire setups without a session manager, the device properties can be configured via <b>context.objects in <a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b> when creating the devices.</p>
 <h3>Examples</h3>
<p>Device configuration using WirePlumber (requires WirePlumber restart to apply). See WirePlumber configuration</p>

<pre># ~/.config/wireplumber/wireplumber.conf.d/custom-props.conf
monitor.alsa.properties = {
  alsa.udev.expose-busy = true
}
monitor.alsa.rules = [
  {
    matches = [ { device.name = &quot;~alsa_card.pci-.*&quot; } ],
    actions = { update-props = { api.alsa.soft-mixer = true } }
  },
  {
    matches = [ { node.name = &quot;alsa_output.pci-0000_03_00.1.hdmi-stereo-extra3&quot; } ]
    actions = { update-props = { node.description = &quot;Main Audio&quot; } }
  }
]
monitor.alsa-midi.properties = {
  api.alsa.seq.ump = true
}
monitor.bluez.properties = {
  bluez5.hfphsp-backend = ofono
}
monitor.bluez.rules = [
  {
    matches = [ { device.name = &quot;~bluez_card.*&quot; } ],
    actions = { update-props = { bluez5.dummy-avrcp player = true } }
  }
]
</pre>
<p>Native client configuration (requires client application restart to apply). See <b>pipewire-client.conf(5)</b></p>

<pre># ~/.config/pipewire/client.conf/custom-props.conf
stream.rules = [
  {
    matches = [ { application.name = &quot;pw-play&quot; } ]
    actions = { update-props = { node.description = &quot;Some pw-cat stream&quot; } }
  }
]
</pre>
<p>Pulseaudio client configuration (requires <b>pipewire-pulse(1)</b> restart to apply). See <b>pipewire-pulse.conf(5)</b></p>

<pre># ~/.config/pipewire/pipewire-pulse.conf/custom-props.conf
stream.rules = [
  {
    matches = [ { application.name = &quot;paplay&quot; } ]
    actions = { update-props = { node.description = &quot;Some paplay stream&quot; } }
  }
]
</pre>
<p>JACK client configuration (requires client restart to apply). See <b>pipewire-jack.conf(5)</b></p>

<pre># ~/.config/pipewire/jack.conf/custom-props.conf
jack.rules = [
  {
    matches = [ { client.name = &quot;jack_delay&quot; } ]
    actions = { update-props = { node.description = &quot;Some JACK node&quot; } }
  }
]
</pre> <h2>COMMON DEVICE PROPERTIES</h2>
<p>These are common properties for devices.</p>

<p><b>device.name # string</b></p>
<p>A (unique) name for the device. It can be used by command-line and other tools to identify the device.</p>
<p><b>device.param.PARAM = { ... } # JSON</b></p>
<p>Set value of a device <b>Param</b> to a JSON value when the device is loaded. This works similarly as <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b> set-param command. The PARAM should be replaced with the name of the Param to set, ie. for example device.Param.Props = { ... } to set Props.</p>
<p><b>device.plugged # integer</b></p>
<p>when the device was created.</p>
<p>As a uint64 in nanoseconds.</p> <p><b>device.nick # string</b></p>
<p>a short device nickname</p> <p><b>device.description # string</b></p>
<p>localized human readable device one-line description.</p>
<p>Ex. &quot;Foobar USB Headset&quot;</p> <p><b>device.serial # string</b></p>
<p>Serial number if applicable.</p> <p><b>device.vendor.id # integer</b></p>
<p>vendor ID if applicable</p> <p><b>device.vendor.name # string</b></p>
<p>vendor name if applicable</p> <p><b>device.product.id # integer</b></p>
<p>product ID if applicable</p> <p><b>device.product.name # string</b></p>
<p>product name if applicable</p> <p><b>device.class # string</b></p>
<p>device class</p> <p><b>device.form-factor # string</b></p>
<p>form factor if applicable.</p>
<p>One of &quot;internal&quot;, &quot;speaker&quot;, &quot;handset&quot;, &quot;tv&quot;, &quot;webcam&quot;, &quot;microphone&quot;, &quot;headset&quot;, &quot;headphone&quot;, &quot;hands-free&quot;, &quot;car&quot;, &quot;hifi&quot;, &quot;computer&quot;, &quot;portable&quot;</p> <p><b>device.icon # string</b></p>
<p>icon for the device.</p>
<p>A base64 blob containing PNG image data</p> <p><b>device.icon-name # string</b></p>
<p>an XDG icon name for the device.</p>
<p>Ex. &quot;sound-card-speakers-usb&quot;</p> <p><b>device.intended-roles # string</b></p>
<p>intended use.</p>
<p>A space separated list of roles (see media.role) this device is particularly well suited for, due to latency, quality or form factor.</p> <p><b>device.disabled = false # boolean</b></p>
<p>Disable the creation of this device in session manager.</p>
<p>There are other common device.* properties for technical purposes and not usually user-configurable.</p>

<p><b>See also</b></p>
<p><b>Key Names</b> in the API documentation for a full list.</p> <h2>COMMON NODE PROPERTIES</h2>
<p>The properties here apply to general audio or video input/output streams, and other nodes such as sinks or sources corresponding to real or virtual devices.</p> <h3>Identifying Properties</h3>
<p>These contain properties to identify the node or to display the node in a GUI application.</p>

<p><b>node.name # string</b></p>
<p>A (unique) name for the node. This is usually set on sink and sources to identify them as targets for linking by the session manager.</p>
<p><b>node.nick # string</b></p>
<p>A short name for the node.</p>
<p><b>node.description # string</b></p>
<p>A human readable description of the node or stream.</p>
<p><b>media.name </b></p>
<p>A user readable media name, usually the artist and title. These are usually shown in user facing applications to inform the user about the current playing media.</p>
<p><b>media.title </b></p>
<p>A user readable stream title.</p>
<p><b>media.artist </b></p>
<p>A user readable stream artist</p>
<p><b>media.copyright </b></p>
<p>User readable stream copyright information</p>
<p><b>media.software </b></p>
<p>User readable stream generator software information</p>
<p><b>media.language </b></p>
<p>Stream language in POSIX format. Ex: en_GB</p>
<p><b>media.filename </b></p>
<p>File name for the stream</p>
<p><b>media.icon </b></p>
<p>Icon for the media, a base64 blob with PNG image data</p>
<p><b>media.icon-name </b></p>
<p>An XDG icon name for the media. Ex: audio-x-mp3</p>
<p><b>media.comment </b></p>
<p>Extra stream comment</p>
<p><b>media.date </b></p>
<p>Date of the media</p>
<p><b>media.format </b></p>
<p>User readable stream format information</p>
<p><b>object.linger = false</b></p>
<p>If the object should outlive its creator.</p>
<p><b>device.id </b></p>
<p>ID of the device the node belongs to.</p> <h3>Classifying Properties</h3>
<p>The classifying properties of a node are use for routing the signal to its destination and for configuring the settings.</p>

<p><b>media.type </b></p>
<p>The media type contains a broad category of the media that is being processed by the node. Possible values include &quot;Audio&quot;, &quot;Video&quot;, &quot;Midi&quot;</p>
<p><b>media.category </b></p>
<p>What kind of processing is done with the media. Possible values include:</p>
<ul> <li>Playback: media playback.</li> <li>Capture: media capture.</li> <li>Duplex: media capture and playback or media processing in general.</li> <li>Monitor: a media monitor application. Does not actively change media data but monitors activity.</li> <li>Manager: Will manage the media graph.</li>
</ul> <p><b>media.role </b></p>
<p>The Use case of the media. Possible values include:</p>
<ul> <li>Movie: Movie playback with audio and video.</li> <li>Music: Music listening.</li> <li>Camera: Recording video from a camera.</li> <li>Screen: Recording or sharing the desktop screen.</li> <li>Communication: VOIP or other video chat application.</li> <li>Game: Game.</li> <li>Notification: System notification sounds.</li> <li>DSP: Audio or Video filters and effect processing.</li> <li>Production: Professional audio processing and production.</li> <li>Accessibility: Audio and Visual aid for accessibility.</li> <li>Test: Test program.</li>
</ul> <p><b>media.class </b></p>
<p>The media class is to classify the stream function. Possible values include:</p>
<ul> <li>Video/Source: a producer of video, like a webcam.</li> <li>Video/Sink: a consumer of video, like a display window.</li> <li>Audio/Source: a source of audio samples like a microphone.</li> <li>Audio/Sink: a sink for audio samples, like an audio card.</li> <li>Audio/Duplex: a node that is both a sink and a source.</li> <li>Stream/Output/Audio: a playback stream.</li> <li>Stream/Input/Audio: a capture stream.</li>
</ul>
<p>The session manager assigns special meaning to the nodes based on the media.class. Sink or Source classes are used as targets for Stream classes, etc..</p> <h3>Scheduling Properties</h3>
<p><b>node.latency = 1024/48000</b></p>
<p>Sets a suggested latency on the node as a fraction. This is just a suggestion, the graph will try to configure this latency or less for the graph. It is however possible that the graph is forced to a higher latency.</p>
<p><b>node.lock-quantum = false</b></p>
<p>When this node is active, the quantum of the graph is locked and not allowed to change automatically. It can still be changed forcibly with metadata or when a node forces a quantum.</p>
<p>JACK clients use this property to avoid unexpected quantum changes.</p> <p><b>node.force-quantum = INTEGER</b></p>
<p>While the node is active, force a quantum in the graph. The last node to be activated with this property wins.</p>
<p>A value of 0 unforces the quantum.</p> <p><b>node.rate = RATE</b></p>
<p>Suggest a rate (samplerate) for the graph. The suggested rate will only be applied when doing so would not cause interruptions (devices are idle) and when the rate is in the list of allowed rates in the server.</p>
<p><b>node.lock-rate = false</b></p>
<p>When the node is active, the rate of the graph will not change automatically. It is still possible to force a rate change with metadata or with a node property.</p>
<p><b>node.force-rate = RATE</b></p>
<p>When the node is active, force a specific sample rate on the graph. The last node to activate with this property wins.</p>
<p>A RATE of 0 means to force the rate in node.rate denominator.</p> <p><b>node.always-process = false</b></p>
<p>When the node is active, it will always be joined with a driver node, even when nothing is linked to the node. Setting this property to true also implies node.want-driver = true.</p>
<p>This is the default for JACK nodes, that always need their process callback called.</p> <p><b>node.want-driver = true</b></p>
<p>The node wants to be linked to a driver so that it can start processing. This is the default for streams and filters since 0.3.51. Nodes that are not linked to anything will still be set to the idle state, unless node.always-process is set to true.</p>
<p><b>node.pause-on-idle = false</b></p>  <p><b>node.suspend-on-idle = false</b></p>
<p>When the node is not linked anymore, it becomes idle. Normally idle nodes keep processing and are suspended by the session manager after some timeout. It is possible to immediately pause a node when idle with this property.</p>
<p>When the session manager does not suspend nodes (or when there is no session manager), the node.suspend-on-idle property can be used instead.</p> <p><b>node.loop.name = null</b></p>  <p><b>node.loop.class = data.rt</b></p>
<p>Add the node to a specific loop name or loop class. By default the node is added to the data.rt loop class. You can make more specific data loops and then assign the nodes to those.</p>
<p>Other well known names are main-loop.0 and the main node.loop.class which runs the node data processing in the main loop.</p> <p><b>priority.driver # integer</b></p>
<p>The priority of choosing this device as the driver in the graph. The driver is selected from all linked devices by selecting the device with the highest priority.</p>
<p>Normally, the session manager assigns higher priority to sources so that they become the driver in the graph. The reason for this is that adaptive resampling should be done on the sinks rather than the source to avoid signal distortion when capturing audio.</p> <p><b>clock.name # string</b></p>
<p>The name of the clock. This name is auto generated from the card index and stream direction. Devices with the same clock name will not use a resampler to align the clocks. This can be used to link devices together with a shared word clock.</p>
<p>In Pro Audio mode, nodes from the same device are assumed to have the same clock and no resampling will happen when linked together. So, linking a capture port to a playback port will not use any adaptive resampling in Pro Audio mode.</p>

<p>In Non Pro Audio profile, no such assumption is made and adaptive resampling is done in all cases by default. This can also be disabled by setting the same clock.name on the nodes.</p> <h3>Session Manager Properties</h3>
<p><b>node.autoconnect = true</b></p>
<p>Instructs the session manager to automatically connect this node to some other node, usually a sink or source.</p>
<p><b>node.exclusive = false</b></p>
<p>If this node wants to be linked exclusively to the sink/source.</p>
<p><b>target.object = &lt;node.name|object.serial&gt;</b></p>
<p>Where the node should link to, this can be a node.name or an object.serial.</p>
<p><b>node.target = &lt;node.name|object.id&gt;</b></p>
<p>Where this node should be linked to. This can be a node.name or an object.id of a node. This property is deprecated, the target.object property should be used instead, which uses the more unique object.serial as a possible target.</p>
<p><b>node.dont-reconnect = false</b></p>
<p>When the node has a target configured and the target is destroyed, destroy the node as well. This property also inhibits that the node is moved to another sink/source.</p>
<p>Note that if a stream should appear/disappear in sync with the target, a session manager (WirePlumber) script should be written instead.</p> <p><b>node.dont-fallback = false</b></p>
<p>If linking this node to its specified target does not succeed, session manager should not fall back to linking it to the default target.</p>
<p><b>node.dont-move = false</b></p>
<p>Whether the node target may be changed using metadata.</p>
<p><b>node.passive = false</b></p>
<p>This is a passive node and so it should not keep sinks/sources busy. This property makes the session manager create passive links to the sink/sources. If the node is not otherwise linked (via a non-passive link), the node and the sink it is linked to are idle (and eventually suspended).</p>
<p>This is used for filter nodes that sit in front of sinks/sources and need to suspend together with the sink/source.</p> <p><b>node.link-group = ID</b></p>
<p>Add the node to a certain link group. Nodes from the same link group are not automatically linked to each other by the session manager. And example is a coupled stream where you don't want the output to link to the input streams, making a useless loop.</p>
<p><b>stream.dont-remix = false</b></p>
<p>Instruct the session manager to not remix the channels of a stream. Normally the stream channel configuration is changed to match the sink/source it is connected to. With this property set to true, the stream will keep its original channel layout and the session manager will link matching channels with the sink.</p>
<p><b>priority.session # integer</b></p>
<p>The priority for selecting this node as the default source or sink.</p>
<p><b>session.suspend-timeout-seconds = 3 # float</b></p>
<p>Timeout in seconds, after which an idle node is suspended. Value 0 means the node will not be suspended.</p>
<p><b>state.restore-props = true</b></p>
<p>Whether session manager should save state for this node.</p> <h3>Format Properties</h3>
<p>Streams and also most device nodes can be configured in a certain format with properties.</p>

<p><b>audio.rate = RATE</b></p>
<p>Forces a samplerate on the node.</p>
<p><b>audio.channels = INTEGER</b></p>
<p>The number of audio channels to use. Must be a value between 1 and 64.</p>
<p><b>audio.format = FORMAT</b></p>
<p>Forces an audio format on the node. This is the format used internally in the node because the graph processing format is always float 32.</p>
<p>Valid formats include: S16, S32, F32, F64, S16LE, S16BE, ...</p> <p><b>audio.allowed-rates </b></p>
<p>An array of allowed samplerates for the node. ex. &quot;[ 44100 48000 ]&quot;</p> <h3>Other Properties</h3>
<p><b>node.param.PARAM = { ... } # JSON</b></p>
<p>Set value of a node <b>Param</b> to a JSON value when the device is loaded. This works similarly as <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b> set-param command. The PARAM should be replaced with the name of the Param to set, ie. for example node.param.Props = { ... } to set Props.</p>
<p><b>node.disabled = false # boolean</b></p>
<p>Disable the creation of this node in session manager.</p> <h2>AUDIO ADAPTER PROPERTIES</h2>
<p>Most audio nodes (ALSA, Bluetooth, audio streams from applications, ...) have common properties for the audio adapter. The adapter performs sample format, sample rate and channel mixing operations.</p>

<p>All properties listed below are node properties.</p>
 <h3>Merger Parameters</h3>
<p>The merger is used as the input for a sink device node or a capture stream. It takes the various channels and merges them into a single stream for further processing.</p>

<p>The merger will also provide the monitor ports of the input channels and can apply a software volume on the monitor signal.</p>

<p><b>monitor.channel-volumes = false</b></p>
<p>The volume of the input channels is applied to the volume of the monitor ports. Normally the monitor ports expose the raw unmodified signal on the input ports.</p> <h3>Resampler Parameters</h3>
<p>Source, sinks, capture and playback streams contain a high quality adaptive resampler. It uses sinc based resampling with linear interpolation of filter banks to perform arbitrary resample factors. The resampler is activated in the following cases:</p>

<ul> <li>The hardware of a device node does not support the graph samplerate. Resampling will occur from the graph samplerate to the hardware samplerate.</li> <li>The hardware clock of a device does not run at the same speed as the graph clock and adaptive resampling is required to match the clocks.</li> <li>A stream does not have the same samplerate as the graph and needs to be resampled.</li> <li>An application wants to activate adaptive resampling in a stream to make it match some other clock.</li>
</ul>
<p>PipeWire performs most of the sample conversions and resampling in the client (Or in the case of the PulseAudio server, in the pipewire-pulse server that creates the streams). This ensures all the conversions are offloaded to the clients and the server can deal with one single format for performance reasons.</p>

<p>Below is an explanation of the options that can be tuned in the sample converter.</p>

<p><b>resample.quality = 4</b></p>
<p>The quality of the resampler. from 0 to 14, the default is 4.</p>
<p>The quality of a resampler depends on multiple factors:</p>

<dl> 
<dt>1.</dt> 
<dd>Anti-Aliasing, how well are unwanted frequencies filtered out. Poor anti-aliasing will make the original inaudible frequencies audible as distortion and noise.</dd> 
<dt>2.</dt> 
<dd>Cutoff frequency. At what frequency the transition band will start. This is the frequency where the signal will start to fade out. A too low cutoff might remove too much of the high frequencies and make the sound dull. A too high cutoff might cause aliasing. The cutoff frequency is usually expressed as a ratio of the Nyquist frequency, 1.0 being the Nyquist frequency (frequency/2).</dd> 
<dt>3.</dt> 
<dd>Transition band length. How quickly the unwanted frequencies are filtered out. A shorter transition band requires longer filters with more CPU and latency but causes less aliasing. The transition band length is expressed as a ratio of the Nyquist frequency.</dd> 
<dt>4.</dt> 
<dd>Stopband attenuation. How well the unwanted frequencies are filtered out. This is usually measured in dB. 96dB is below audible on CD quality audio, 150dB is below the precision of floating point values.</dd> 
<dt>5.</dt> 
<dd>CPU usage. Better anti-aliasing needs longer filters and is therefore more CPU intensive.</dd> 
<dt>6.</dt> 
<dd>Latency. Longer filters have a higher Latency. In real-time application the latency should be kept as low as possible. The required latency is usually (filter-length/2)/source-sample-rate, so a resample filter with length of 128 on a 48Khz signal has 1.3ms ((128/2)/48000) of latency.</dd> 
<dt>7.</dt> 
<dd>Ringing. A too short transition band length might cause ringing because of how the sinc filters work. This can sound like flutter on sharp attacks in the audio signal.</dd>
</dl>
<p>Increasing the quality will result in better cutoff and less aliasing at the expense of (much) more CPU consumption, latency and more ringing. The default quality of 4 has been selected as a good compromise between quality and performance with no artifact s that are well below the audible range.</p>

<p>The default resampler quality for the exp window results in a cutoff of 0.87 and a filter size of about 48 taps. It has a Stopband attenuation of about 150 dB.</p>

<p>See Infinite Wave for a comparison of the performance.</p>

<p>You can tune the resampler in a variaty of ways:</p>

<ul> <li>Tune the cutoff frequency. Increase the cutoff to preserve more high frequencies at the expense of more aliasing.</li> <li>Tune the transition band. Reduce the transition band to better filter out the frequencies around the cutoff frequency and get less aliasing at the expense of more ringing, CPU and Latency. This can be done by increasing the number of taps.</li> <li>Tune the stopband attenuation. Increase the attenuation to reduce aliasing at the expense of a wider transition band. This can only be done on the kaiser window, the exp and blackman window have 150dB and 96dB attenuation respecively.</li>
</ul> <p><b>resample.disable = false</b></p>
<p>Disable the resampler entirely. The node will only be able to negotiate with the graph when the samplerates are compatible.</p>
<p><b>resample.window = exp</b></p>
<p>The resampler window function to use. By default an exponential window function is used that gives a good balance between complexitiy and quality.</p>
<p>You can also specify a blackman or kaiser window, both with different tradeoffs. The kaiser window has some extra tunable parameters for the specific use cases.</p> <p><b>resample.cutoff = 0.0</b></p>
<p>The resampler cutoff frequency. This is a value between 0.0 and 1.0. A value of 0.0 will use a predefined value based on the resampler quality.</p>
<p>A higher cutoff value will preserve more high frequency content but depending on the size of the transition band will cause more aliasing.</p>

<p>The default quality 4 setting for all windows is 0.87.</p> <p><b>resample.n-taps = 0</b></p>
<p>The resampler number of taps. A value of 0 will use a predefined value based on the resampler quality or other window function parameters.</p>
<p>A higher number of taps will use more CPU, Latency and cause more ringing but will reduce aliasing.</p>

<p>The default quality setting for the exp window is 48.</p> <p><b>resample.param.exp.A = 0.0</b></p>
<p>The A parameter for the exponential window function. A value of 0.0 will use a predefined value based on the quality when the exp window is in use.</p>
<p>The default setting for the exp window is 16.97789.</p> <p><b>resample.param.blackman.alpha = 0.0</b></p>
<p>The alpha value of the blackman function. A value of 0.0 will use a predefined value based on the quality when the blackman window is in use.</p>
<p>The default quality setting for the blackman window is 0.16.</p> <p><b>resample.param.kaiser.stopband-attenuation = 0.0</b></p>
<p>The kaiser window stopband attenuation parameter in dB. A default value of 0.0 will use a predefined value based on the quality.</p>
<p>A higher value will filter out more of the unwanted frequencies and reduce aliasing at the expense of a larger transition band. A value of 96dB is below the dynamic range of CD quality audio. 150dB is the limit of the precision of the resampler.</p>

<p>The default quality setting for the kaiser window is 130.000000.</p> <p><b>resample.param.kaiser.transition-bandwidth = 0.0</b></p>
<p>The kaiser window transition bandwidth parameter. A default value of 0.0 will use a predefined value based on the quality.</p>
<p>A smaller transition band will cause a steeper cutoff with less unwanted frequencies in the final signal at the expense of more a larger filter and more CPU usage and latency. A smaller transition band can also cause more ringing.</p>

<p>The default quality setting for the kaiser window is 0.177032</p> <p><b>resample.param.kaiser.alpha = 0.0</b></p>
<p>The kaiser window alpha parameter. A default value of 0.0 will calculate an alpha value based on the stopband-attenuation and transition-bandwidth parameters.</p>
<p>This value is usually calculated from the other parameters but can be set explicitly with this property.</p>

<p>The default quality setting for the kaiser window is 4.254931.</p> <h3>Channel Mixer Parameters</h3>
<p>Source, sinks, capture and playback streams can apply channel mixing on the incoming signal.</p>

<p>Normally the channel mixer is not used for devices, the device channels are usually exposed as they are. This policy is usually enforced by the session manager, so we refer to its documentation there.</p>

<p>Playback and capture streams are usually configured to the channel layout of the sink/source they connect to and will thus perform channel mixing.</p>

<p>The channel mixer also implements a software volume. This volume adjustment is performed on the original channel layout. ex: A stereo playback stream that is up-mixed to 5.1 has 2 a left an right volume control.</p>

<p><b>channelmix.disable = false</b></p>
<p>Disables the channel mixer completely. The stream will only be able to link to compatible sources/sinks with the exact same channel layout.</p>
<p><b>channelmix.min-volume = 0.0</b></p>  <p><b>channelmix.max-volume = 10.0</b></p>
<p>Gives the min and max volume values allowed. Any volume that is set will be clamped to these values.</p>
<p><b>channelmix.normalize = false</b></p>
<p>Makes sure that during such mixing &amp; resampling original 0 dB level is preserved, so nothing sounds wildly quieter/louder.</p>
<p>While this options prevents clipping, it can in some cases produce too low volume. Increase the volume in that case or disable normalization.</p> <p><b>channelmix.lock-volumes = false</b></p>
<p>Completely disable volume or mute changes. Defaults to false.</p>
<p><b>channelmix.mix-lfe = true</b></p>
<p>Mixes the low frequency effect channel into the front center or stereo pair. This might enhance the dynamic range of the signal if there is no subwoofer and the speakers can reproduce the low frequency signal.</p>
<p><b>channelmix.upmix = true</b></p>
<p>Enables up-mixing of the front center (FC) when the target has a FC channel. The sum of the stereo channels is used and an optional lowpass filter can be used (see channelmix.fc-cutoff).</p>
<p>Also enabled up-mixing of LFE when channelmix.lfe-cutoff is set to something else than 0 and the target has an LFE channel. The LFE channel is produced by adding the stereo channels.</p>

<p>If channelmix.upmix is true, the up-mixing of the rear channels is also enabled and controlled with the channelmix-upmix-method property.</p> <p><b>channelmix.upmix-method = psd</b></p>
<p>3 methods are provided to produce the rear channels in a surround sound:</p>
<dl> 
<dt>1.</dt> 
<dd>none. No rear channels are produced.</dd> 
<dt>2.</dt> 
<dd>simple. Front channels are copied to the rear. This is fast but can produce phasing effects.</dd> 
<dt>3.</dt> 
<dd>psd. The rear channels as produced from the front left and right ambient sound (the difference between the channels). A delay and optional phase shift are added to the rear signal to make the sound bigger.</dd>
</dl> <p><b>channelmix.lfe-cutoff = 150</b></p>
<p>Apply a lowpass filter to the low frequency effects. The value is expressed in Hz. Typical subwoofers have a cutoff at around 150 and 200. The default value of 0 disables the feature.</p>
<p><b>channelmix.fc-cutoff = 12000</b></p>
<p>Apply a lowpass filter to the front center frequency. The value is expressed in Hz.</p>
<p>Since the front center contains the dialogs, a typical cutoff frequency is 12000 Hz.</p>

<p>This option is only active when the up-mix is enabled.</p> <p><b>channelmix.rear-delay = 12.0</b></p>
<p>Apply a delay in milliseconds when up-mixing the rear channels. This improves specialization of the sound. A typical delay of 12 milliseconds is the default.</p>
<p>This is only active when the psd up-mix method is used.</p> <p><b>channelmix.stereo-widen = 0.0</b></p>
<p>Subtracts some of the front center signal from the stereo channels. This moves the dialogs more to the center speaker and leaves the ambient sound in the stereo channels.</p>
<p>This is only active when up-mix is enabled and a Front Center channel is mixed.</p> <p><b>channelmix.hilbert-taps = 0</b></p>
<p>This option will apply a 90 degree phase shift to the rear channels to improve specialization. Taps needs to be between 15 and 255 with more accurate results (and more CPU consumption) for higher values.</p>
<p>This is only active when the psd up-mix method is used.</p> <p><b>dither.noise = 0</b></p>
<p>This option will add N bits of random data to the signal. When no dither.method is specified, the random data will flip between [-(1&lt;&lt;(N-1)), 0] every 1024 samples. With a dither.method, the dither noise is amplified with 1&lt;&lt;(N-1) bits.</p>
<p>This can be used to keep some amplifiers alive during silent periods. One or two bits of noise is usually enough, otherwise the noise will become audible. This is usually used together with session.suspend-timeout-seconds to disable suspend in the session manager.</p>

<p>Note that PipeWire uses floating point operations with 24 bits precission for all of the audio processing. Conversion to 24 bits integer sample formats is lossless and conversion to 32 bits integer sample formats are simply padded with 0 bits at the end. This means that the dither noise is always only in the 24 most significant bits.</p> <p><b>dither.method = none</b></p>
<p>Optional dithering can be done on the quantized output signal.</p>
<p>There are 6 modes available:</p>

<dl> 
<dt>1.</dt> 
<dd>none No dithering is done.</dd> 
<dt>2.</dt> 
<dd>rectangular Dithering with a rectangular noise distribution. This adds random bits in the [-0.5, 0.5] range to the signal with even distribution.</dd> 
<dt>3.</dt> 
<dd>triangular Dithering with a triangular noise distribution. This add random bits in the [-1.0, 1.0] range to the signal with triangular distribution around 0.0.</dd> 
<dt>4.</dt> 
<dd>triangular-hf Dithering with a sloped triangular noise distribution.</dd> 
<dt>5.</dt> 
<dd>wannamaker3 Additional noise shaping is performed on the sloped triangular dithering to move the noise to the more inaudible range. This is using the &quot;F-Weighted&quot; noise filter described by Wannamaker.</dd> 
<dt>6.</dt> 
<dd>shaped5 Additional noise shaping is performed on the triangular dithering to move the noise to the more inaudible range. This is using the Lipshitz filter.</dd>
</dl>
<p>Dithering is only useful for conversion to a format with less than 24 bits and will be disabled otherwise.</p> <h3>Debug Parameters</h3>
<p><b>debug.wav-path = &quot;&quot;</b></p>
<p>Make the stream to also write the raw samples to a WAV file for debugging purposes.</p> <h3>Other Parameters</h3>
<p>These control low-level technical features:</p>

<p><b>clock.quantum-limit </b></p>
<p><b>See <a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b></p>
<p><b>resample.peaks = false # boolean</b></p>
<p>Instead of actually resampling, produce peak amplitude values as output. This is used for volume monitoring, where it is set as a property of the &quot;recording&quot; stream.</p>
<p><b>resample.prefill = false # boolean</b></p>
<p>Prefill resampler buffers with silence. This affects the initial samples produced by the resampler.</p>
<p><b>adapter.auto-port-config = null # JSON</b></p>
<p>If specified, configure the ports of the node when it is created, instead of leaving that to the session manager to do. This is useful (only) for minimal configurations without a session manager.</p>
<p>Value is SPA JSON of the form:</p>

<pre>{
    mode = &quot;none&quot;,          # &quot;none&quot;, &quot;passthrough&quot;, &quot;convert&quot;, &quot;dsp&quot;
    monitor = false,        # boolean
    control = false,        # boolean
    position = &quot;preserve&quot;   # &quot;unknown&quot;, &quot;aux&quot;, &quot;preserve&quot;
}
</pre>
<p> <br/> See <b>spa_param_port_config</b> for the meaning.</p> <h2>ALSA PROPERTIES</h2> <h3>Monitor properties</h3>
<p><b>alsa.use-acp = true # boolean</b></p>
<p>Use <b>ALSA Card Profiles</b> (ACP) for device configuration. This autodetects available ALSA devices and configures port and hardware mixers.</p>
<p><b>alsa.use-ucm # boolean</b></p>
<p>Enable or disable UCM for all devices. Default: unset.</p>
<p><b>alsa.udev.expose-busy # boolean</b></p>
<p>Expose the ALSA card even if it is busy/in use. Default false. This can be useful when some of the PCMs are in use by other applications but the other free PCMs should still be exposed.</p> <h3>Device properties</h3>
<p><b>api.alsa.path # string</b></p>
<p>ALSA device path as can be used in snd_pcm_open() and snd_ctl_open().</p>
<p><b>api.alsa.use-ucm = true # boolean</b></p>
<p>When ACP is enabled and a UCM configuration is available for a device, by default it is used instead of the ACP profiles. This option allows you to disable this and use the ACP profiles instead.</p>
<p>This option does nothing if alsa.use-acp is set to false.</p> <p><b>api.alsa.soft-mixer = false # boolean</b></p>
<p>Setting this option to true will disable the hardware mixer for volume control and mute. All volume handling will then use software volume and mute, leaving the hardware mixer untouched. This can be interesting to work around bugs in the mixer detection or decibel reporting. The hardware mixer will still be used to mute unused audio paths in the device. Use api.alsa.disable-mixer-path to also disable mixer path selection.</p>
<p><b>api.alsa.disable-mixer-path = false # boolean</b></p>
<p>Setting this option to true will disable the hardware mixer path selection. The hardware mixer path is the configuration of the mixer depending on the jacks that are inserted in the card. If this is disabled, you will have to manually enable and disable mixer controls but it can be used to work around bugs in the mixer. The hardware mixer will still be used for volume and mute. Use api.alsa.soft-mixer to also disable hardware volume and mute.</p>
<p><b>api.alsa.ignore-dB = false # boolean</b></p>
<p>Setting this option to true will ignore the decibel setting configured by the driver. Use this when the driver reports wrong settings.</p>
<p><b>device.profile-set # string</b></p>
<p>This option can be used to select a custom ACP profile-set name for the device. This can be configured in UDev rules, but it can also be specified here. The default is to use &quot;default.conf&quot; unless there is a matching udev rule.</p>
<p><b>device.profile # string</b></p>
<p>The initial active profile name. The default is to start from the &quot;Off&quot; profile and then let session manager select the best profile based on its policy.</p>
<p><b>api.acp.auto-profile = true # boolean</b></p>
<p>Automatically select the best profile for the device. The session manager usually disables this, as it handles this task instead. This can be enabled in custom configurations without the session manager handling this.</p>
<p><b>api.acp.auto-port = true # boolean</b></p>
<p>Automatically select the highest priority port that is available (&quot;port&quot; is a PulseAudio/ACP term, the equivalent of a &quot;Route&quot; in PipeWire). The session manager usually disables this, as it handles this task instead. This can be enabled in custom configurations without the session manager handling this.</p>
<p><b>api.acp.probe-rate # integer</b></p>
<p>Sets the samplerate used for probing the ALSA devices and collecting the profiles and ports.</p>
<p><b>api.acp.pro-channels # integer</b></p>
<p>Sets the number of channels to use when probing the &quot;Pro Audio&quot; profile. Normally, the maximum amount of channels will be used but with this setting this can be reduced, which can make it possible to use other samplerates on some devices.</p>
<p><b>api.alsa.split-enable # boolean</b></p>
<p>For UCM devices with split PCMs, don't split to multiple PCMs using alsa-lib plugins, but instead add api.alsa.split properties to emitted nodes with PCM splitting information.</p> <p><b>api.acp.disable-pro-audio = false # boolean</b></p>
<p>Disable the &quot;Pro Audio&quot; profile for this device.</p>
<p><b>api.acp.use-eld-channels = false # boolean</b></p>
<p>Use the channel count and mapping the connected HDMI device provides via ELD information.</p> <h3>Node properties</h3>
<p><b>audio.channels # integer</b></p>
<p>The number of audio channels to open the device with. Defaults depends on the profile of the device.</p>
<p><b>audio.rate # integer</b></p>
<p>The audio rate to open the device with. Default is 0, which means to open the device with a rate as close to the graph rate as possible.</p>
<p><b>audio.format # string</b></p>
<p>The audio format to open the device in. By default this is &quot;UNKNOWN&quot;, which will open the device in the best possible bits (32/24/16/8..). You can force a format like S16_LE or S32_LE.</p>
<p><b>audio.position # JSON array of strings</b></p>
<p>The audio position of the channels in the device. This is auto detected based on the profile. You can configure an array of channel positions, like &quot;[ FL, FR ]&quot;.</p>
<p><b>audio.layout # string</b></p>
<p>The audio layout of the channels in the device. You can use any of the predefined layouts, like &quot;Stereo&quot;, &quot;5.1&quot; etc.</p>
<p><b>audio.allowed-rates # JSON array of integers</b></p>
<p>The allowed audio rates to open the device with. Default is &quot;[ ]&quot;, which means the device can be opened in any supported rate.</p>
<p>Only rates from the array will be used to open the device. When the graph is running with a rate not listed in the allowed-rates, the resampler will be used to resample to the nearest allowed rate.</p> <p><b>api.alsa.period-size # integer</b></p>
<p>The period size to open the device in. By default this is 0, which will open the device in the default period size to minimize latency.</p>
<p><b>api.alsa.period-num # integer</b></p>
<p>The amount of periods to use in the device. By default this is 0, which means to use as many as possible.</p>
<p><b>api.alsa.headroom # integer</b></p>
<p>The amount of extra space to keep in the ringbuffer. The default is 0. Higher values can be configured when the device read and write pointers are not accurately reported.</p>
<p><b>api.alsa.start-delay = 0 # integer</b></p>
<p>Some devices need some time before they can report accurate hardware pointer positions. In those cases, an extra start delay can be added to compensate for this startup delay. This sets the startup delay in samples.</p>
<p><b>api.alsa.disable-mmap = false # boolean</b></p>
<p>Disable mmap operation of the device and use the ALSA read/write API instead. Default is false, mmap is preferred.</p>
<p><b>api.alsa.disable-batch # boolean</b></p>
<p>Ignore the ALSA batch flag. If the batch flag is set, ALSA will need an extra period to update the read/write pointers. Ignore this flag from ALSA can reduce the latency. Default is false.</p>
<p><b>api.alsa.use-chmap # boolean</b></p>
<p>Use the driver provided channel map. Default is true when using UCM, false otherwise because many driver don't report this correctly.</p>
<p><b>api.alsa.multi-rate # boolean</b></p>
<p>Allow devices from the same card to be opened in multiple sample rates. Default is true. Some older drivers did not properly advertise the capabilities of the device and only really supported opening the device in one rate.</p>
<p><b>api.alsa.htimestamp = false # boolean</b></p>
<p>Use ALSA htimestamps in scheduling, instead of the system clock. Some ALSA drivers produce bad timestamps, so this is not enabled by default and will be disabled at runtime if it looks like the ALSA timestamps are bad.</p>
<p><b>api.alsa.htimestamp.max-errors # integer</b></p>
<p>Specify the number of consecutive errors before htimestamp is disabled. Setting this to 0 makes htimestamp never get disabled.</p>
<p><b>api.alsa.disable-tsched = false # boolean</b></p>
<p>Disable timer-based scheduling, and use IRQ for scheduling instead. The &quot;Pro Audio&quot; profile will usually enable this setting, if it is expected it works on the hardware.</p>
<p><b>api.alsa.dll-bandwidth-max # double</b></p>
<p>Sets the maximum bandwidth of the DLL (delay-locked loop) filter used to smooth out rate adjustments. The default value may be too responsive in some scenarios. For example, with UAC2 pitch control, the host reacts more slowly compared to local resampling, so using a lower bandwidth helps avoid oscillations or instability.</p>
<p><b>api.alsa.auto-link = false # boolean</b></p>
<p>Link follower PCM devices to the driver PCM device when using IRQ-based scheduling. The &quot;Pro Audio&quot; profile will usually enable this setting, if it is expected it works on the hardware.</p>
<p><b>latency.internal.rate # integer</b></p>
<p>Static set the device systemic latency, in samples at playback rate.</p>
<p><b>latency.internal.ns # integer</b></p>
<p>Static set the device systemic latency, in nanoseconds.</p>
<p><b>api.alsa.path # string</b></p>
<p>UNDOCUMENTED</p>
<p><b>api.alsa.pcm.card # integer</b></p>
<p>Card index to open. Usually determined from api.alsa.path.</p>
<p><b>api.alsa.open.ucm # boolean</b></p>
<p>Open device using UCM.</p>
<p><b>api.alsa.bind-ctls # boolean</b></p>
<p>UNDOCUMENTED</p>
<p><b>api.alsa.bind-ctl.NAME # boolean</b></p>
<p>UNDOCUMENTED</p>
<p><b>iec958.codecs # JSON array of string</b></p>
<p>Enable only specific IEC958 codecs. This can be used to disable some codecs the hardware supports. Available values: PCM, AC3, DTS, MPEG, MPEG2-AAC, EAC3, TRUEHD, DTSHD</p>
<p><b>api.alsa.split.parent # boolean</b></p>
<p>PCM is UCM SplitPCM parent PCM, to be opened with SplitPCM set.</p> <p><b>api.alsa.split.position # JSON</b></p>
<p>(SPA JSON list) If present, this is a virtual device corresponding to a subset of channels in an underlying PCM, listed in this property. Informative property.</p>
<p><b>api.alsa.split.hw-position # JSON</b></p>
<p>(SPA JSON list) Channel map of the underlying split PCM. Informative property.</p>
<p><b>api.alsa.dsd-lsb = false # boolean</b></p>
<p>Use LSB bit order for DSD audio output.</p> <h2>ALSA MIDI PROPERTIES</h2> <h3>Node properties</h3>
<p>For ALSA MIDI in Wireplumber, MIDI bridge node properties are configured in the monitor properties.</p>

<p><b>api.alsa.seq.ump = true # boolean</b></p>
<p>Use MIDI 2.0 if possible.</p>
<p><b>api.alsa.seq.min-pool = 500 # integer</b></p>
<p>UNDOCUMENTED</p>
<p><b>api.alsa.seq.max-pool = 2000 # integer</b></p>
<p>UNDOCUMENTED</p>
<p><b>clock.name = &quot;clock.system.monotonic&quot; # string</b></p>
<p>Clock to follow.</p>
<p><b>api.alsa.path = &quot;default&quot; # string</b></p>
<p>Sequencer device to use.</p>
<p><b>api.alsa.disable-longname = true # boolean</b></p>
<p>If card long name should not be passed to MIDI port.</p> <h2>BLUETOOTH PROPERTIES</h2> <h3>Monitor properties</h3>
<p>The following are settings for the Bluetooth device monitor, not device or node properties:</p>

<p><b>bluez5.roles = [ a2dp_sink a2dp_source bap_sink bap_source bap_bcast_sink bap_bcast_source hfp_hf hfp_ag ] # JSON array of string</b></p>
<p>Enabled roles.</p>
<p>Currently some headsets (Sony WH-1000XM3) are not working with both hsp_ag and hfp_ag enabled, so by default we enable only HFP.</p>

<p>Supported roles:</p>
<ul> <li>hsp_hs (HSP Headset),</li> <li>hsp_ag (HSP Audio Gateway),</li> <li>hfp_hf (HFP Hands-Free),</li> <li>hfp_ag (HFP Audio Gateway)</li> <li>a2dp_sink (A2DP Audio Sink)</li> <li>a2dp_source (A2DP Audio Source)</li> <li>bap_sink (LE Audio Basic Audio Profile Sink)</li> <li>bap_source (LE Audio Basic Audio Profile Source)</li> <li>bap_bcast_sink (LE Audio Basic Audio Profile Broadcast Sink)</li> <li>bap_bcast_source (LE Audio Basic Audio Profile Broadcast Source)</li>
</ul> <p><b>bluez5.codecs # JSON array of string</b></p>
<p>Enabled A2DP codecs (default: all). Possible values: sbc, sbc_xq, aac, aac_eld, aptx, aptx_hd, aptx_ll, aptx_ll_duplex, faststream, faststream_duplex, lc3plus_h3, ldac, opus_05, opus_05_51, opus_05_71, opus_05_duplex, opus_05_pro, opus_g, lc3.</p>
<p><b>bluez5.default.rate # integer</b></p>
<p>Default audio rate.</p>
<p><b>bluez5.default.channels # integer</b></p>
<p>Default audio channels.</p>
<p><b>bluez5.hfphsp-backend # integer</b></p>
<p>HFP/HSP backend (default: native). Available values: any, none, hsphfpd, ofono, native</p>
<p><b>bluez5.hfphsp-backend-native-modem # string</b></p>  <p><b>bluez5.hfphsp-backend-native-pts # boolean</b></p>
<p>Enable specific workarounds for Bluetooth qualification.</p>
<p><b>bluez5.disable-dummy-call # boolean</b></p>
<p>By default a call status event is sent on audio stream connection/disconnection to workaround some headset timeout disconnection when the HFP HF is used by another application than telephony one, e.g. a conference application/website. This prevent to send this event.</p>
<p><b>bluez5.dummy-avrcp player # boolean</b></p>
<p>Register dummy AVRCP player. Some devices have wrongly functioning volume or playback controls if this is not enabled. Default: false</p>
<p><b>bluez5.enable-sbc-xq # boolean</b></p>
<p>Override device quirk list and enable SBC-XQ for devices for which it is disabled.</p>
<p><b>bluez5.enable-msbc # boolean</b></p>
<p>Override device quirk list and enable MSBC for devices for which it is disabled.</p>
<p><b>bluez5.enable-hw-volume # boolean</b></p>
<p>Override device quirk list and enable hardware volume fo devices for which it is disabled.</p>
<p><b>bluez5.hw-offload-sco # boolean</b></p>
<p>HFP/HSP hardware offload SCO support (default: false).</p>
<p>This feature requires a custom configuration that routes SCO audio to ALSA nodes, in a platform-specific way. See tests/examples/bt-pinephone.lua in WirePlumber for an example. Do not enable this setting if you don't know what all this means, as it won't work.</p> <p><b>bluez5.hw-offload-datapath # integer</b></p>
<p>HFP/HSP hardware offload data path ID (default: 0).</p>
<p>This feature configures the SCO hardware‑offload data path for HFP/HSP using the Bluetooth SIG–specified procedure. It is intended for advanced setups and vendor integrations. Do not edit this unless required; incorrect values can disable SCO offload.</p> <p><b>bluez5.a2dp.opus.pro.channels = 3 # integer</b></p>
<p>PipeWire Opus Pro audio profile channel count.</p>
<p><b>bluez5.a2dp.opus.pro.coupled-streams = 1 # integer</b></p>
<p>PipeWire Opus Pro audio profile coupled stream count.</p>
<p><b>bluez5.a2dp.opus.pro.locations = &quot;FL,FR,LFE&quot; # string</b></p>
<p>PipeWire Opus Pro audio profile audio channel locations.</p>
<p><b>bluez5.a2dp.opus.pro.max-bitrate = 600000 # integer</b></p>
<p>PipeWire Opus Pro audio profile max bitrate.</p>
<p><b>bluez5.a2dp.opus.pro.frame-dms = 50 # integer</b></p>
<p>PipeWire Opus Pro audio profile frame duration (1/10 ms).</p>
<p><b>bluez5.a2dp.opus.pro.bidi.channels = 1 # integer</b></p>
<p>PipeWire Opus Pro audio profile duplex channels.</p>
<p><b>bluez5.a2dp.opus.pro.bidi.coupled-streams = 0 # integer</b></p>
<p>PipeWire Opus Pro audio profile duplex coupled stream count.</p>
<p><b>bluez5.a2dp.opus.pro.bidi.locations = &quot;FC&quot; # string</b></p>
<p>PipeWire Opus Pro audio profile duplex coupled channel locations.</p>
<p><b>bluez5.a2dp.opus.pro.bidi.max-bitrate = 160000 # integer</b></p>
<p>PipeWire Opus Pro audio profile duplex max bitrate.</p>
<p><b>bluez5.a2dp.opus.pro.bidi.frame-dms = 400 # integer</b></p>
<p>PipeWire Opus Pro audio profile duplex frame duration (1/10 ms).</p>
<p><b>bluez5.bcast_source.config = [] # JSON</b></p>
<p>For a per-adapter configuration of multiple BIGs use an &quot;adapter&quot; entry in the BIG with the BD address. Example:</p>
<pre>bluez5.bcast_source.config = [
  {
    &quot;broadcast_code&quot;: &quot;Børne House&quot;,
    &quot;encryption: false,
    &quot;sync_factor&quot;: 2,
    &quot;bis&quot;: [
      { # BIS configuration
        &quot;qos_preset&quot;: &quot;16_2_1&quot;, # QOS preset name from table Table 6.4 from BAP_v1.0.1.
        &quot;audio_channel_allocation&quot;: 1, # audio channel allocation configuration for the BIS
        &quot;metadata&quot;: [ # metadata configurations for the BIS
           { &quot;type&quot;: 1, &quot;value&quot;: [ 1, 1 ] }
        ]
      }
    ]
  }
]
</pre> <p><b>bluez5.bap-server-capabilities.rates # Array of integers</b></p>
<p>Supported sampling frequencies for the LC3 codec (default: all). Possible values: 8000, 16000, 24000, 32000, 44100, 48000</p>
<p><b>bluez5.bap-server-capabilities.durations # Array of doubles</b></p>
<p>Supported frame durations for the LC3 codec (default: all). Possible values: 7.5, 10</p>
<p><b>bluez5.bap-server-capabilities.channels # Array of integers</b></p>
<p>Supported audio channel counts for the LC3 codec (default: [1, 2]). Possible values: 1, 2, 3, 4, 5, 6, 7, 8</p>
<p><b>bluez5.bap-server-capabilities.framelen_min # integer</b></p>
<p>Minimum number of octets supported per codec frame for the LC3 codec (default: 20).</p>
<p><b>bluez5.bap-server-capabilities.framelen_max # integer</b></p>
<p>Maximum number of octets supported per codec frame for the LC3 codec (default: 400).</p>
<p><b>bluez5.bap-server-capabilities.max_frames # integer</b></p>
<p>Maximum number of codec frames supported per SDU for the LC3 codec (default: 2).</p>
<p><b>bluez5.bap-server-capabilities.sink.locations # JSON or integer</b></p>
<p>Sink audio locations of the server, as channel positions or PACS bitmask. Example: FL,FR</p>
<p><b>bluez5.bap-server-capabilities.sink.contexts # integer</b></p>
<p>Available sink contexts PACS bitmask of the the server.</p>
<p><b>bluez5.bap-server-capabilities.sink.supported-contexts # integer</b></p>
<p>Supported sink contexts PACS bitmask of the the server.</p>
<p><b>bluez5.bap-server-capabilities.sink.delay-min # integer</b></p>
<p>Minimum presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.sink.delay-max # integer</b></p>
<p>Maximum presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.sink.preferred-delay-min # integer</b></p>
<p>Minimum preferred presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.sink.preferred-delay-max # integer</b></p>
<p>Maximum preferred presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.source.locations # JSON or integer</b></p>
<p>Source audio locations of the server, as channel positions or PACS bitmask. Example: FL,FR</p>
<p><b>bluez5.bap-server-capabilities.source.contexts # integer</b></p>
<p>Available source contexts PACS bitmask of the the server.</p>
<p><b>bluez5.bap-server-capabilities.source.supported-contexts # integer</b></p>
<p>Supported source contexts PACS bitmask of the the server.</p>
<p><b>bluez5.bap-server-capabilities.source.delay-min # integer</b></p>
<p>Minimum presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.source.delay-max # integer</b></p>
<p>Maximum presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.source.preferred-delay-min # integer</b></p>
<p>Minimum preferred presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-capabilities.source.preferred-delay-max # integer</b></p>
<p>Maximum preferred presentation delay supported, in microseconds.</p>
<p><b>bluez5.bap-server-tmap-features = null # array of string</b></p>
<p>Override advertised TMAP service features. See TMAP specification for their meaning. Possible values: &quot;cg&quot;, &quot;ct&quot;, &quot;ums&quot;, &quot;umr&quot;, &quot;bms&quot;, &quot;bmr&quot;. Default: none.</p>
<p><b>bluez5.bap-server-gmap-features = null # array of string</b></p>
<p>Override advertised GMAP service features. See GMAP specification for their meaning. Possible values: &quot;ugg&quot;, &quot;ugt&quot;, &quot;bgs&quot;, &quot;bgr&quot;, &quot;ugg-multiplex&quot;, &quot;ugg-96kbps-source&quot;, &quot;ugg-multisink&quot;, &quot;ugt-source&quot;, &quot;ugt-80kbps-source&quot;, &quot;ugt-sink&quot;, &quot;ugt-64kbps-sink&quot;, &quot;ugt-multiplex&quot;, &quot;ugt-multisink&quot;, &quot;ugt-multisource&quot;, &quot;bgs-96kbps&quot;, &quot;bgr-multisink&quot;, &quot;bgr-multiplex&quot;. Default: none.</p> <h3>Device properties</h3>
<p><b>bluez5.auto-connect # boolean</b></p>
<p>Auto-connect devices on start up. Disabled by default if the property is not specified.</p>
<p><b>bluez5.hw-volume = [ hfp_ag hsp_ag a2dp_source ] # JSON array of string</b></p>
<p>Profiles for which to enable hardware volume control.</p>
<p><b>bluez5.profile # string</b></p>
<p>Initial device profile. This usually has no effect as the session manager overrides it.</p>
<p><b>bluez5.a2dp.ldac.quality = &quot;auto&quot; # string</b></p>
<p>LDAC encoding quality Available values:</p><ul> <li>auto (Adaptive Bitrate, default)</li> <li>hq (High Quality, 990/909kbps)</li> <li>sq (Standard Quality, 660/606kbps)</li> <li>mq (Mobile use Quality, 330/303kbps)</li>
</ul> <p><b>bluez5.a2dp.aac.bitratemode = 0 # integer</b></p>
<p>AAC variable bitrate mode. Available values: 0 (cbr, default), 1-5 (quality level)</p>
<p><b>bluez5.a2dp.opus.pro.application = &quot;audio&quot; # string</b></p>
<p>PipeWire Opus Pro Audio encoding mode: audio, voip, lowdelay</p>
<p><b>bluez5.a2dp.opus.pro.bidi.application = &quot;audio&quot; # string</b></p>
<p>PipeWire Opus Pro Audio duplex encoding mode: audio, voip, lowdelay</p>
<p><b>bluez5.bap.cig = &quot;auto&quot; # integer, or 'auto'</b></p>
<p>Set CIG ID for BAP unicast streams of the device.</p>
<p><b>bluez5.bap.preset = &quot;auto&quot; # string</b></p>
<p>BAP QoS preset name that needed to be used with vendor config. This property is experimental. Available: &quot;48_2_1&quot;, ... as in the BAP specification.</p>
<p><b>bluez5.bap.rtn # integer</b></p>
<p>BAP QoS preset name that needed to be used with vendor config. This property is experimental. Default: as per QoS preset.</p>
<p><b>bluez5.bap.latency # integer</b></p>
<p>BAP QoS latency that needs to be applied for vendor defined preset This property is experimental. Default: as QoS preset.</p>
<p><b>bluez5.bap.delay = 40000 # integer</b></p>
<p>BAP QoS delay that needs to be applied for vendor defined preset This property is experimental. Default: as per QoS preset.</p>
<p><b>bluez5.framing = false # boolean</b></p>
<p>BAP QoS framing that needs to be applied for vendor defined preset This property is experimental. Default: as per QoS preset.</p>
<p><b>bluez5.bap.force-target-latency = &quot;balanced&quot; # string</b></p>
<p>BAP QoS target latency profile forced for QoS configuration selection. If not set or set to &quot;balanced&quot;, both low-latency and high-reliability QoS configuration table are used. This property is experimental. Available: low-latency, high-reliability, balanced</p> <h3>Node properties</h3>
<p><b>bluez5.media-source-role # string</b></p>
<p>Media source role for Bluetooth clients connecting to this instance. Available values:</p><ul> <li>playback: playing stream to speakers</li> <li>input: appear as source node.</li>
</ul> <p><b>bluez5.decode-buffer.latency # integer</b></p>
<p>Applies on media source nodes and defines the target amount of samples to be buffered on the output of the decoder. Default: 0, which means it is automatically determined.</p>
<p><b>node.latency-offset-msec # string</b></p>
<p>Applies only for BLE MIDI nodes. Latency adjustment to apply on the node. Larger values add a constant latency, but reduces timing jitter caused by Bluetooth transport.</p>
<p><b>bluez5.debug.iso-mono = false # boolean</b></p>
<p>Debugging option for forcing ISO sinks send identical packets out for all streams.</p> <h2>PORT PROPERTIES</h2>
<p>Port properties are usually not directly configurable via PipeWire configuration files, as they are determined by applications creating them. Below are some port properties may interesting for users:</p>

<p><b>port.name # string</b></p>
<p>port name</p> <p><b>port.alias # string</b></p>
<p>port alias</p> <p><b>See also</b></p>
<p><b>Key Names</b> in the API documentation for a full list.</p> <h2>LINK PROPERTIES</h2>
<p>Link properties are usually not directly configurable via PipeWire configuration files, as they are determined by applications creating them.</p>

<p><b>See also</b></p>
<p><b>Key Names</b> in the API documentation for a full list.</p> <h2>CLIENT PROPERTIES</h2>
<p>Client properties are usually not directly configurable via PipeWire configuration files, as they are determined by the application connecting to PipeWire. Clients are however affected by the settings in <b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b> and session manager settings.</p>

<p><b>Note</b></p>
<p>Only the properties pipewire.* are safe to use for security purposes such as identifying applications and their capabilities, as clients can set and change other properties freely.</p>
<p>Below are some client properties may interesting for users.</p>

<p><b>application.name # string</b></p>
<p>application keys</p>
<p>application name. Ex: &quot;Totem Music Player&quot;</p> <p><b>application.process.id # integer</b></p>
<p>process id (pid)</p> <p><b>pipewire.sec.pid # integer</b></p>
<p>Client pid, set by protocol.</p>
<p>Note that for PulseAudio applications, this is the PID of the pipewire-pulse process.</p> <p><b>See also</b></p>
<p><b>Key Names</b> in the API documentation for a full list.</p> <h2>RUNTIME SETTINGS</h2>
<p>Objects such as devices and nodes also have <i>parameters</i> that can be modified after the object has been created. For example, the active device profile, channel volumes, and so on.</p>

<p>For some objects, the <i>parameters</i> also allow changing some of the <i>properties</i>. The settings of most ALSA and virtual device parameters can be configured also at runtime.</p>

<p>These settings are available in device <i>parameter</i> called Props in its params field. They can be seen e.g. using pw-dump &lt;<b>id</b>&gt;<b> for an ALSA device:</b></p>

<pre>{
...
      &quot;Props&quot;: [
        {
          ...
          &quot;params&quot;: [
              &quot;audio.channels&quot;,
              2,
              &quot;audio.rate&quot;,
              0,
              &quot;audio.format&quot;,
              &quot;UNKNOWN&quot;,
              &quot;audio.position&quot;,
              &quot;[ FL, FR ]&quot;,
              &quot;audio.allowed-rates&quot;,
              &quot;[  ]&quot;,
              &quot;api.alsa.period-size&quot;,
              0,
              &quot;api.alsa.period-num&quot;,
              0,
              &quot;api.alsa.headroom&quot;,
              0,
              &quot;api.alsa.start-delay&quot;,
              0,
              &quot;api.alsa.disable-mmap&quot;,
              false,
              &quot;api.alsa.disable-batch&quot;,
              false,
              &quot;api.alsa.use-chmap&quot;,
              false,
              &quot;api.alsa.multi-rate&quot;,
              true,
              &quot;latency.internal.rate&quot;,
              0,
              &quot;latency.internal.ns&quot;,
              0,
              &quot;clock.name&quot;,
              &quot;api.alsa.c-1&quot;
            ]
          }
...</pre>
<p>They generally have the same names and meaning as the corresponding properties.</p>

<p>One or more params can be changed using <b><a href="/docs/linux/man/1-pw-cli/">pw-cli</a>(1)</b>:</p>

<pre>pw-cli s &lt;id&gt; Props '{ params = [ &quot;api.alsa.headroom&quot; 1024 ] }'
</pre>
<p> <br/> These settings are not saved and need to be reapplied for each session manager restart.</p> <h2>ALSA CARD PROFILES</h2>
<p>The sound card profiles (&quot;Analog stereo&quot;, &quot;Analog stereo duplex&quot;, ...) except &quot;Pro Audio&quot; come from two sources:</p>

<ul> <li>UCM: ALSA Use Case Manager: the profile configuration system from ALSA. See https://github.com/alsa-project/alsa-ucm-conf/</li> <li>ACP (&quot;Alsa Card Profiles&quot;): Pulseaudio's profile system ported to PipeWire. See https://www.freedesktop.org/wiki/Software/PulseAudio/Backends/ALSA/Profiles/</li>
</ul>
<p>See the above links on how to configure these systems.</p>

<p>For ACP, PipeWire looks for the profile configuration files under</p>

<ul> <li>~/.config/alsa-card-profile</li> <li>/etc/alsa-card-profile</li> <li>/usr/share/alsa-card-profile/mixer`.</li>
</ul>
<p>The path and profile-set files are in subdirectories paths and profile-sets of these directories. It is possible to override individual files locally by putting a modified copy into the ACP directories under ~/.config or /etc.</p> <h2>OTHER OBJECT TYPES</h2>
<p>Technically, PipeWire objects is what are manipulated by applications using the PipeWire API.</p>

<p>The list of object types that are usually &quot;exported&quot; (i.e. appear in <b><a href="/docs/linux/man/1-pw-dump/">pw-dump</a>(1)</b> output) is larger than considered above:</p>

<ul> <li>Node</li> <li>Device</li> <li>Port</li> <li>Link</li> <li>Client</li> <li>Metadata</li> <li>Module</li> <li>Profiler</li> <li>SecurityContext</li>
</ul>
<p>Monitors do not appear in this list; they are not usually exported, and technically also Device objects. They are considered above as a separate object type because they have configurable properties.</p>

<p>Metadata objects are what is manipulated with <b><a href="/docs/linux/man/1-pw-metadata/">pw-metadata</a>(1)</b></p>

<p>Modules can be loaded in configuration files, or by PipeWire applications.</p>

<p>The Profiler and SecurityContext objects only provide corresponding PipeWire APIs.</p> <h2>INDEX</h2> <h3>Monitor properties</h3>
<ul> <li>alsa.udev.expose-busy</li> <li>alsa.use-acp</li> <li>alsa.use-ucm</li> <li>api.alsa.disable-longname</li> <li>api.alsa.path</li> <li>api.alsa.seq.max-pool</li> <li>api.alsa.seq.min-pool</li> <li>api.alsa.seq.ump</li> <li>bluez5.a2dp.opus.pro.bidi.channels</li> <li>bluez5.a2dp.opus.pro.bidi.coupled-streams</li> <li>bluez5.a2dp.opus.pro.bidi.frame-dms</li> <li>bluez5.a2dp.opus.pro.bidi.locations</li> <li>bluez5.a2dp.opus.pro.bidi.max-bitrate</li> <li>bluez5.a2dp.opus.pro.channels</li> <li>bluez5.a2dp.opus.pro.coupled-streams</li> <li>bluez5.a2dp.opus.pro.frame-dms</li> <li>bluez5.a2dp.opus.pro.locations</li> <li>bluez5.a2dp.opus.pro.max-bitrate</li> <li>bluez5.bap-server-capabilities.channels</li> <li>bluez5.bap-server-capabilities.durations</li> <li>bluez5.bap-server-capabilities.framelen_max</li> <li>bluez5.bap-server-capabilities.framelen_min</li> <li>bluez5.bap-server-capabilities.max_frames</li> <li>bluez5.bap-server-capabilities.rates</li> <li>bluez5.bap-server-capabilities.sink.contexts</li> <li>bluez5.bap-server-capabilities.sink.delay-max</li> <li>bluez5.bap-server-capabilities.sink.delay-min</li> <li>bluez5.bap-server-capabilities.sink.locations</li> <li>bluez5.bap-server-capabilities.sink.preferred-delay-max</li> <li>bluez5.bap-server-capabilities.sink.preferred-delay-min</li> <li>bluez5.bap-server-capabilities.sink.supported-contexts</li> <li>bluez5.bap-server-capabilities.source.contexts</li> <li>bluez5.bap-server-capabilities.source.delay-max</li> <li>bluez5.bap-server-capabilities.source.delay-min</li> <li>bluez5.bap-server-capabilities.source.locations</li> <li>bluez5.bap-server-capabilities.source.preferred-delay-max</li> <li>bluez5.bap-server-capabilities.source.preferred-delay-min</li> <li>bluez5.bap-server-capabilities.source.supported-contexts</li> <li>bluez5.bap-server-gmap-features</li> <li>bluez5.bap-server-tmap-features</li> <li>bluez5.bcast_source.config</li> <li>bluez5.codecs</li> <li>bluez5.default.channels</li> <li>bluez5.default.rate</li> <li>bluez5.disable-dummy-call</li> <li>bluez5.dummy-avrcp</li> <li>bluez5.enable-hw-volume</li> <li>bluez5.enable-msbc</li> <li>bluez5.enable-sbc-xq</li> <li>bluez5.hfphsp-backend</li> <li>bluez5.hfphsp-backend-native-modem</li> <li>bluez5.hfphsp-backend-native-pts</li> <li>bluez5.hw-offload-datapath</li> <li>bluez5.hw-offload-sco</li> <li>bluez5.roles</li> <li>clock.name</li>
</ul> <h3>Device properties</h3>
<ul> <li>api.acp.auto-port</li> <li>api.acp.auto-profile</li> <li>api.acp.disable-pro-audio</li> <li>api.acp.pro-channels</li> <li>api.acp.probe-rate</li> <li>api.acp.use-eld-channels</li> <li>api.alsa.disable-mixer-path</li> <li>api.alsa.ignore-dB</li> <li>api.alsa.path</li> <li>api.alsa.soft-mixer</li> <li>api.alsa.split-enable</li> <li>api.alsa.split.parent</li> <li>api.alsa.use-ucm</li> <li>bluez5.a2dp.aac.bitratemode</li> <li>bluez5.a2dp.ldac.quality</li> <li>bluez5.a2dp.opus.pro.application</li> <li>bluez5.a2dp.opus.pro.bidi.application</li> <li>bluez5.auto-connect</li> <li>bluez5.bap.cig</li> <li>bluez5.bap.delay</li> <li>bluez5.bap.force-target-latency</li> <li>bluez5.bap.latency</li> <li>bluez5.bap.preset</li> <li>bluez5.bap.rtn</li> <li>bluez5.framing</li> <li>bluez5.hw-volume</li> <li>bluez5.profile</li> <li>device.class</li> <li>device.description</li> <li>device.disabled</li> <li>device.form-factor</li> <li>device.icon</li> <li>device.icon-name</li> <li>device.intended-roles</li> <li>device.name</li> <li>device.nick</li> <li>device.param.PARAM</li> <li>device.plugged</li> <li>device.product.id</li> <li>device.product.name</li> <li>device.profile</li> <li>device.profile-set</li> <li>device.serial</li> <li>device.vendor.id</li> <li>device.vendor.name</li>
</ul> <h3>Node properties</h3>
<ul> <li>adapter.auto-port-config</li> <li>api.alsa.auto-link</li> <li>api.alsa.bind-ctl.NAME</li> <li>api.alsa.bind-ctls</li> <li>api.alsa.disable-batch</li> <li>api.alsa.disable-mmap</li> <li>api.alsa.disable-tsched</li> <li>api.alsa.dll-bandwidth-max</li> <li>api.alsa.dsd-lsb</li> <li>api.alsa.headroom</li> <li>api.alsa.htimestamp</li> <li>api.alsa.htimestamp.max-errors</li> <li>api.alsa.multi-rate</li> <li>api.alsa.open.ucm</li> <li>api.alsa.path</li> <li>api.alsa.pcm.card</li> <li>api.alsa.period-num</li> <li>api.alsa.period-size</li> <li>api.alsa.split.hw-position</li> <li>api.alsa.split.position</li> <li>api.alsa.start-delay</li> <li>api.alsa.use-chmap</li> <li>audio.allowed-rates</li> <li>audio.channels</li> <li>audio.format</li> <li>audio.layout</li> <li>audio.position</li> <li>audio.rate</li> <li>bluez5.debug.iso-mono</li> <li>bluez5.decode-buffer.latency</li> <li>bluez5.media-source-role</li> <li>channelmix.disable</li> <li>channelmix.fc-cutoff</li> <li>channelmix.hilbert-taps</li> <li>channelmix.lfe-cutoff</li> <li>channelmix.lock-volumes</li> <li>channelmix.max-volume</li> <li>channelmix.min-volume</li> <li>channelmix.mix-lfe</li> <li>channelmix.normalize</li> <li>channelmix.rear-delay</li> <li>channelmix.stereo-widen</li> <li>channelmix.upmix</li> <li>channelmix.upmix-method</li> <li>clock.name</li> <li>clock.quantum-limit</li> <li>debug.wav-path</li> <li>device.id</li> <li>dither.method</li> <li>dither.noise</li> <li>iec958.codecs</li> <li>latency.internal.ns</li> <li>latency.internal.rate</li> <li>media.artist</li> <li>media.category</li> <li>media.class</li> <li>media.comment</li> <li>media.copyright</li> <li>media.date</li> <li>media.filename</li> <li>media.format</li> <li>media.icon</li> <li>media.icon-name</li> <li>media.language</li> <li>media.name</li> <li>media.role</li> <li>media.software</li> <li>media.title</li> <li>media.type</li> <li>monitor.channel-volumes</li> <li>node.always-process</li> <li>node.autoconnect</li> <li>node.description</li> <li>node.disabled</li> <li>node.dont-fallback</li> <li>node.dont-move</li> <li>node.dont-reconnect</li> <li>node.exclusive</li> <li>node.force-quantum</li> <li>node.force-rate</li> <li>node.latency</li> <li>node.latency-offset-msec</li> <li>node.link-group</li> <li>node.lock-quantum</li> <li>node.lock-rate</li> <li>node.loop.class</li> <li>node.loop.name</li> <li>node.name</li> <li>node.nick</li> <li>node.param.PARAM</li> <li>node.passive</li> <li>node.pause-on-idle</li> <li>node.rate</li> <li>node.suspend-on-idle</li> <li>node.target</li> <li>node.want-driver</li> <li>object.linger</li> <li>priority.driver</li> <li>priority.session</li> <li>resample.cutoff</li> <li>resample.disable</li> <li>resample.n-taps</li> <li>resample.param.blackman.alpha</li> <li>resample.param.exp.A</li> <li>resample.param.kaiser.alpha</li> <li>resample.param.kaiser.stopband-attenuation</li> <li>resample.param.kaiser.transition-bandwidth</li> <li>resample.peaks</li> <li>resample.prefill</li> <li>resample.quality</li> <li>resample.window</li> <li>session.suspend-timeout-seconds</li> <li>state.restore-props</li> <li>stream.dont-remix</li> <li>target.object</li>
</ul> <h3>Port properties</h3>
<ul> <li>port.alias</li> <li>port.name</li>
</ul> <h3>Client properties</h3>
<ul> <li>application.name</li> <li>application.process.id</li> <li>pipewire.sec.pid</li>
</ul> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-pipewire-conf/">pipewire.conf</a>(5)</b></p>
