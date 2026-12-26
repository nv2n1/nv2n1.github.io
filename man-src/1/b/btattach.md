---

title: "btattach(1)"
name: "btattach"
section: "1"
letter: "b"
url: "/docs/linux/man/1-btattach/"
description: "btattach – Attach serial devices to BlueZ stack"
---

<p>btattach - Attach serial devices to BlueZ stack</p> <h2>SYNOPSIS</h2>
<pre><code>btattach [-B device] [-A
    device] [-P protocol] [-R]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-btattach/">btattach</a>(1)</b> is used to attach a serial UART to the Bluetooth stack as a transport interface.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-B</b><i> device,<b></b></i><b><b> --brder</b></b><i><b> device</b></i></dt> 
<dd>Attach a BR/EDR controller</dd> 
<dt><b>-A</b><i> device,<b></b></i><b><b> --amp</b></b><i><b> device</b></i></dt> 
<dd>Attach an AMP controller</dd> 
<dt><b>-P</b><i> protocol,<b></b></i><b><b> --protocol</b></b><i><b> protocol</b></i></dt> 
<dd>Specify the protocol type for talking to the device. <p>Supported values are:</p> </dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td><i>protocol</i></td> </tr> <tr style="border-bottom-style: solid;"> <td>h4</td> </tr> <tr style="border-bottom-style: solid;"> <td>bcsp</td> </tr> <tr style="border-bottom-style: solid;"> <td>3wire</td> </tr> <tr style="border-bottom-style: solid;"> <td>h4ds</td> </tr> <tr style="border-bottom-style: solid;"> <td>ll</td> </tr> <tr style="border-bottom-style: solid;"> <td>ath3k</td> </tr> <tr style="border-bottom-style: solid;"> <td>intel</td> </tr> <tr style="border-bottom-style: solid;"> <td>bcm</td> </tr> <tr> <td>qca</td> </tr>
</table> <dl> 
<dt><b>-S</b><i> baudrate,<b></b></i><b><b> --speed</b></b><i><b> baudrate</b></i></dt> 
<dd>Specify which baudrate to use</dd> 
<dt><b>-N<b>,</b><b> --noflowctl</b></b></dt> 
<dd>Disable flow control</dd> 
<dt><b>-v<b>,</b><b> --version</b></b></dt> 
<dd>Show version</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show help options</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
