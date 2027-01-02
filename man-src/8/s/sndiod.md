---
title: "sndiod(8)"
name: "sndiod"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sndiod/"
description: "sndiod – audio/MIDI server"
---

<p><code>sndiod</code> – audio/MIDI server</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>sndiod</code></td> <td>[<code>-d</code>] [<code>-a</code> <var>flag</var>] [<code>-b</code> <var>nframes</var>] [<code>-C</code> <var>min</var>:<var>max</var>] [<code>-c</code> <var>min</var>:<var>max</var>] [<code>-e</code> <var>enc</var>] [<code>-F</code> <var>device</var>] [<code>-f</code> <var>device</var>] [<code>-j</code> <var>flag</var>] [<code>-L</code> <var>addr</var>] [<code>-m</code> <var>mode</var>] [<code>-Q</code> <var>port</var>] [<code>-q</code> <var>port</var>] [<code>-r</code> <var>rate</var>] [<code>-s</code> <var>name</var>] [<code>-t</code> <var>mode</var>] [<code>-U</code> <var>unit</var>] [<code>-v</code> <var>volume</var>] [<code>-w</code> <var>flag</var>] [<code>-z</code> <var>nframes</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>sndiod</code> daemon is an intermediate layer between audio or MIDI programs and the hardware. It performs the necessary audio processing to allow any program to work on any supported hardware. By default, <code>sndiod</code> accepts connections from programs running on the same system only; it initializes only when programs are using its services, allowing <code>sndiod</code> to consume a negligible amount of system resources the rest of the time. Systems with no audio hardware can use <code>sndiod</code> to keep hot-pluggable devices usable by default at virtually no cost.</p>
<p><code>sndiod</code> operates as follows: it exposes at least one <i>sub-device</i> that any number of audio programs can connect to and use as if it was audio hardware. During playback, <code>sndiod</code> receives audio data concurrently from all programs, mixes it and sends the result to the hardware device. Similarly, during recording it duplicates audio data recorded from the device and sends it to all programs. Since audio data flows through the <code>sndiod</code> process, it has the opportunity to process audio data on the fly:</p>

<ul> <li>Change the sound encoding to overcome incompatibilities between software and hardware.</li> <li>Route the sound from one channel to another, join stereo or split mono.</li> <li>Control the per-application playback volume as well as the master volume.</li> <li>Monitor the sound being played, allowing one program to record what other programs play.</li>
</ul>
<p>Processing is configured on a per sub-device basis, meaning that the sound of all programs connected to the same sub-device will be processed according to the same configuration. Multiple sub-devices can be defined, allowing multiple configurations to coexist. The user selects the configuration a given program will use by selecting the sub-device the program uses.</p>
<p><code>sndiod</code> exposes MIDI thru boxes (hubs), allowing programs to send MIDI messages to each other or to hardware MIDI ports in a uniform way.</p>
<p>Finally, <code>sndiod</code> exposes a control MIDI port usable for:</p>

<ul> <li>Volume control.</li> <li>Common clock source for audio and MIDI programs.</li> <li>Start, stop and relocate groups of audio programs.</li>
</ul>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>flag</var></dt> 
<dd>Control whether <code>sndiod</code> opens the audio device or the MIDI port only when needed or keeps it open all the time. If the flag is <var>on</var> then the audio device or MIDI port is kept open all the time, ensuring no other program can steal it. If the flag is <var>off</var>, then it's automatically closed, allowing other programs to have direct access to the audio device, or the device to be disconnected. The default is <var>off</var>.</dd> 
<dt><code>-b</code> <var>nframes</var></dt> 
<dd>The buffer size of the audio device in frames. A frame consists of one sample for each channel in the stream. This is the number of frames that will be buffered before being played and thus controls the playback latency. The default is 7680 or twice the block size (<code>-z</code>), if the block size is set.</dd> 
<dt><code>-C</code> <var>min</var>:<var>max</var>, <code>-c</code> <var>min</var>:<var>max</var></dt> 
<dd>The range of channel numbers for recording and playback directions, respectively any client is allowed to use. This is a subset of the audio device channels. The default is 0:1, i.e. stereo.</dd> 
<dt><code>-d</code></dt> 
<dd>Enable debugging to standard error, and do not disassociate from the controlling terminal. Can be specified multiple times to further increase log verbosity.</dd> 
<dt><code>-e</code> <var>enc</var></dt> 
<dd>Attempt to configure the device to use this encoding. The default is <var>s16</var>. Encoding names use the following scheme: signedness (<var>s</var> or <var>u</var>) followed by the precision in bits, the byte-order (<var>le</var> or <var>be</var>), the number of bytes per sample, and the alignment (<var>msb</var> or <var>lsb</var>). Only the signedness and the precision are mandatory. Examples: <var>u8</var>, <var>s16le</var>, <var>s24le3</var>, <var>s24le4lsb</var>.</dd> 
<dt><code>-F</code> <var>device</var></dt> 
<dd>Same as <code>-f</code> except that if the device is disconnected, the one given with the previous <code>-f</code> or <code>-F</code> option will be used.</dd> 
<dt><code>-f</code> <var>device</var></dt> 
<dd>Add this sndio(7) audio device to devices used for playing and/or recording. Preceding per-device options (<code>-aberwz</code>) apply to this device. Sub-devices (<code>-s</code>) that are applied after will be attached to this device. Device mode and parameters are determined from sub-devices attached to it. If no <code>-f</code> option is used, <code>sndiod</code> will use rsnd/0, rsnd/1, ..., rsnd/3.</dd> 
<dt><code>-j</code> <var>flag</var></dt> 
<dd>Control whether program channels are joined or expanded if the number of channels requested by a program is not equal to the device number of channels. If the flag is <var>off</var> then client channels are routed to the corresponding device channel, possibly discarding channels not present in the device. If the flag is <var>on</var>, then a single client channel may be sent on multiple device channels, or multiple client channels may be sent to a single device channel. For instance, this feature could be used for mono to stereo conversions. The default is <var>on</var>.</dd> 
<dt><code>-L</code> <var>addr</var></dt> 
<dd>Specify a local network address <code>sndiod</code> should listen on; <code>sndiod</code> will listen on TCP port 11025+n, where n is the unit number specified with <code>-U</code>. Without this option, <code>sndiod</code> listens on the UNIX-domain socket only, and is not reachable from any network. If the option argument is ‘-’ then <code>sndiod</code> will accept connections from any address. As the communication is not secure, this option is only suitable for local networks where all hosts and users are trusted.</dd> 
<dt><code>-m</code> <var>mode</var></dt> 
<dd>Set the sub-device mode. Valid modes are <var>play</var>, <var>rec</var>, and <var>mon</var>, corresponding to playback, recording and monitoring. A monitoring stream is a fake recording stream corresponding to the mix of all playback streams. Multiple modes can be specified, separated by commas, but the same sub-device cannot be used for both recording and monitoring. The default is <var>play</var>,<var>rec</var> (i.e. full-duplex).</dd> 
<dt><code>-Q</code> <var>port</var></dt> 
<dd>Specify an alternate MIDI port to use. If it doesn't work, the one given with the last <code>-Q</code> or <code>-q</code> options will be used. For instance, this allows a USB MIDI controller to be replaced without the need to restart programs using it.</dd> 
<dt><code>-q</code> <var>port</var></dt> 
<dd>Expose the given MIDI port. This allows multiple programs to share the port. If no <code>-q</code> option is used, <code>sndiod</code> will use rmidi/0, rmidi/1, ..., rmidi/7.</dd> 
<dt><code>-r</code> <var>rate</var></dt> 
<dd>Attempt to force the device to use this sample rate in Hertz. The default is 48000.</dd> 
<dt><code>-s</code> <var>name</var></dt> 
<dd>Add <var>name</var> to the list of sub-devices to expose. This allows clients to use <code>sndiod</code> instead of the physical audio device for audio input and output in order to share the physical device with other clients. Defining multiple sub-devices allows splitting a physical audio device into sub-devices having different properties (e.g. channel ranges). The given <var>name</var> corresponds to the “option” part of the sndio(7) device name string.</dd> 
<dt><code>-t</code> <var>mode</var></dt> 
<dd>Select the way clients are controlled by MIDI Machine Control (MMC) messages received by <code>sndiod</code>. If the mode is <var>off</var> (the default), then programs are not affected by MMC messages. If the mode is <var>slave</var>, then programs are started synchronously by MMC start messages; additionally, the server clock is exposed as MIDI Time Code (MTC) messages allowing MTC-capable software or hardware to be synchronized to audio programs.</dd> 
<dt><code>-U</code> <var>unit</var></dt> 
<dd>Unit number. Each <code>sndiod</code> server instance has a unique unit number, used in sndio(7) device names. The default is 0.</dd> 
<dt><code>-v</code> <var>volume</var></dt> 
<dd>Software volume attenuation of playback. The value must be between 1 and 127, corresponding to -42dB and -0dB attenuation in 1/3dB steps. Clients inherit this parameter. Reducing the volume in advance allows a client's volume to stay independent from the number of clients as long as their number is small enough. 18 volume units (i.e. -6dB attenuation) allows the number of playback programs to be doubled. The default is 127.</dd> 
<dt><code>-w</code> <var>flag</var></dt> 
<dd>Control <code>sndiod</code> behaviour when the maximum volume of the hardware is reached and a new program starts playing. This happens only when volumes are not properly set using the <code>-v</code> option. If the flag is <var>on</var>, then the master volume is automatically adjusted to avoid clipping. The default is <var>off</var>.</dd> 
<dt><code>-z</code> <var>nframes</var></dt> 
<dd>The audio device block size in frames. This is the number of frames between audio clock ticks, i.e. the clock resolution. If a sub-device is created with the <code>-t</code> option, and MTC is used for synchronization, the clock resolution must be 96, 100 or 120 ticks per second for maximum accuracy. For instance, 100 ticks per second at 48000Hz corresponds to a 480 frame block size. The default is 480 or half of the buffer size (<code>-b</code>), if the buffer size is set.</dd>
</dl>
<p>On the command line, per-device parameters (<code>-aberwz</code>) must precede the device definition (<code>-f</code>), and per-sub-device parameters (<code>-Ccjmtvx</code>) must precede the sub-device definition (<code>-s</code>). Sub-device definitions (<code>-s</code>) must follow the definition of the device (<code>-f</code>) to which they are attached.</p>
<p>If no audio devices (<code>-f</code>) are specified, settings are applied as if the default device is specified. If no sub-devices (<code>-s</code>) are specified for a device, a default sub-device is created attached to it. If a device (<code>-f</code>) is defined twice, both definitions are merged: parameters of the first one are used but sub-devices (<code>-s</code>) of both definitions are created. The default sndio(7) device used by <code>sndiod</code> is rsnd/0, and the default sub-device exposed by <code>sndiod</code> is snd/default.</p>
<p>If <code>sndiod</code> is sent <code>SIGINT</code> or <code>SIGTERM</code>, it terminates. If <code>sndiod</code> is sent <code>SIGHUP</code>, it reopens all audio devices and MIDI ports.</p>
<p>By default, when the program cannot accept recorded data fast enough or cannot provide data to play fast enough, the program is paused, i.e. samples that cannot be written are discarded and samples that cannot be read are replaced by silence. If a sub-device is created with the <code>-t</code> option, then recorded samples are discarded, but the same amount of silence will be written once the program is unblocked, in order to reach the right position in time. Similarly silence is played, but the same amount of samples will be discarded once the program is unblocked. This ensures proper synchronization between programs.</p> <h2>MIDI CONTROL</h2>
<p><code>sndiod</code> creates a MIDI port with the same name as the exposed audio sub-device to which MIDI programs can connect. <code>sndiod</code> exposes the audio device clock and allows audio device properties to be controlled through MIDI.</p>
<p>A MIDI channel is assigned to each stream, and the volume is changed using the standard volume controller (number 7). Similarly, when the audio client changes its volume, the same MIDI controller message is sent out; it can be used for instance for monitoring or as feedback for motorized faders.</p>
<p>The master volume can be changed using the standard master volume system exclusive message.</p>
<p>Streams created with the <code>-t</code> option are controlled by the following MMC messages:</p> <dl> 
<dt>relocate</dt> 
<dd>This message is ignored by audio <code>sndiod</code> clients, but the given time position is sent to MIDI ports as an MTC “full frame” message forcing all MTC-slaves to relocate to the given position (see below).</dd> 
<dt>start</dt> 
<dd>Put all streams in starting mode. In this mode, <code>sndiod</code> waits for all streams to become ready to start, and then starts them synchronously. Once started, new streams can be created (<code>sndiod</code>) but they will be blocked until the next stop-to-start transition.</dd> 
<dt>stop</dt> 
<dd>Put all streams in stopped mode (the default). In this mode, any stream attempting to start playback or recording is paused. Client streams that are already started are not affected until they stop and try to start again.</dd>
</dl> <p>Streams created with the <code>-t</code> option export the <code>sndiod</code> device clock using MTC, allowing non-audio software or hardware to be synchronized to the audio stream. Maximum accuracy is achieved when the number of blocks per second is equal to one of the standard MTC clock rates (96, 100 and 120Hz). The following sample rates (<code>-r</code>) and block sizes (<code>-z</code>) are recommended:</p>

<ul> <li>44100Hz, 441 frames (MTC rate is 100Hz)</li> <li>48000Hz, 400 frames (MTC rate is 120Hz)</li> <li>48000Hz, 480 frames (MTC rate is 100Hz)</li> <li>48000Hz, 500 frames (MTC rate is 96Hz)</li>
</ul>
<p>For instance, the following command will create two devices: the default <var>snd/default</var> and a MIDI-controlled <var>snd/mmc</var>:</p> <pre>$ sndiod -r 48000 -z 400 -s default -t slave -s mmc</pre> <p>Streams connected to <var>snd/default</var> behave normally, while streams connected to <var>snd/mmc</var> wait for the MMC start signal and start synchronously. Regardless of which device a stream is connected to, its playback volume knob is exposed.</p> <h2>HOT PLUGGING</h2>
<p>If devices specified with <code>-F</code> are unavailable when needed or unplugged at runtime, <code>sndiod</code> will attempt to seamlessly fall back to the last device specified.</p>
<p><code>sndiod</code> will not automatically switch to specified device that is plugged at runtime. Instead, sndioctl(1) must be used to change the <var>server.device</var> control.</p>
<p>For instance, specifying a USB device with <code>-F</code> following a PCI device with <code>-f</code> allows <code>sndiod</code> to use the USB one preferably when it's connected and to fall back to the PCI one when it's disconnected.</p> <h2>EXAMPLES</h2>
<p>Start server using default parameters, creating an additional sub-device for output to channels 2:3 only (rear speakers on most cards), exposing the snd/default and snd/rear devices:</p> <pre>$ sndiod -s default -c 2:3 -s rear</pre> <p>Start server creating the default sub-device with low volume and an additional sub-device for high volume output, exposing the snd/default and snd/max devices:</p> <pre>$ sndiod -v 65 -s default -v 127 -s max</pre> <p>Start server configuring the audio device to use a 48kHz sample frequency, 240-frame block size, and 2-block buffers. The corresponding latency is 10ms, which is the time it takes the sound to propagate 3.5 meters.</p> <pre>$ sndiod -r 48000 -b 480 -z 240</pre> <h2>SEE ALSO</h2>
<p>sndio(7)</p> <h2>BUGS</h2>
<p>Resampling is low quality; down-sampling especially should be avoided when recording.</p>
<p>If <code>-a</code> <var>off</var> is used, <code>sndiod</code> creates sub-devices to expose first and then opens the audio hardware on demand. Technically, this allows <code>sndiod</code> to attempt to use one of the sub-devices it exposes as an audio device, creating a deadlock. There's nothing to prevent the user from shooting themselves in the foot by creating such a deadlock.</p>
