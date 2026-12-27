---
title: "bluetoothctl-hci(1)"
name: "bluetoothctl-hci"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bluetoothctl-hci/"
description: "bluetoothctl-hci – HCI Submenu"
---

<p>bluetoothctl-hci - HCI Submenu</p> <h2>SYNOPSIS</h2>
<p>bluetoothctl [--options] [hci.commands]</p><p>Note:</p><p>This submenu communicates directly with the Bluetooth controller via HCI socket, bypassing the BlueZ D-Bus API. Commands use the Host Controller Interface (HCI) protocol.</p><h2>Commands</h2> <h3>open</h3>
<p>Open HCI channel.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; open &lt;index&gt; &lt;chan=raw,user&gt;</b></dd> 
<dt><b>index</b></dt> 
<dd>HCI controller index number (e.g., 0, 1, 2)</dd> 
<dt><b>chan</b></dt> 
<dd>Channel type (raw or user)</dd> 
<dt><b>Example Open user channel (controller needs to be powered off first)</b></dt> 
<dd> <pre><b>&gt; power off</b>
<b>&gt; hci.open 0 user</b>
<b>HCI index 0 user channel opened</b></pre>  </dd> 
<dt><b>Example Open user channel for HCI controller 0</b></dt> 
<dd> <pre><b>&gt; hci.open 0 user</b></pre>  </dd> 
<dt><b>Example Open user channel for HCI controller 1</b></dt> 
<dd> <pre><b>&gt; hci.open 1 user</b></pre>  </dd> 
<dt><b>Example Open user channel for HCI controller 2</b></dt> 
<dd> <pre><b>&gt; hci.open 2 user</b></pre>  </dd> 
<dt><b>Example Open raw channel for HCI controller 0</b></dt> 
<dd> <pre><b>&gt; hci.open 0 raw</b></pre>  </dd> 
<dt><b>Example Open raw channel for HCI controller 1</b></dt> 
<dd> <pre><b>&gt; hci.open 1 raw</b></pre>  </dd>
</dl><h3>cmd</h3>
<p>Send HCI command.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; cmd &lt;opcode&gt; [parameters...]</b></dd> 
<dt><b>opcode</b></dt> 
<dd>HCI command opcode in hexadecimal format (e.g., 0x0c03)</dd> 
<dt><b>parameters</b></dt> 
<dd>Optional command parameters as hexadecimal bytes</dd> 
<dt><b>Example Send HCI Reset command</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c03</b>
<b>HCI Command complete:</b>
<b>00</b></pre>  </dd> 
<dt><b>Example Send HCI Reset command (no parameters)</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c03</b></pre>  </dd> 
<dt><b>Example Send HCI Read Local Version Information</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x1003</b></pre>  </dd> 
<dt><b>Example Send HCI Read BD Address</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x1009</b></pre>  </dd> 
<dt><b>Example Send HCI Set Event Filter with parameter 0x01</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c01 0x01</b></pre>  </dd> 
<dt><b>Example Send LE Set Advertising Parameters with 2 parameters</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x200f 0x00 0x08</b></pre>  </dd> 
<dt><b>Example Send LE Set Advertising Data with length and data bytes</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x2008 0x20 0x01 0x02 0x03 0x04 0x05 0x06 0x07 0x08</b></pre>  </dd> 
<dt><b>Example Send HCI Set Event Mask command</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c05 0x02</b></pre>  </dd> 
<dt><b>Example Send HCI Write Scan Enable</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c2a 0x01</b></pre>  </dd> 
<dt><b>Example Send HCI Write Class of Device</b></dt> 
<dd> <pre><b>&gt; hci.cmd 0x0c23 0x00 0x08</b></pre>  </dd>
</dl><h3>send</h3>
<p>Send HCI data packet.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; send &lt;type=acl,sco,iso&gt; &lt;handle&gt; [data...]</b></dd> 
<dt><b>type</b></dt> 
<dd>Packet type (acl, sco, or iso)</dd> 
<dt><b>handle</b></dt> 
<dd>Connection handle in hexadecimal format (e.g., 0x0000)</dd> 
<dt><b>data</b></dt> 
<dd>Optional data bytes in hexadecimal format</dd> 
<dt><b>Example Send ACL data packet to connection handle 0x0000</b></dt> 
<dd> <pre><b>&gt; hci.send acl 0x0000</b></pre>  </dd> 
<dt><b>Example Send empty ACL packet to handle 0x0000</b></dt> 
<dd> <pre><b>&gt; hci.send acl 0x0000</b></pre>  </dd> 
<dt><b>Example Send ACL packet with &quot;Hello&quot; data to handle 0x0001</b></dt> 
<dd> <pre><b>&gt; hci.send acl 0x0001 0x48 0x65 0x6c 0x6c 0x6f</b></pre>  </dd> 
<dt><b>Example Send ACL packet with custom data to handle 0x0010</b></dt> 
<dd> <pre><b>&gt; hci.send acl 0x0010 0x01 0x02 0x03 0x04</b></pre>  </dd> 
<dt><b>Example Send empty SCO packet to handle 0x0000</b></dt> 
<dd> <pre><b>&gt; hci.send sco 0x0000</b></pre>  </dd> 
<dt><b>Example Send SCO packet with audio data</b></dt> 
<dd> <pre><b>&gt; hci.send sco 0x0001 0xaa 0xbb 0xcc</b></pre>  </dd> 
<dt><b>Example Send SCO packet with sine wave pattern</b></dt> 
<dd> <pre><b>&gt; hci.send sco 0x0002 0x80 0x00 0x80 0x00</b></pre>  </dd> 
<dt><b>Example Send empty ISO packet to handle 0x0000</b></dt> 
<dd> <pre><b>&gt; hci.send iso 0x0000</b></pre>  </dd> 
<dt><b>Example Send ISO packet with sample data</b></dt> 
<dd> <pre><b>&gt; hci.send iso 0x0001 0x12 0x34 0x56 0x78</b></pre>  </dd> 
<dt><b>Example Send ISO packet for LE Audio stream</b></dt> 
<dd> <pre><b>&gt; hci.send iso 0x0020 0xa0 0xa1 0xa2 0xa3</b></pre>  </dd>
</dl><h3>register</h3>
<p>Register HCI event handler.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; register &lt;event&gt;</b></dd> 
<dt><b>event</b></dt> 
<dd>HCI event code in hexadecimal format (e.g., 0x0e)</dd> 
<dt><b>Example Register handler for Command Complete event</b></dt> 
<dd> <pre><b>&gt; register 0x0e</b></pre>  </dd> 
<dt><b>Example Register handler for Command Status event</b></dt> 
<dd> <pre><b>&gt; register 0x0f</b></pre>  </dd> 
<dt><b>Example Register handler for Connection Complete event</b></dt> 
<dd> <pre><b>&gt; register 0x03</b></pre>  </dd> 
<dt><b>Example Register handler for Disconnection Complete event</b></dt> 
<dd> <pre><b>&gt; register 0x05</b></pre>  </dd> 
<dt><b>Example Register handler for LE Meta events</b></dt> 
<dd> <pre><b>&gt; register 0x3e</b></pre>  </dd> 
<dt><b>Example Register handler for Inquiry Complete event</b></dt> 
<dd> <pre><b>&gt; register 0x02</b></pre>  </dd> 
<dt><b>Example Register handler for Role Change event</b></dt> 
<dd> <pre><b>&gt; register 0x22</b></pre>  </dd>
</dl><h3>unregister</h3>
<p>Unregister HCI event handler.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; unregister &lt;event&gt;</b></dd> 
<dt><b>event</b></dt> 
<dd>HCI event code in hexadecimal format (e.g., 0x0e)</dd> 
<dt><b>Example Unregister Command Complete event handler</b></dt> 
<dd> <pre><b>&gt; unregister 0x0e</b></pre>  </dd> 
<dt><b>Example Unregister Command Status event handler</b></dt> 
<dd> <pre><b>&gt; unregister 0x0f</b></pre>  </dd> 
<dt><b>Example Unregister Connection Complete event handler</b></dt> 
<dd> <pre><b>&gt; unregister 0x03</b></pre>  </dd> 
<dt><b>Example Unregister Disconnection Complete event handler</b></dt> 
<dd> <pre><b>&gt; unregister 0x05</b></pre>  </dd> 
<dt><b>Example Unregister LE Meta event handler</b></dt> 
<dd> <pre><b>&gt; unregister 0x3e</b></pre>  </dd>
</dl><h3>close</h3>
<p>Close HCI channel.</p>
<p>Closes the currently open HCI channel.</p> <dl> 
<dt><b>Usage</b></dt> 
<dd><b>&gt; close</b></dd> 
<dt><b>Example Close the current HCI channel</b></dt> 
<dd> <pre><b>&gt; close</b></pre>  </dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
