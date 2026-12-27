---
title: "org.bluez.MediaAssistant(5)"
name: "org-bluez-mediaassistant"
section: "5"
letter: "o"
url: "/docs/linux/man/5-org-bluez-mediaassistant/"
description: "org.bluez.MediaAssistant – BlueZ D-Bus MediaAssistant API documentation"
---

<p>org.bluez.MediaAssistant - BlueZ D-Bus MediaAssistant API documentation</p> <h2>Interface</h2> <dl> 
<dt><b>Service</b></dt> 
<dd>org.bluez</dd> 
<dt><b>Interface</b></dt> 
<dd>org.bluez.MediaAssistant1</dd> 
<dt><b>Object path</b></dt> 
<dd>/org/bluez/{hci0,hci1,...}/dev_{BDADDR}/src_{BDADDR}/sid#/bis#</dd> 
<dt><b>Used by</b></dt> 
<dd><b>bluetoothctl-assistant(1)</b></dd>
</dl><h3>Methods</h3> <h3>void Push(dict properties)</h3>
<p>Send stream information to the remote device.</p>
<p>If the assistant is in the &quot;active&quot; state, this method uses BASS_Modify_Source to update the existing source on the remote device instead of adding a new one with BASS_Add_Source.</p> <dl> 
<dt><b>dict properties</b></dt> 

</dl><p>Indicate stream properties that will be sent to the peer.</p>
<p>Values:</p> <dl> 
<dt><b>array{byte} Metadata [ISO only]</b></dt> 
<dd>See Metadata property.</dd> 
<dt><b>dict QoS [ISO only]</b></dt> 
<dd>See QoS property.</dd> 
<dt><b>object Device [ISO only, State=local only]</b></dt> 
<dd>Push to a specific device. Device must be connected and with an active BASS session.</dd>
</dl>
<p>Examples:</p> <dl> 
<dt><b>bluetoothctl</b></dt> 
<dd>&gt; assistant.push &lt;assistant&gt;</dd>
</dl><h3>Properties</h3> <h3>string State [readonly]</h3>
<p>Indicates the state of the assistant object. Possible values are:</p> <dl> 
<dt><b>&quot;idle&quot;</b></dt> 
<dd>assistant object was created for the stream</dd> 
<dt><b>&quot;pending&quot;</b></dt> 
<dd>assistant object was pushed (stream information was sent to the peer)</dd> 
<dt><b>&quot;requesting&quot;</b></dt> 
<dd>remote device requires Broadcast_Code</dd> 
<dt><b>&quot;active&quot;</b></dt> 
<dd>remote device started receiving stream</dd> 
<dt><b>&quot;local&quot;</b></dt> 
<dd>assistant object was created for a local stream</dd>
</dl><h3>array{byte} Metadata [readwrite, ISO Only, experimental]</h3>
<p>Indicates stream Metadata.</p> <h3>dict QoS [readwrite, ISO only, experimental]</h3>
<p>Indicates stream QoS capabilities.</p>
<p>Values:</p> <dl> 
<dt><b>byte Encryption</b></dt> 
<dd>Indicates whether the stream is encrypted.</dd>
</dl><p>:array{byte} BCode</p> <p>Indicates Broadcast_Code to decrypt stream.</p>
