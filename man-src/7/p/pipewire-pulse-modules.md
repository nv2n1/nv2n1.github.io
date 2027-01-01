---
title: "pipewire-pulse-modules(7)"
name: "pipewire-pulse-modules"
section: "7"
letter: "p"
url: "/docs/linux/man/7-pipewire-pulse-modules/"
description: "pipewire-pulse-modules – PipeWire Pulseaudio modules"
---

<p>pipewire-pulse-modules – PipeWire Pulseaudio modules</p>
 <h2>DESCRIPTION</h2>
<p>PipeWire's Pulseaudio emulation implements several Pulseaudio modules. It only supports its own built-in modules, and cannot load external modules written for Pulseaudio.</p>
 <h2>LOADING MODULES</h2>
<p>The built-in modules can be loaded using Pulseaudio client programs, for example pactl load-module &lt;module-name&gt; &lt;module-options&gt;. They can also added to pipewire-pulse.conf, typically by a drop-in file in ~/.config/pipewire/pipewire-pulse.conf.d/ containing the module name and its arguments</p>

<pre># ~/.config/pipewire/pipewire-pulse.conf.d/custom.conf
pulse.cmd = [
    { cmd = &quot;load-module&quot; args = &quot;module-null-sink sink_name=foo&quot; flags = [ ] }
]
</pre>
<p>To list all modules currently loaded, with their arguments:</p>

<pre>pactl list modules
</pre>
<p>For a short list of loaded modules:</p>

<pre>pactl list modules short
</pre>
<p>Modules may be unloaded using either the module-name or index number:</p>

<pre>pactl load-module &lt;module-name&gt; &lt;parameters&gt;
pactl unload-module &lt;module-name|index#&gt;</pre> <h2>COMMON MODULE OPTIONS</h2>
<p>Most modules that create streams/devices support the following properties:</p>
 <h3>sink_name, source_name</h3>
<p>Name for the sink (resp. source). Allowed characters in the name are a-z, A-Z, numbers, period (.) and underscore (_). The length must be 1-128 characters.</p>
 <h3>format</h3>
<p>The sample format. The supported audio formats are:</p>
 <h3>PCM</h3>
<ul> <li>u8: unsigned 8-bit integer</li> <li>aLaw: A-law encoded 8-bit integer</li> <li>uLaw: μ-law encoded 8-bit integer</li> <li>s16le: signed 16-bit little-endian integer</li> <li>s16be: signed 16-bit big-endian integer</li> <li>s16, s16ne: native-endian aliases for s16le or s16be</li> <li>s16re: reverse-endian alias for s16le or s16be</li> <li>float32le: 32-bit little-endian float</li> <li>float32be: 32-bit big-endian float</li> <li>float32, float32ne: native-endian aliases for float32le or float32be</li> <li>float32re: reverse-endian alias for float32le or float32be</li> <li>s32le: signed 32-bit little-endian integer</li> <li>s32be: signed 32-bit big-endian integer</li> <li>s32, s32ne: native-endian aliases for s32le or s32be</li> <li>s32re: reverse-endian alias for s32le or s32be</li> <li>s24le: signed 24-bit little-endian integer (note: ALSA calls this &quot;S24_3LE&quot;)</li> <li>s24be: signed 24-bit big-endian integer (note: ALSA calls this &quot;S24_3BE&quot;)</li> <li>s24, s24ne: native-endian aliases for s24le or s24be</li> <li>s24re: reverse-endian alias for s24le or s24be</li> <li>s24-32le: signed 24-bit little-endian integer, packed into a 32-bit integer so that the 8 most significant bits are ignored (note: ALSA calls this &quot;S24_LE&quot;)</li> <li>s24-32be: signed 24-bit big-endian integer, packed into a 32-bit integer so that the 8 most significant bits are ignored (note: ALSA calls this &quot;S24_BE&quot;)</li> <li>s24-32, s24-32ne: native-endian aliases for s24-32le or s24-32be</li> <li>s24-32re: reverse-endian alias for s24-32le or s24-32be</li>
</ul> <h3>Compressed audio formats</h3>
<p>Below is a list of all supported compressed formats. The code at the beginning of each line is used whenever a textual identifier for a format is needed (for example in configuration files or on the command line). The formats whose identifier ends with -iec61937 have to be wrapped in IEC 61937 frames, which makes the compressed audio behave more like normal PCM audio.</p>

<ul> <li>ac3-iec61937: Dolby Digital (DD / AC-3 / A/52)</li> <li>eac3-iec61937: Dolby Digital Plus (DD+ / E-AC-3)</li> <li>mpeg-iec61937: MPEG-1 or MPEG-2 Part 3 (not MPEG-2 AAC)</li> <li>dts-iec61937: DTS</li> <li>mpeg2-aac-iec61937: MPEG-2 AAC (supported since PulseAudio 4.0)</li> <li>truehd-iec61937: Dolby TrueHD (added in PulseAudio 13.0, but doesn't work yet in practice)</li> <li>dtshd-iec61937: DTS-HD Master Audio (added in PulseAudio 13.0, but doesn't work yet in practice)</li> <li>pcm: PCM (not a compressed format, but listed here, because pcm is one of the recognized encoding identifiers)</li> <li>any: (special identifier for indicating that any encoding can be used)</li>
</ul> <h3>rate</h3>
<p>The sample rate.</p>
 <h3>channels</h3>
<p>Number of audio channels.</p>
 <h3>channel_map</h3>
<p>A channel map. A list of comma-separated channel names. The currently defined channel names are: left, right, mono, center, front-left, front-right, front-center, rear-center, rear-left, rear-right, lfe, subwoofer, front-left-of-center, front-right-of-center, side-left, side-right, aux0, aux1 to aux15, top-center, top-front-left, top-front-right, top-front-center, top-rear-left, top-rear-right, top-rear-center</p>
 <h3>sink_properties, source_properties</h3>
<p>Set additional properties of the sink/source. For example, you can set the description directly when the module is loaded by setting this parameter.</p>

<pre>load-module module-alsa-sink sink_name=headphones sink_properties=device.description=Headphones</pre>

 <h2>BUILT-IN MODULES</h2>
<ul> <li><b>pipewire-pulse-module-alsa-sink(7)</b></li> <li><b>pipewire-pulse-module-alsa-source(7)</b></li> <li><b>pipewire-pulse-module-always-sink(7)</b></li> <li><b>pipewire-pulse-module-combine-sink(7)</b></li> <li><b>pipewire-pulse-module-device-manager(7)</b></li> <li><b>pipewire-pulse-module-device-restore(7)</b></li> <li><b>pipewire-pulse-module-echo-cancel(7)</b></li> <li><b>pipewire-pulse-module-jackdbus-detect(7)</b></li> <li><b>pipewire-pulse-module-ladspa-sink(7)</b></li> <li><b>pipewire-pulse-module-ladspa-source(7)</b></li> <li><b>pipewire-pulse-module-loopback(7)</b></li> <li><b>pipewire-pulse-module-native-protocol-tcp(7)</b></li> <li><b>pipewire-pulse-module-null-sink(7)</b></li> <li><b>pipewire-pulse-module-pipe-source(7)</b></li> <li><b>pipewire-pulse-module-pipe-sink(7)</b></li> <li><b>pipewire-pulse-module-raop-discover(7)</b></li> <li><b>pipewire-pulse-module-remap-sink(7)</b></li> <li><b>pipewire-pulse-module-remap-source(7)</b></li> <li><b>pipewire-pulse-module-roc-sink(7)</b></li> <li><b>pipewire-pulse-module-roc-sink-input(7)</b></li> <li><b>pipewire-pulse-module-roc-source(7)</b></li> <li><b>pipewire-pulse-module-rtp-recv(7)</b></li> <li><b>pipewire-pulse-module-rtp-send(7)</b></li> <li><b>pipewire-pulse-module-simple-protocol-tcp(7)</b></li> <li><b>pipewire-pulse-module-stream-restore(7)</b></li> <li><b>pipewire-pulse-module-switch-on-connect(7)</b></li> <li><b>pipewire-pulse-module-tunnel-sink(7)</b></li> <li><b>pipewire-pulse-module-tunnel-source(7)</b></li> <li><b>pipewire-pulse-module-virtual-sink(7)</b></li> <li><b>pipewire-pulse-module-virtual-source(7)</b></li> <li><b>pipewire-pulse-module-x11-bell(7)</b></li> <li><b>pipewire-pulse-module-zeroconf-discover(7)</b></li> <li><b>pipewire-pulse-module-zeroconf-publish(7)</b></li> <li><b>pipewire-pulse-module-gsettings(7)</b></li>
</ul> <h2>AUTHORS</h2>
<p>The PipeWire Developers &lt;https://gitlab.freedesktop.org/pipewire/pipewire/issues&gt;; PipeWire is available from &lt;https://pipewire.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b>pipewire-pulse(1)</b></p>
