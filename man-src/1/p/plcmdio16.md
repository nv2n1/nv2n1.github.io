---
title: "plcmdio16(1)"
name: "plcmdio16"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcmdio16/"
description: "plcmdio16 – Qualcomm Atheros 16-bit MDIO Register Editor"
---

<p>plcmdio16 – Qualcomm Atheros 16-bit MDIO Register Editor</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcmdio16 [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read or write generic MDIO registers using the Qualcomm Atheros VS_MDIO_COMMAND vendor-specific management message. The default operation is to read a register. Registers are written only if data is specified on the command line. This program replaces program <b>int6kmdio</b>.</p>

<p>This program writes MDIO instructions using <b>802.3 Clause 22</b> (<i>phy</i>, <i>reg</i>, <i>data</i> and <i>mask</i>) format. See program <b>plcmdio162</b> for a similar program to write instructions using <b>802.3ae Clause 45</b> (<i>address</i>, <i>data</i> and <i>mask</i>) format.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. It replaces legacy program <b>int6kmdio</b>. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>d </b><i>data</i></dt> 
<dd>A 16-bit data value to be inserted into the specified register. The specified data value is written when this option is present; otherwise the specified register is read and the content is displayed. Data values may be expressed in decimal, hexadecimal or binary notation. Hexadecimal values are prefixed with &quot;0x&quot; or &quot;0X&quot;. Binary values are prefixed with &quot;0b&quot; or &quot;0B&quot;.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>p </b><i>address</i></dt> 
<dd>The 5-bit PHY address. Some devices may not support all possible addresses. Addresses may be expressed in decimal, hexadecimal or binary notation. Hexadecimal values must be prefixed with &quot;0x&quot; or &quot;0X&quot;. Binary values must be prefixed with &quot;0b&quot; or &quot;0B&quot;.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r </b><i>register</i></dt> 
<dd>The 5-bit register address. Addresses may be expressed in decimal, hexadecimal or binary notation. Hexadecimal values must be prefixed with &quot;0x&quot; or &quot;0X&quot;. Binary values must be prefixed with &quot;0b&quot; or &quot;0B&quot;. Some devices may not support all possible addresses.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option dumps outgoing Ethernet packets on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified. If more than one address is specified then operations are performed on each device in turn. The default address is <b>local</b>. See <b>DEVICES</b> for information about symbolic device addresses.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet Media Access Control (MAC) addresses. A MAC address is a 48-bit value entered as 12 hexadecimal digits in upper, lower or mixed character case. Octets may be separated with colons for clarity. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>The following MAC addresses are special and may be entered by name instead of number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Same as &quot;broadcast&quot;.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign recognize messages sent to this address. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for technical information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>None.</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int6kmdio</b>(<b>1</b>), <b>plcmod</b>(<b>1</b>), <b>plcmdio32</b>(<b>1</b>), <b>mdioblock</b>(<b>1</b>), <b>mdioblock2</b>(<b>1</b>), <b>mdiodump</b>(<b>1</b>), <b>mdiogen</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
