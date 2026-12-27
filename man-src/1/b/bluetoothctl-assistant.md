---
title: "bluetoothctl-assistant(1)"
name: "bluetoothctl-assistant"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-assistant/"
description: "bluetoothctl-assistant – Assistant Submenu"
---

<p>bluetoothctl-assistant - Assistant Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [assistant.commands]</p><p>This submenu manages BAP Broadcast Assistants using the org.bluez.MediaAssistant(5) interface.</p><h2>Assistant Commands</h2> <h3>list</h3>
<p>List available assistants.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; list</b></dd> 
<dt><b>Example Display all available BAP Broadcast Assistants</b></dt> 
<dd> <pre><b>&gt; list</b></pre>  </dd>
</dl><h3>show</h3>
<p>Show assistant information.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; show [assistant]</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaAssistant(5)</b> properties</dd> 
<dt><b>[assistant]</b></dt> 
<dd>BAP Broadcast Assistant path (optional, shows current if omitted)</dd> 
<dt><b>Example Show information for currently selected assistant</b></dt> 
<dd> <pre><b>&gt; show</b></pre>  </dd> 
<dt><b>Example Show specific BAP Broadcast Assistant information</b></dt> 
<dd> <pre><b>&gt; show /org/bluez/hci0/src_05_1F_EE_F3_F8_7D/dev_00_60_37_31_7E_3F/bis1</b></pre>  </dd>
</dl><h3>push</h3>
<p>Send stream information to peer.</p>
<p>This command is used by a BAP Broadcast Assistant to send information about a broadcast stream to a peer BAP Scan Delegator.</p>
<p>The information is sent via a GATT Write Command for the BASS Broadcast Audio Scan Control Point characteristic.</p>
<p>After issuing the command, the user is prompted to enter stream metadata LTVs to send to the peer. If the auto option is chosen, the Broadcast Assistant will send the default metadata discovered about the stream. Otherwise, the default metadata will be overwritten by the LTVs entered by the user.</p>
<p>If the stream is encrypted, the user will also be prompted to enter the Broadcast Code. This is the key to decrypt the stream. On the UI level, the Broadcast Code shall be represented as a string of at least 4 octets, and no more than 16 octets when represented in UTF-8. The string will be sent to the peer via GATT as an array of 16 octets.</p>
<p>If the auto value is chosen when prompted for the Broadcast Code, a zero filled array will be sent to the peer. Otherwise, the string entered by the user will be sent as an array of bytes.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; push &lt;assistant&gt;</b></dd> 
<dt><b>Uses</b></dt> 
<dd><b>org.bluez.MediaAssistant(5)</b> method <b>Push</b></dd> 
<dt><b>&lt;assistant&gt;</b></dt> 
<dd>BAP Broadcast Assistant path to send stream information to</dd> 
<dt><b>Example Push stream info with automatic metadata and broadcast code</b></dt> 
<dd> <pre><b>&gt; push /org/bluez/hci0/src_05_1F_EE_F3_F8_7D/dev_00_60_37_31_7E_3F/bis1</b>
<b>[Assistant] Enter Metadata (auto/value): auto</b>
<b>[Assistant] Enter Broadcast Code (auto/value): auto</b></pre>  </dd> 
<dt><b>Example Push stream info with custom metadata and broadcast code</b></dt> 
<dd> <pre><b>&gt; push /org/bluez/hci0/src_05_1F_EE_F3_F8_7D/dev_00_60_37_31_7E_3F/bis1</b>
<b>[Assistant] Enter Metadata (auto/value): 0x03 0x02 0x04 0x00</b>
<b>[Assistant] Enter Broadcast Code (auto/value): Borne House</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
