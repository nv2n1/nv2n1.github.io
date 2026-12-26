---

title: "hcitool(1)"
name: "hcitool"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcitool/"
description: "hcitool – Configure Bluetooth connections"
---

<p>hcitool - Configure Bluetooth connections</p> <h2>SYNOPSIS</h2>
<p>hcitool -h</p><p>hcitool COMMAND --help</p><p>hcitool [-i hciX] [COMMAND [PARAMETERS]]</p><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-hcitool/">hcitool</a>(1)</b> is used to configure Bluetooth connections and send some special command to Bluetooth devices. If no <b>command</b> is given, or if the option <b>-h</b> is used, <i>hcitool</i> prints some usage information and exits.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-i</b><i> &lt;hciX&gt;</i></dt> 
<dd>The command is applied to device <i>hciX</i>, which must be the name of an installed Bluetooth device. If not specified, the command will be sent to the first available Bluetooth device.</dd> 
<dt><b>-h</b></dt> 
<dd>Gives a list of possible commands</dd>
</dl><h2>COMMANDS</h2> <dl> 
<dt><b>dev</b></dt> 
<dd>Display local devices</dd> 
<dt><b>inq</b></dt> 
<dd>Inquire remote devices. For each discovered device, Bluetooth device address, clock offset and class are printed.</dd> 
<dt><b>scan</b></dt> 
<dd>Inquire remote devices. For each discovered device, device name are printed.</dd> 
<dt><b>name &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Print device name of remote device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>info &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Print device name, version and supported features of remote device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>spinq</b></dt> 
<dd>Start periodic inquiry process. No inquiry results are printed.</dd> 
<dt><b>epinq</b></dt> 
<dd>Exit periodic inquiry process.</dd> 
<dt><b>cmd &lt;<i>ogf</i>&gt; &lt;<i>ocf</i>&gt; [<i>parameters</i>]</b></dt> 
<dd>Submit an arbitrary HCI command to local device. <i>ogf</i>, <i>ocf</i> and parameters are hexadecimal bytes.</dd> 
<dt><b>con</b></dt> 
<dd>Display active baseband connections</dd> 
<dt><b>cc [--<i>role</i>=c|p] [--<i>pkt-type</i>=&lt;<i>ptype</i>&gt;] &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Create baseband connection to remote device with Bluetooth address <i>bdaddr</i>. <p>Option <b>--pkt-type</b> specifies a list of allowed packet types. &lt;<i>ptype</i>&gt; is a comma-separated list of packet types, where the possible packet types are <b>DM1</b>, <b>DM3</b>, <b>DM5</b>, <b>DH1</b>, <b>DH3</b>, <b>DH5</b>, <b>HV1</b>, <b>HV2</b>, <b>HV3</b>. Default is to allow all packet types.</p> <p>Option <b>--role</b> can have value <b>c</b> (do not allow role switch, stay central) or <b>p</b> (allow role switch, become peripheral if the peer asks to become central). Default is <b>c</b>.</p> </dd> 
<dt><b>dc &lt;<i>bdaddr</i>&gt; [<i>reason</i>]</b></dt> 
<dd>Delete baseband connection from remote device with Bluetooth address <i>bdaddr</i>. <p>The reason can be one of the Bluetooth HCI error codes. Default is <b>19</b> for user ended connections. The value must be given in decimal.</p> </dd> 
<dt><b>sr &lt;<i>bdaddr</i>&gt; &lt;<i>role</i>&gt;</b></dt> 
<dd>Switch role for the baseband connection from the remote device to <b>central</b> or <b>peripheral</b>.</dd> 
<dt><b>cpt &lt;<i>bdaddr</i>&gt; &lt;<i>ptypes</i>&gt;</b></dt> 
<dd>Change packet types for baseband connection to device with Bluetooth address <i>bdaddr</i>. <i>ptypes</i> is a comma-separated list of packet types, where the possible packet types are <b>DM1</b>, <b>DM3</b>, <b>DM5</b>, <b>DH1</b>, <b>DH3</b>, <b>DH5</b>, <b>HV1</b>, <b>HV2</b>, <b>HV3</b>.</dd> 
<dt><b>rssi &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Display received signal strength information for the connection to the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>lq &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Display link quality for the connection to the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>tpl &lt;<i>bdaddr</i>&gt; [<i>type</i>]</b></dt> 
<dd>Display transmit power level for the connection to the device with Bluetooth address <i>bdaddr</i>. <p>The <i>type</i> can be <b>0</b> for the current transmit power level (which is default) or <b>1</b> for the maximum transmit power level.</p> </dd> 
<dt><b>afh &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Display AFH channel map for the connection to the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>lp &lt;<i>bdaddr</i>&gt; [<i>value</i>]</b></dt> 
<dd>With no value, displays link policy settings for the connection to the device with Bluetooth address <i>bdaddr</i>. <p>If <i>value</i> is given, sets the link policy settings for that connection to <i>value</i>. Possible values are <b>RSWITCH</b>, <b>HOLD</b>, <b>SNIFF</b> and <b>PARK</b>.</p> </dd> 
<dt><b>lst &lt;<i>bdaddr</i>&gt; [<i>value</i>]</b></dt> 
<dd>With no value, displays link supervision timeout for the connection to the device with Bluetooth address <i>bdaddr</i>. <p>If <i>value</i> is given, sets the link supervision timeout for that connection to <i>value</i> slots, or to infinite if value is 0.</p> </dd> 
<dt><b>auth &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Request authentication for the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>enc &lt;<i>bdaddr</i>&gt; [<i>encrypt</i>]</b></dt> 
<dd><b>enable</b> or <b>disable</b> the encryption for the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>key &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Change the connection link key for the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>clkoff &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Read the clock offset for the device with Bluetooth address <i>bdaddr</i>.</dd> 
<dt><b>clock [<i>bdaddr</i>] [<i>clock</i>]</b></dt> 
<dd>Read the clock for the device with Bluetooth address <i>bdaddr</i>. <p>The <i>clock</i> can be <b>0</b> for the local clock or <b>1</b> for the piconet clock (which is default).</p> </dd> 
<dt><b>lescan [--<i>privacy</i>] [--<i>passive</i>] [--<i>acceptlist</i>] [--<i>discovery</i>=g|l] [--<i>duplicates</i>]</b></dt> 
<dd>Start LE scan</dd> 
<dt><b>leinfo [--<i>static</i>] [--<i>random</i>] &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Get LE remote information</dd> 
<dt><b>lealadd [--<i>random</i>] &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Add device to LE Accept List</dd> 
<dt><b>lealrm &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Remove device from LE Accept List</dd> 
<dt><b>lealsz</b></dt> 
<dd>Read size of LE Accept List</dd> 
<dt><b>lealclr</b></dt> 
<dd>Clear LE Accept List</dd> 
<dt><b>lerladd [--<i>local_irk</i>] [--<i>peer_irk</i>] [--<i>random</i>] &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Add device to LE Resolving List</dd> 
<dt><b>lerlrm &lt;<i>bdaddr</i>&gt;</b></dt> 
<dd>Remove device from LE Resolving List</dd> 
<dt><b>lerlclr</b></dt> 
<dd>Clear LE Resolving List</dd> 
<dt><b>lerlsz</b></dt> 
<dd>Read size of LE Resolving List</dd> 
<dt><b>lerlon</b></dt> 
<dd>Enable LE Address Resolution</dd> 
<dt><b>lerloff</b></dt> 
<dd>Disable LE Address Resolution</dd> 
<dt><b>lecc [--<i>static</i>] [--<i>random</i>] &lt;<i>bdaddr</i>&gt; | [--<i>acceptlist</i>]</b></dt> 
<dd>Create a LE Connection</dd> 
<dt><b>ledc &lt;<i>handle</i>&gt; [<i>reason</i>]</b></dt> 
<dd>Disconnect a LE Connection</dd> 
<dt><b>lecup &lt;<i>handle</i>&gt; &lt;<i>min</i>&gt; &lt;<i>max</i>&gt; &lt;<i>latency</i>&gt; &lt;<i>timeout</i>&gt;</b></dt> 
<dd>LE Connection Update</dd>
</dl><h2>RESOURCES</h2>
<p>&lt;http://www.bluez.org&gt;</p> <h2>REPORTING BUGS</h2>
<p>&lt;linux-bluetooth@vger.kernel.org&gt;</p> <h2>Author</h2>
<p>Maxim Krasnyansky &lt;maxk@qualcomm.com&gt;, Marcel Holtmann &lt;marcel@holtmann.org&gt;, Fabrizio Gennari &lt;fabrizio.gennari@philips.com&gt;</p> <h2>Copyright</h2>
<p>Free use of this software is granted under the terms of the GNU Lesser General Public Licenses (LGPL).</p>
