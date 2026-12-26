---

title: "hid2hci(1)"
name: "hid2hci"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hid2hci/"
description: "hid2hci – Bluetooth HID to HCI mode switching utility"
---

<p>hid2hci - Bluetooth HID to HCI mode switching utility</p> <h2>SYNOPSIS</h2>
<pre><code>hid2hci [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-hid2hci/">hid2hci</a>(1)</b> is used to set up switch supported Bluetooth devices into the HCI mode and back.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>--mode=[<i>mode</i>] Sets the mode to the device into. The possible values</b></dt> 
<dd>for <i>mode</i> are <b>hid</b>, <b>hci</b>.</dd> 
<dt><b>--method=[<i>method</i>] Which vendor method to use for switching the device.</b></dt> 
<dd>The possible values for <i>method</i> are <b>csr</b>, <b>csr2</b>, <b>logitech-hdi</b>, <b>dell</b>.</dd>
</dl><dl> 
<dt><b>--devpath</b></dt> 
<dd>Specifies the device path in /sys</dd> 
<dt><b>--help</b></dt> 
<dd>Gives a list of possible options.</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Marcel Holtmann &lt;marcel@holtmann.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
