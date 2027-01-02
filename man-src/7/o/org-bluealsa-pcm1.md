---
title: "org.bluealsa.PCM1(7)"
name: "org-bluealsa-pcm1"
section: "7"
letter: "o"
url: "/docs/linux/man/7-org-bluealsa-pcm1/"
description: "org.bluealsa.PCM1 – Bluetooth Audio PCM D-Bus API"
---

<p>org.bluealsa.PCM1 - Bluetooth Audio PCM D-Bus API</p> <h2>SYNOPSIS</h2>
<dl> 
<dt><b>Service</b></dt> 
<dd>org.bluealsa[.unique ID]</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluealsa.PCM1</dd> 
<dt><b>Object path</b></dt> 
<dd>[variable prefix]/{hci0,...}/dev_XX_XX_XX_XX_XX_XX/[type]/[mode]</dd>
</dl><h2>DESCRIPTION</h2>
<p>This page describes the D-Bus PCM interface of the <b>bluealsa(8)</b> service. The PCM interface gives access to individual PCM objects created by this service.</p> <h3>Methods</h3> <dl> 
<dt><b>fd, fd Open()</b></dt> 
<dd>Open BlueALSA PCM stream. This method returns two file descriptors, respectively PCM stream PIPE and PCM controller SEQPACKET socket. <p>Controller socket commands: &quot;Drain&quot;, &quot;Drop&quot;, &quot;Pause&quot;, &quot;Resume&quot;</p> <p>Possible Errors:</p> </dd>
</dl> 
<pre>dbus.Error.InvalidArguments
dbus.Error.NotSupported
dbus.Error.Failed
</pre>
<dl> 
<dt><b>array{string, dict} GetCodecs()</b></dt> 
<dd>Return the array of additional PCM codecs. Client can switch to one of these codecs with the SelectCodec() D-Bus method call. <p>The dictionary may contain the following properties:</p> </dd>
</dl> <dl> 
<dt><b>array{byte} Capabilities</b></dt> 
<dd>A2DP codec capabilities blob.</dd> 
<dt><b>array{byte} SupportedChannels</b></dt> 
<dd>List of supported number of audio channels.</dd> 
<dt><b>array{uint32} SupportedSampling</b></dt> 
<dd>List of supported sampling frequency.</dd>
</dl>
<dl> 
<dt><b>void SelectCodec(string codec, dict props)</b></dt> 
<dd>Select PCM codec. This call shall be made before PCM stream opening for given transport type, otherwise the ongoing stream (or PCM counterpart: sink, source) will be terminated. <p>For A2DP codecs, client can override built-in logic for selecting codec configuration by providing the configuration blob via the &quot;Configuration&quot; property. Provided configuration must be valid for given codec in respect to BlueALSA and peer device capabilities. Otherwise, the call will fail. It is possible to override this validation by setting the &quot;NonConformant&quot; property to true.</p> <p>In case of codecs which support different number of audio channels or sampling frequencies, client can select the desired configuration by providing the &quot;Channels&quot; and &quot;Sampling&quot; properties respectively. These properties take precedence over the provided codec configuration.</p> <p>Possible Errors:</p> </dd>
</dl> 
<pre>dbus.Error.InvalidArguments
dbus.Error.NotSupported
dbus.Error.Failed
</pre>
<dl> 
<dt><b>void SetDelayAdjustment(string codec, int16 adjustment)</b></dt> 
<dd>Set an arbitrary adjustment (+/-) to the reported Delay in 1/10 of millisecond for a specific codec. This adjustment is applied to the Delay property when that codec is selected, and can be used to compensate for devices that do not report accurate Delay values. <p>Possible Errors:</p> </dd>
</dl> 
<pre>dbus.Error.InvalidArguments
</pre>
<dl> 
<dt><b>array{string, int16} GetDelayAdjustments()</b></dt> 
<dd>Return the array of currently set delay adjustments. Each entry of the array gives the name of a codec and the adjustment that the PCM will apply to the Delay property when that codec is selected.</dd>
</dl><h3>Properties</h3> <dl> 
<dt><b>object Device [readonly]</b></dt> 
<dd>BlueZ device object path.</dd> 
<dt><b>uint32 Sequence [readonly]</b></dt> 
<dd>This property indicates the sequence in which devices connected. The larger the value, the later the device was connected.</dd> 
<dt><b>string Transport [readonly]</b></dt> 
<dd>Underlying Bluetooth transport type. <p>Possible values:</p> </dd>
</dl> 
<pre>&quot;A2DP-sink&quot;
&quot;A2DP-source&quot;
&quot;HFP-AG&quot;
&quot;HFP-HF&quot;
&quot;HSP-AG&quot;
&quot;HSP-HS&quot;
</pre>
<dl> 
<dt><b>string Mode [readonly]</b></dt> 
<dd>PCM stream operation mode (direction). <p>Possible values:</p> </dd>
</dl> 
<pre>&quot;sink&quot;
&quot;source&quot;
</pre>
<dl> 
<dt><b>boolean Running [readonly]</b></dt> 
<dd>This property is true when the Bluetooth transport for this PCM is acquired and able to transfer audio samples.</dd> 
<dt><b>uint16 Format [readonly]</b></dt> 
<dd>Stream format identifier. The highest two bits of the 16-bit identifier determine the signedness and the endianness. Next 6 bits determine the physical width of a sample in bytes. The lowest 8 bits are used to store the actual sample bit-width. <p>Examples:</p> </dd>
</dl> 
<pre>0x4210 - unsigned 16-bit 2 bytes big-endian
0x8418 - signed 24-bit 4 bytes little-endian
</pre>
<dl> 
<dt><b>byte Channels [readonly]</b></dt> 
<dd>Number of audio channels.</dd> 
<dt><b>uint32 Sampling [readonly]</b></dt> 
<dd>Sampling frequency.</dd> 
<dt><b>string Codec [readonly]</b></dt> 
<dd>Bluetooth transport codec. This property is available only when transport codec is selected.</dd> 
<dt><b>array{byte} CodecConfiguration [readonly]</b></dt> 
<dd>Optional. Bluetooth transport codec configuration blob. This property is available only for transports which support codec configuration (e.g. A2DP).</dd> 
<dt><b>uint16 Delay [readonly]</b></dt> 
<dd>Approximate PCM delay in 1/10 of millisecond.</dd> 
<dt><b>int16 DelayAdjustment [readonly]</b></dt> 
<dd>An adjustment (+/-) included within the reported Delay in 1/10 of millisecond to compensate for devices that do not report accurate delay values.</dd> 
<dt><b>boolean SoftVolume [readwrite]</b></dt> 
<dd>This property determines whether BlueALSA will make volume control internally or will delegate this task to BlueALSA PCM client or connected Bluetooth device respectively for PCM sink or PCM source.</dd> 
<dt><b>uint16 Volume [readwrite]</b></dt> 
<dd>This property holds volume (loudness) value and mute information for channel 1 (left) and 2 (right). Data for channel 1 is stored in the upper byte, channel 2 is stored in the lower byte. The highest bit of both bytes determines whether channel is muted. <p>Possible values:</p> </dd>
</dl> 
<pre>A2DP: 0-127
SCO:  0-15
</pre>
<h2>COPYRIGHT</h2>
<p>Copyright (c) 2016-2023 Arkadiusz Bokowy.</p>
<p>The bluez-alsa project is licensed under the terms of the MIT license.</p> <h2>SEE ALSO</h2>
<p><b>bluealsa-cli(1)</b>, <b>bluealsa-plugins(5)</b>, <b>bluealsa(8)</b></p> <dl> 
<dt><b>Project web site</b></dt> 
<dd>&lt;https://github.com/arkq/bluez-alsa&gt;</dd>
</dl>
