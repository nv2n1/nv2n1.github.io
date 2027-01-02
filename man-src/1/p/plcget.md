---
title: "plcget(1)"
name: "plcget"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcget/"
description: "plcget – Qualcomm Atheros PLC Get Propery"
---

<p>plcget – Qualcomm Atheros PLC Get Propery</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcget [options] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Read a specific property value from a Qualcomm Atheros powerline device using the VS_GET_PROPERTY message. Properties are selected using their numeric property identifier. Property names are not supported. Property values are printed on stdout in hexadecimal format by default. Alternate formats are ASCII, binary and decimal.</p>

<p>Only selected properties can be read using this message type. See the Qualcomm Atheros <i>Firmware Technical Reference Manual</i> for supported properties and versions.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>a</b></dt> 
<dd>Display output in string format where each byte appears as an ASCII character. Non-ASCII characters are displayed as a period or full-stop. This option is useful for displaying HFID property values.  </dd> 
<dt>-<b>b</b></dt> 
<dd>Display output in binary format where each byte appears as 8 bits or binary digits. This option is useful for interpreting bit-mapped property values.  </dd> 
<dt>-<b>d</b></dt> 
<dd>Display output in decimal format where each byte appears as three decimal digits. This option is useful for properties with small integer values.  </dd> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>h</b></dt> 
<dd>Display output in hexadecimal format where each byte appears as a hexadecimal octet consisting of two hexadecimal digits. Hexadecimal is the default output format.  </dd> 
<dt>-<b>n</b><i> number</i></dt> 
<dd>The property identifier or property version. Property identifiers and versions are entered as 32-bit decimal integers. Property names are not supported. The default is <b>0</b>. This option may appear more than once on the command line. The first occurance specifies the property identifier. The second occurances specifies the property version. See the <i>Firmware Technical Reference Manual</i> for an list of valid property identifiers and versions.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this interface and only reponses received via this interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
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
<p><b>plc</b>(<b>1</b>), <b>getpib</b>(<b>1</b>), <b>modpib</b>(<b>1</b>), <b>plcset</b>(<b>1</b>), <b>setpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
