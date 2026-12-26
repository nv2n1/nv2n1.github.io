---

title: "hciattach(1)"
name: "hciattach"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hciattach/"
description: "hciattach – attach serial devices via UART HCI to BlueZ stack"
---

<p>hciattach - attach serial devices via UART HCI to BlueZ stack</p> <h2>SYNOPSIS</h2>
<p>hciattach [OPTIONS] &lt;tty&gt; &lt;type|id&gt; [speed] [flow] [sleep] [bdaddr]</p><p>hciattach -1</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-hciattach/">hciattach</a>(1)</b> is used to attach a serial UART to the Bluetooth stack as HCI transport interface.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-i</b></dt> 
<dd>Send break</dd> 
<dt><b>-n</b></dt> 
<dd>Don't detach from controlling terminal.</dd> 
<dt><b>-p</b></dt> 
<dd>Print the PID when detaching.</dd> 
<dt><b>-t</b><i> timeout</i></dt> 
<dd>Specify an initialization timeout. Default is 5 seconds.</dd> 
<dt><b>-s</b><i> speed</i></dt> 
<dd>Specify an initial speed instead of the hardware default.</dd> 
<dt><b>-l</b></dt> 
<dd>List all available configurations.</dd> 
<dt><b>-r</b></dt> 
<dd>Set the HCI device into raw mode. The kernel and bluetooth daemon will ignore it.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show help options</dd>
</dl><h2>ARGUMENTS</h2> <dl> 
<dt><b><i>show</i></b></dt> 
<dd>This specifies the serial device to attach. A leading /dev can be omitted. <p>Examples: <b>/dev/ttyS1 ttyS2</b></p> </dd> 
<dt><b><i>type|id</i></b></dt> 
<dd>The <i>type</i> or <i>id</i> of the Bluetooth device that is to be attached, i.e. vendor or other device specific identifier. Currently supported types are</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>type</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">any</td> <td>Unspecified HCI_UART interface, no vendor specific options</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ericsson</td> <td>Ericsson based modules</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">digi</td> <td>Digianswer based cards</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">xircom</td> <td>Xircom PCMCIA cards: Credit Card Adapter and Real Port Adapter</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">csr</td> <td>CSR Casira serial adapter or BrainBoxes serial dongle (BL642)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">bboxes</td> <td>BrainBoxes PCMCIA card (BL620)</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">swave</td> <td>Silicon Wave kits</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">bcsp</td> <td>Serial adapters using CSR chips with BCSP serial protocol</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">ath3k</td> <td>Atheros AR300x based serial Bluetooth device</td> </tr> <tr> <td style="border-right-style: solid;">intel</td> <td>Intel Bluetooth device</td> </tr>
</table>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">Supported ID (manufacturer id, product id)</td> <td>Description</td> </tr>
</table><table style="border-style: solid; border-top-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0x0105, 0x080a</td> <td>Xircom PCMCIA cards: Credit Card Adapter and Real Port Adapter</td> </tr> <tr> <td style="border-right-style: solid;">0x0160, 0x0002</td> <td>BrainBoxes PCMCIA card (BL620)</td> </tr>
</table> <dl> 
<dt><b><i>speed</i></b></dt> 
<dd>The <i>speed</i> specifies the UART speed to use. Baudrates higher than 115200bps require vendor specific initializations that are not implemented for all types of devices. In general the following speeds are supported: <p>Supported vendor devices are automatically initialised to their respective best settings.</p> </dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td>9600</td> </tr> <tr style="border-bottom-style: solid;"> <td>19200</td> </tr> <tr style="border-bottom-style: solid;"> <td>38400</td> </tr> <tr style="border-bottom-style: solid;"> <td>57600</td> </tr> <tr style="border-bottom-style: solid;"> <td>115200</td> </tr> <tr style="border-bottom-style: solid;"> <td>230400</td> </tr> <tr style="border-bottom-style: solid;"> <td>460800</td> </tr> <tr> <td>921600</td> </tr>
</table> <dl> 
<dt><b><i>flow</i></b></dt> 
<dd>If the <i>flow</i> is appended to the list of options then hardware flow control is forced on the serial link (<b>CRTSCTS</b>). All above mentioned device types have flow set by default. To force no flow control use <i>noflow</i> instead.</dd> 
<dt><b><i>sleep|nosleep</i></b></dt> 
<dd>Enables hardware specific power management feature. If <i>sleep</i> is appended to the list of options then this feature is enabled. To disable this feature use <i>nosleep</i> instead. All above mentioned device types have <i>nosleep</i> set by default. <p>Note: This option will only be valid for hardware which support hardware specific power management enable option from host.</p> </dd> 
<dt><b><i>bdaddr</i></b></dt> 
<dd>The bdaddr specifies the Bluetooth Address to use. Some devices (like the STLC2500) do not store the Bluetooth address in hardware memory. Instead it must be uploaded during the initialization process. If this argument is specified, then the address will be used to initialize the device. Otherwise, a default address will be used.</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Nils Faerber &lt;nils@kernelconcepts.de&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
