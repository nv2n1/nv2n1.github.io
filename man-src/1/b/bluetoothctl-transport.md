---
title: "bluetoothctl-transport(1)"
name: "bluetoothctl-transport"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-transport/"
description: "bluetoothctl-transport – Media Transport Submenu"
---

<p>bluetoothctl-transport - Media Transport Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [transport.commands]</p><p>This submenu manages media transports for audio streaming using the org.bluez.MediaTransport(5) interface.</p><h2>Media Transport Commands</h2> <h3>list</h3>
<p>List available transports.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list</b></dd> 
<dt><b>Example Display all available media transports (A2DP, LE Audio, etc.)</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd>
</dl><h3>show</h3>
<p>Show transport information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [transport]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaTransport(5)</b> properties</dd> 
<dt><b>[transport]</b></dt> 
<dd>Specific transport object path (optional, shows current if omitted)</dd> 
<dt><b>Example Show information for currently selected transport</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show transport information</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Show Broadcast Isochronous Stream transport</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_11_22_33_44_55_66/bis1</b></pre>  </dd>
</dl><h3>acquire</h3>
<p>Acquire transport.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; acquire &lt;transport&gt; [transport1...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaTransport(5)</b> method <b>Acquire</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path to acquire for audio streaming</dd> 
<dt><b>[transport1...]</b></dt> 
<dd>Additional transport paths for multi-stream acquisition (optional)</dd> 
<dt><b>Example Acquire transport</b></dt> 
<dd> <pre><b>&gt; acquire /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Acquire multiple transports</b></dt> 
<dd> <pre><b>&gt; acquire /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 /org/bluez/hci0/dev_00_11_22_33_44_55/fd1</b></pre>  </dd>
</dl><p>Note:</p>
<p>If running the setup with an audio server that has LE Audio support (such as PipeWire) it will automatically acquire transports according to the configured roles.</p> <h3>select</h3>
<p>Select transport. For transports created on a Broadcast Sink device only. This moves the transport to the &quot;broadcasting&quot; state, pending acquire.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; select &lt;transport&gt; [transport1...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaTransport(5)</b> method <b>Select</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Broadcast sink transport path to move to broadcasting state</dd> 
<dt><b>[transport1...]</b></dt> 
<dd>Additional transport paths for multi-stream selection (optional)</dd> 
<dt><b>Example Select single Broadcast Isochronous Stream</b></dt> 
<dd> <pre><b>&gt; select /org/bluez/hci0/dev_00_11_22_33_44_55/bis1</b></pre>  </dd> 
<dt><b>Example Select stereo broadcast streams</b></dt> 
<dd> <pre><b>&gt; select /org/bluez/hci0/dev_00_11_22_33_44_55/bis1 /org/bluez/hci0/dev_00_11_22_33_44_55/bis2</b></pre>  </dd>
</dl><p>Note:</p>
<p>If the select command receives a list of transports, they will first be linked using the &quot;Links&quot; MediaTransport property. They will then be selected one by one, by calling the &quot;Select&quot; MediaTransport method. After the first transport is acquired, the Broadcast Sink will create fds for the associated stream and all its links. Each link can then be acquired one by one, setting the fd for the transport and starting to receive audio.</p>
<p>The select command does not require a local endpoint to be registered beforehand. This is because if the setup runs with an audio server that has LE Audio support (such as PipeWire), the audio server is the one to register endpoints and the transports are created as a result. Once a transport is selected, the audio server will automatically acquire.</p> <h3>unselect</h3>
<p>Unselect transport. For transports created on a Broadcast Sink device only. This moves the transport to the &quot;idle&quot; state, pending release by the audio server. If the transport was acquired by bluetoothctl it can be released straight away, without having to be unselected.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unselect &lt;transport&gt; [transport1...]</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Broadcast sink transport path to move to idle state</dd> 
<dt><b>[transport1...]</b></dt> 
<dd>Additional transport paths for multi-stream unselection (optional)</dd> 
<dt><b>Example Unselect broadcast stream transport</b></dt> 
<dd> <pre><b>&gt; unselect /org/bluez/hci0/dev_00_11_22_33_44_55/bis1</b></pre>  </dd> 
<dt><b>Example Unselect multiple broadcast streams</b></dt> 
<dd> <pre><b>&gt; unselect /org/bluez/hci0/dev_00_11_22_33_44_55/bis1 /org/bluez/hci0/dev_00_11_22_33_44_55/bis2</b></pre>  </dd>
</dl><p>Note: If running the setup with an audio server that has LE Audio support (such as PipeWire), it will prompt it to automatically release the transport.</p> <h3>release</h3>
<p>Release transport.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; release &lt;transport&gt; [transport1...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaTransport(5)</b> method <b>Release</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path to release from audio streaming</dd> 
<dt><b>[transport1...]</b></dt> 
<dd>Additional transport paths for multi-stream release (optional)</dd> 
<dt><b>Example Release transport</b></dt> 
<dd> <pre><b>&gt; release /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Release multiple transports</b></dt> 
<dd> <pre><b>&gt; release /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 /org/bluez/hci0/dev_00_11_22_33_44_55/fd1</b></pre>  </dd>
</dl><p>Note:</p>
<p>Transports acquired by an audio server, can only be released by said audio server.</p> <h3>send</h3>
<p>Send contents of a file.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; send &lt;transport&gt; &lt;filename&gt; [transport1...]</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path to send audio data through</dd> 
<dt><b>&lt;filename&gt;</b></dt> 
<dd>Path to audio file to transmit (supports WAV, MP3, PCM formats)</dd> 
<dt><b>[transport1...]</b></dt> 
<dd>Additional transport paths for multi-stream sending (optional)</dd> 
<dt><b>Example Send encoded audio file via transport</b></dt> 
<dd> <pre><b>&gt; send /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 /home/user/music.&lt;format&gt;</b></pre>  </dd> 
<dt><b>Example Send to multiple transports simultaneously</b></dt> 
<dd> <pre><b>&gt; send /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 /home/user/stereo-left.&lt;format&gt; /org/bluez/hci0/dev_00_11_22_33_44_55/fd1 /home/user/stereo-rigth.&lt;format&gt;</b></pre>  </dd>
</dl><h3>receive</h3>
<p>Get/Set file to receive.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; receive &lt;transport&gt; [filename]</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path to receive audio data from</dd> 
<dt><b>[filename]</b></dt> 
<dd>Path to save received audio data (optional, shows current if omitted)</dd> 
<dt><b>Example Show current receive file for transport</b></dt> 
<dd> <pre><b>&gt; receive /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Set file to receive audio data</b></dt> 
<dd> <pre><b>&gt; receive /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 /tmp/recorded_audio.wav</b></pre>  </dd> 
<dt><b>Example Set file for broadcast audio capture (note quotes)</b></dt> 
<dd> <pre><b>&gt; receive /org/bluez/hci0/dev_11_22_33_44_55_66/bis1 &quot;/home/user/My Recordings/broadcast.wav&quot;</b></pre>  </dd>
</dl><h3>volume</h3>
<p>Get/Set transport volume.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; volume &lt;transport&gt; [value]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaTransport(5)</b> property <b>Volume</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path to control volume for</dd> 
<dt><b>[value]</b></dt> 
<dd>Volume level (0-127, optional, shows current if omitted)</dd> 
<dt><b>Example Show current volume level</b></dt> 
<dd> <pre><b>&gt; volume /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Set volume to 100</b></dt> 
<dd> <pre><b>&gt; volume /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 100</b></pre>  </dd>
</dl><h3>metadata</h3>
<p>Get/Set Transport Metadata.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; metadata &lt;transport&gt; [value...]</b></dd> 
<dt><b>&lt;transport&gt;</b></dt> 
<dd>Media transport object path</dd> 
<dt><b>[value...]</b></dt> 
<dd>Metadata value as hex string (optional, shows current if omitted)</dd> 
<dt><b>Example Show current metadata for transport</b></dt> 
<dd> <pre><b>&gt; metadata /org/bluez/hci0/dev_00_11_22_33_44_55/fd0</b></pre>  </dd> 
<dt><b>Example Set metadata value</b></dt> 
<dd> <pre><b>&gt; metadata /org/bluez/hci0/dev_00_11_22_33_44_55/fd0 0x03020100</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
