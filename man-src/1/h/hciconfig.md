---

title: "hciconfig(1)"
name: "hciconfig"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hciconfig/"
description: "hciconfig – Configure Bluetooth devices"
---

<p>hciconfig - Configure Bluetooth devices</p> <h2>SYNOPSIS</h2>
<p>hciconfig -h</p><p>hciconfig [-a]</p><p>hciconfig [-a] hciX [COMMAND [PARAMETERS]]</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-hciconfig/">hciconfig</a>(1)</b> is used to configure Bluetooth devices. <i>hciX</i> is the name of a Bluetooth device installed in the system. If hciX is not given, hciconfig prints name and basic information about all the Bluetooth devices installed in the system.</p>
<p>If <i>hciX</i> is given but no command is given, it prints basic information on device <i>hciX</i> only. Basic information is interface type, BD address, ACL MTU, SCO MTU, flags (up, init, running, raw, page scan enabled, inquiry scan enabled, inquiry, authentication enabled, encryption enabled).</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-a<i>,</i><b> --all</b></b></dt> 
<dd>Print features, packet type, link policy, link mode, class, Version other than the basic info.</dd> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Show help options</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>up</b></dt> 
<dd>Open and initialize HCI device.</dd> 
<dt><b>down</b></dt> 
<dd>Close HCI device.</dd> 
<dt><b>reset</b></dt> 
<dd>Reset HCI device.</dd> 
<dt><b>rstat</b></dt> 
<dd>Reset statistic counters.</dd> 
<dt><b>auth</b></dt> 
<dd>Enable authentication (sets device to security mode 3).</dd> 
<dt><b>noauth</b></dt> 
<dd>Disable authentication.</dd> 
<dt><b>encrypt</b></dt> 
<dd>Enable encryption (sets device to security mode 3).</dd> 
<dt><b>noencrypt</b></dt> 
<dd>Disable encryption.</dd> 
<dt><b>secmgr</b></dt> 
<dd>Enable security manager (current kernel support is limited).</dd> 
<dt><b>nosecmgr</b></dt> 
<dd>Disable security manager.</dd> 
<dt><b>piscan</b></dt> 
<dd>Enable page and inquiry scan.</dd> 
<dt><b>noscan</b></dt> 
<dd>Disable page and inquiry scan.</dd> 
<dt><b>iscan</b></dt> 
<dd>Enable inquiry scan, disable page scan.</dd> 
<dt><b>pscan</b></dt> 
<dd>Enable page scan, disable inquiry scan.</dd> 
<dt><b>ptype [<i>type</i>]</b></dt> 
<dd>With no <i>type</i> , displays the current packet types. Otherwise, all the packet types specified by <i>type</i> are set. <i>type</i> is a comma-separated list of packet types, where the possible packet types are <b>DM1</b>, <b>DM3</b>, <b>DM5</b>, <b>DH1</b>, <b>DH3</b>, <b>DH5</b>, <b>HV1</b>, <b>HV2</b>, <b>HV3</b>.</dd> 
<dt><b>name [<i>name</i>]</b></dt> 
<dd>With no <i>name</i>, prints local name. Otherwise, sets local name to <i>name</i>.</dd> 
<dt><b>class [<i>class</i>]</b></dt> 
<dd>With no <i>class</i>, prints class of device. Otherwise, sets class of device to <i>class</i>. <i>class</i> is a 24-bit hex number describing the class of device, as specified in section 1.2 of the Bluetooth Assigned Numbers document.</dd> 
<dt><b>voice [<i>voice</i>]</b></dt> 
<dd>With no <i>voice</i>, prints voice setting. Otherwise, sets voice setting to <i>voice</i>. <i>voice</i> is a 16-bit hex number describing the voice setting.</dd> 
<dt><b>iac [<i>iac</i>]</b></dt> 
<dd>With no <i>iac</i>, prints the current IAC setting. Otherwise, sets the IAC to <i>iac</i>.</dd> 
<dt><b>inqtpl [<i>level</i>]</b></dt> 
<dd>With no <i>level</i>, prints out the current inquiry transmit power level. Otherwise, sets inquiry transmit power level to <i>level</i>.</dd> 
<dt><b>inqmode [<i>mode</i>]</b></dt> 

</dl> <p>With no <i>mode</i>, prints out the current inquiry mode. Otherwise, sets inquiry mode to <i>mode</i>.</p><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>mode</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Standard Inquiry</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">1</td> <td>Inquiry with RSSI</td> </tr> <tr> <td style="border-right-style: solid;">2</td> <td>Inquiry with RSSI or Extended Inquiry</td> </tr>
</table>
<dl> 
<dt><b>inqdata [<i>data</i>]</b></dt> 
<dd>With no <i>data</i>, prints out the current inquiry data. Otherwise, sets inquiry data to <i>data</i>.</dd> 
<dt><b>inqtype [<i>type</i>]</b></dt> 
<dd>With no <i>type</i>, prints out the current inquiry scan type. Otherwise, sets inquiry scan type to <i>type</i>.</dd> 
<dt><b>inqparams [<i>win:int</i>]</b></dt> 
<dd>With no <i>win:int</i>, prints inquiry scan window and interval. Otherwise, sets inquiry scan window to <i>win</i> slots and inquiry scan interval to <i>int</i> slots.</dd> 
<dt><b>pageparms [<i>win:int</i>]</b></dt> 
<dd>With no <i>win:int</i>, prints page scan window and interval. Otherwise, sets page scan window to <i>win</i> slots and page scan interval to <i>int</i> slots.</dd> 
<dt><b>pageto [<i>to</i>]</b></dt> 
<dd>With no <i>to</i>, prints page timeout. Otherwise, sets page timeout <i>to</i> to slots.</dd> 
<dt><b>afhmode [<i>mode</i>]</b></dt> 
<dd>With no <i>mode</i>, prints out the current AFH mode. Otherwise, sets AFH mode to <i>mode</i>.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>mode</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Enable</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Disable</td> </tr>
</table> <dl> 
<dt><b>sspmode [<i>mode</i>]</b></dt> 
<dd>With no <i>mode</i>, prints out the current Simple Pairing mode. Otherwise, sets Simple Pairing mode to <i>mode</i>.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>mode</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Enable</td> </tr> <tr> <td style="border-right-style: solid;">1</td> <td>Disable</td> </tr>
</table> <dl> 
<dt><b>aclmtu <i>mtu:pkt</i></b></dt> 
<dd>Sets ACL MTU to <i>mtu</i> bytes and ACL buffer size to <i>pkt</i> packets.</dd> 
<dt><b>scomtu <i>mtu:pkt</i></b></dt> 
<dd>Sets SCO MTU to <i>mtu</i> bytes and SCO buffer size to <i>pkt</i> packets.</dd> 
<dt><b>delkey &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>This command deletes the stored link key for <i>bdaddr</i> from the device.</dd> 
<dt><b>oobdata</b></dt> 
<dd>Get local OOB data (invalidates previously read data).</dd> 
<dt><b>commands</b></dt> 
<dd>Display supported commands.</dd> 
<dt><b>features</b></dt> 
<dd>Display device features.</dd> 
<dt><b>version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>revision</b></dt> 
<dd>Display revision information.</dd> 
<dt><b>lm [<i>mode</i>]</b></dt> 
<dd>With no <i>mode</i>, prints link mode. <b>CENTRAL</b> or <b>PERIPHERAL</b> mean, respectively, to ask to become central or to remain peripheral when a connection request comes in. The additional keyword <b>ACCEPT</b> means that baseband connections will be accepted even if there are no listening <i>AF_BLUETOOTH</i> sockets. <i>mode</i> is <b>NONE</b> or a comma-separated list of keywords, where possible keywords are <b>CENTRAL</b> and <b>ACCEPT</b>. <b>NONE</b> sets link policy to the default behaviour of remaining peripheral and not accepting baseband connections when there are no listening <i>AF_BLUETOOTH</i> sockets. If <b>CENTRAL</b> is present, the device will ask to become central if a connection request comes in. If <b>ACCEPT</b> is present, the device will accept baseband connections even when there are no listening <i>AF_BLUETOOTH</i> sockets.</dd> 
<dt><b>block &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Add a device to the reject list</dd> 
<dt><b>unblock &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Remove a device from the reject list</dd> 
<dt><b>lerandaddr &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Set LE Random Address</dd> 
<dt><b>leadv [<i>type</i>]</b></dt> 
<dd>Enable LE Advertising.</dd>
</dl><table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><i>type</i></td> <td>Description</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;">0</td> <td>Connectable undirected advertising (default)</td> </tr> <tr> <td style="border-right-style: solid;">3</td> <td>Non connectable undirected advertising</td> </tr>
</table> <dl> 
<dt><b>noleadv</b></dt> 
<dd>Disable LE Advertising</dd> 
<dt><b>lestates</b></dt> 
<dd>Display the supported LE states</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Marcel Holtmann &lt;marcel@holtmann.org&gt;, Fabrizio Gennari &lt;fabrizio.gennari@philips.com&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
