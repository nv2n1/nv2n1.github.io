---
title: "bluetoothctl-endpoint(1)"
name: "bluetoothctl-endpoint"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-endpoint/"
description: "bluetoothctl-endpoint – Endpoint Submenu"
---

<p>bluetoothctl-endpoint - Endpoint Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [endpoint.commands]</p><p>This submenu manages media endpoints for audio streaming using the org.bluez.MediaEndpoint(5) and org.bluez.Media(5) interfaces.</p><h2>Endpoint Commands</h2> <h3>list</h3>
<p>List available endpoints.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list [local]</b></dd> 
<dt><b>[local]</b></dt> 
<dd>Only show locally registered endpoints (optional, shows all if omitted)</dd> 
<dt><b>Example List all available endpoints (local and remote)</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd> 
<dt><b>Example List only locally registered endpoints</b></dt> 
<dd> <pre><b>&gt; list local</b></pre>  </dd>
</dl><h3>show</h3>
<p>Endpoint information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [endpoint]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaEndpoint(5)</b> properties</dd> 
<dt><b>[endpoint]</b></dt> 
<dd>Path to specific endpoint to display (optional, shows current selection if omitted)</dd> 
<dt><b>Example Show information for currently selected endpoint</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show local endpoint information</b></dt> 
<dd> <pre><b>&gt; show /local/endpoint/ep0</b></pre>  </dd> 
<dt><b>Example Show remote endpoint information</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/dev_00_11_22_33_44_55/ep1</b></pre>  </dd> 
<dt><b>Example Show another local endpoint</b></dt> 
<dd> <pre><b>&gt; show /local/endpoint/ep1</b></pre>  </dd>
</dl><h3>register</h3>
<p>Register Endpoint.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register &lt;UUID&gt; &lt;codec[:company]&gt; [capabilities...]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Media(5)</b> method <b>RegisterEndpoint</b></dd> 
<dt><b>&lt;UUID&gt;</b></dt> 
<dd>Bluetooth service UUID for the endpoint type (required)</dd> 
<dt><b>&lt;codec[:company]&gt;</b></dt> 
<dd>Codec ID in hex format, optionally with company ID (required)</dd> 
<dt><b>[capabilities...]</b></dt> 
<dd>Optional codec-specific capability data in hex format</dd> 
<dt><b>Example LC3 BAP source</b></dt> 
<dd> <pre><b>&gt;endpoint.register 00002bcb-0000-1000-8000-00805f9b34fb 0x06</b>
<b>&gt;Auto Accept (yes/no):</b> y
<b>&gt;Max Transports (auto/value):</b> a
<b>&gt;Locations:</b> a
<b>&gt;Supported Context (value):</b> 3
<b>&gt;Context (value):</b> 3
<b>&gt;CIG (auto/value):</b> a
<b>&gt;CIS (auto/value):</b> a</pre>  </dd> 
<dt><b>Example LC3 BAP sink with extra capabilities</b></dt> 
<dd> <pre><b>&gt;endpoint.register 00002bc9-0000-1000-8000-00805f9b34fb 0x06 &quot;0x03 0xe5 0x03 0x00 0x02 0xe6 0x07&quot;</b>
<b>&gt;Enter Metadata (value/no):</b> n
<b>&gt;Auto Accept (yes/no):</b> y
<b>&gt;Max Transports (auto/value):</b> a
<b>&gt;Locations:</b> a
<b>&gt;Supported Context (value):</b> 3
<b>&gt;Context (value):</b> 3
<b>&gt;CIG (auto/value):</b> a
<b>&gt;CIS (auto/value):</b> a</pre>  </dd> 
<dt><b>Example LC3 BAP Broadcast source</b></dt> 
<dd> <pre><b>&gt;endpoint.register 00001852-0000-1000-8000-00805f9b34fb 0x06</b>
<b>&gt;Auto Accept (yes/no):</b> y
<b>&gt;Max Transports (auto/value):</b> a
<b>&gt;Locations:</b> 3
<b>&gt;Supported Context (value):</b> 1</pre>  </dd> 
<dt><b>Example LC3 BAP Broadcast sink</b></dt> 
<dd> <pre><b>&gt;endpoint.register 00001851-0000-1000-8000-00805f9b34fb 0x06</b>
<b>&gt;Auto Accept (yes/no):</b> y
<b>&gt;Max Transports (auto/value):</b> a
<b>&gt;Locations:</b> 3
<b>&gt;Supported Context (value):</b> 1</pre>  </dd>
</dl><p>Note:</p>
<p>If running the setup with an audio server that has LE Audio support (such as PipeWire) it will automatically register endpoints according to the configured roles. For more details about configuring a Broadcast Source with PipeWire check: &lt;https://gitlab.freedesktop.org/pipewire/pipewire/-/blob/master/doc/dox/config/pipewire-props.7.md&gt;</p> <h3>unregister</h3>
<p>Unregister Endpoint.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister &lt;UUID/object&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.Media(5)</b> method <b>UnregisterEndpoint</b></dd> 
<dt><b>&lt;UUID/object&gt;</b></dt> 
<dd>Either the service UUID or the object path of the endpoint to unregister</dd> 
<dt><b>Example Unregister LC3 source endpoint by UUID</b></dt> 
<dd> <pre><b>&gt; unregister 00002bcb-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Unregister LC3 sink endpoint by UUID</b></dt> 
<dd> <pre><b>&gt; unregister 00002bc9-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Unregister broadcast source endpoint by UUID</b></dt> 
<dd> <pre><b>&gt; unregister 00001852-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Unregister broadcast sink endpoint by UUID</b></dt> 
<dd> <pre><b>&gt; unregister 00001851-0000-1000-8000-00805f9b34fb</b></pre>  </dd> 
<dt><b>Example Unregister endpoint by object path</b></dt> 
<dd> <pre><b>&gt; unregister /local/endpoint/ep0</b></pre>  </dd> 
<dt><b>Example Unregister another endpoint by object path</b></dt> 
<dd> <pre><b>&gt; unregister /local/endpoint/ep1</b></pre>  </dd> 
<dt><b>Example Unregister source endpoint by path</b></dt> 
<dd> <pre><b>&gt; unregister /local/endpoint/source0</b></pre>  </dd> 
<dt><b>Example Unregister sink endpoint by path</b></dt> 
<dd> <pre><b>&gt; unregister /local/endpoint/sink0</b></pre>  </dd>
</dl><p>Note:</p>
<p>If the endpoint was registered by an audio server, it can't be unregistered from bluetoothctl. This must be done by the audio server as well.</p> <h3>config</h3>
<p>Configure Endpoint.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; config &lt;endpoint&gt; &lt;local endpoint&gt; [preset]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaEndpoint(5)</b> method <b>SetConfiguration</b></dd> 
<dt><b>&lt;endpoint&gt;</b></dt> 
<dd>Path to the remote endpoint to configure</dd> 
<dt><b>&lt;local endpoint&gt;</b></dt> 
<dd>Path to the local endpoint to use for the configuration</dd> 
<dt><b>[preset]</b></dt> 
<dd>Audio quality preset name (optional, auto-detected if omitted)</dd> 
<dt><b>Example Configure remote endpoint with local endpoint (auto preset)</b></dt> 
<dd> <pre><b>&gt; config /org/bluez/hci0/dev_00_11_22_33_44_55/ep0 /local/endpoint/ep0</b></pre>  </dd> 
<dt><b>Example Configure LE Audio Unicast with BAP setting 32_1_1</b></dt> 
<dd> <pre><b>&gt; config /org/bluez/hci0/dev_00_11_22_33_44_55/ep0 /local/endpoint/ep0 32_1_1</b></pre>  </dd> 
<dt><b>Example Configure LE Audio Broadcast Source</b></dt> 
<dd> <pre><b>&gt; config /org/bluez/hci0/dev_00_11_22_33_44_55/bis0 /local/endpoint/broadcast0</b></pre>  </dd>
</dl><p>Note:</p>
<p>If the endpoint was registered by an audio server, it can't be configured from bluetoothctl. This must be done by the audio server as well.</p> <h3>presets</h3>
<p>List available presets.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; presets &lt;endpoint&gt;/&lt;UUID&gt; [codec[:company]] [preset] [codec config] [metadata]</b></dd> 
<dt><b>&lt;endpoint&gt;/&lt;UUID&gt;</b></dt> 
<dd>Either endpoint path or service UUID to work with presets</dd> 
<dt><b>[codec[:company]]</b></dt> 
<dd>Codec ID with optional company identifier</dd> 
<dt><b>[preset]</b></dt> 
<dd>Preset name to display details or create custom preset</dd> 
<dt><b>[codec config]</b></dt> 
<dd>Custom codec configuration data in hex format</dd> 
<dt><b>[metadata]</b></dt> 
<dd>Additional metadata for the preset</dd> 
<dt><b>Example using endpoint</b></dt> 
<dd> <pre><b>&gt;presets /local/endpoint/ep0 32_1_1</b>
<b>&gt;presets /local/endpoint/ep0</b>
Preset 32_1_1
Configuration.**&gt;0: len 0x02 type 0x01
Configuration.Sampling Frequency: 32 Khz (0x06)
Configuration.**&gt;1: len 0x02 type 0x02
Configuration.Frame Duration: 7.5 ms (0x00)
Configuration.**&gt;2: len 0x03 type 0x04
Configuration.Frame Length: 60 (0x003c)</pre>  </dd> 
<dt><b>Example List all available presets for local endpoint</b></dt> 
<dd> <pre><b>&gt;presets /local/endpoint/ep0</b></pre>  </dd> 
<dt><b>Example List all presets for another endpoint</b></dt> 
<dd> <pre><b>&gt;presets /local/endpoint/ep1</b></pre>  </dd> 
<dt><b>Example using UUID</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 32_1_1</b>
<b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06</b>
...
<b>*32_1_1</b></pre>  </dd> 
<dt><b>Example List all LC3 sink presets</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06</b></pre>  </dd> 
<dt><b>Example List all LC3 source presets</b></dt> 
<dd> <pre><b>&gt;presets 00002bcb-0000-1000-8000-00805f9b34fb 0x06</b></pre>  </dd> 
<dt><b>Example List all broadcast source presets</b></dt> 
<dd> <pre><b>&gt;presets 00001852-0000-1000-8000-00805f9b34fb 0x06</b></pre>  </dd> 
<dt><b>Example List all broadcast sink presets</b></dt> 
<dd> <pre><b>&gt;presets 00001851-0000-1000-8000-00805f9b34fb 0x06</b></pre>  </dd> 
<dt><b>Example Show details for 48kHz stereo preset</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 48_2_1</b></pre>  </dd> 
<dt><b>Example Show details for 24kHz mono high-quality preset</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 24_1_2</b></pre>  </dd> 
<dt><b>Example Show details for 16kHz mono preset</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 16_1_1</b></pre>  </dd> 
<dt><b>Example setting up LC3 custom preset</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 custom</b>
<b>&gt;[Codec] Enter frequency (Khz):</b> 48
<b>&gt;[Codec] Enter frame duration (ms):</b> 10
<b>&gt;[Codec] Enter channel allocation:</b> 3
<b>&gt;[Codec] Enter frame length:</b> 100
<b>&gt;[QoS] Enter Target Latency (Low, Balance, High):</b> Low
<b>&gt;[QoS] Enter SDU Interval (us):</b> 1000
<b>&gt;[QoS] Enter Framing (Unframed, Framed):</b> Unframed
<b>&gt;[QoS] Enter PHY (1M, 2M):</b> 2M
<b>&gt;[QoS] Enter Max SDU:</b> 200
<b>&gt;[QoS] Enter RTN:</b> 3
<b>&gt;[QoS] Enter Max Transport Latency (ms):</b> 10
<b>&gt;[QoS] Enter Presentation Delay (us):</b> 20000
<b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06</b>
...
<b>*custom</b></pre>  </dd> 
<dt><b>Example setting up LC3 custom preset with extra configuration</b></dt> 
<dd> <pre><b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06 custom &quot;0x03 0xe8 0x00 0x00 0x02 0xe9 0x00&quot;</b>
<b>&gt;[Codec] Enter frequency (Khz):</b> 48
<b>&gt;[Codec] Enter frame duration (ms):</b> 10
<b>&gt;[Codec] Enter channel allocation:</b> 3
<b>&gt;[Codec] Enter frame length:</b> 100
<b>&gt;[QoS] Enter Target Latency (Low, Balance, High):</b> Low
<b>&gt;[QoS] Enter SDU Interval (us):</b> 1000
<b>&gt;[QoS] Enter Framing (Unframed, Framed):</b> Unframed
<b>&gt;[QoS] Enter PHY (1M, 2M):</b> 2M
<b>&gt;[QoS] Enter Max SDU:</b> 200
<b>&gt;[QoS] Enter RTN:</b> 3
<b>&gt;[QoS] Enter Max Transport Latency (ms):</b> 10
<b>&gt;[QoS] Enter Presentation Delay (us):</b> 20000
<b>&gt;presets 00002bc9-0000-1000-8000-00805f9b34fb 0x06</b>
...
<b>*custom</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
