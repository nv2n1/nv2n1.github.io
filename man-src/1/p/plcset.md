---
title: "plcset(1)"
name: "plcset"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plcset/"
description: "plcset – Qualcomm Atheros PLC Set Property"
---

<p>plcset – Qualcomm Atheros PLC Set Property</p>
 <h2>SYNOPSIS</h2>
<pre><code>plcset [options] [type data] [type data] [device] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p>Set a specific property value on an Qualcomm Atheros powerline device using the <b>VS_SET_PROPERTY</b> message. Properties are specified using their numeric property identifier. Property names are not supported. Property values are entered using <b>type</b> and <b>data</b> pairs. Users familiar with program <b>setpib</b> should already understand this method of entering data values.</p>

<p>Only selected properties can be set using this message type. See the Qualcomm Atheros <i>Firmware Technical Reference Manual</i> for supported property identifiers, versions, values and data formats.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>n</b><i> number</i></dt> 
<dd>The property identifier or peoperty version. Property identifiers and versions are entered as 32-bit decimal integers. Property names are not supported. The default is <b>0</b>. This option may appear more than once on the command line. The first occurance specifies the property identifier. The second occurances specifies the property version. See the <i>Firmware Technical Reference Manual</i> for an list of valid property identifiers and versions.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this interface and only reponses received via this interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>o</b><i> option</i></dt> 
<dd>The update option (or method) expressed as an 8-bit hexadecimal integer. The prefix &quot;0x&quot; is optional. Option values are constructed from the logical OR of <b>0x01</b>=<b>ApplyNow</b>, <b>0x02</b>=<b>Persist</b> and <b>0x04</b>=<b>Reset</b>. The only legal option values are <b>0x01</b>, <b>0x02</b>, <b>0x03</b> and <b>0x06</b>.  </dd> 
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
</dl> <h2>FORMATS</h2>
<p>Each property is assigned one or more values. Each value may have a different type and size. The expected type, size and order of property values is described in the <i>Firmware Technical Reference Manual</i> under the <b>VS_SET_PROPERTY</b> message description. Expected data types and values must be entered on the command line in the order specified in the manual and must appear on the command line before any device addresses appear.</p>

<dl> 
<dt><b>byte </b><i>integer</i></dt> 
<dd>An unsigned integer stored as 8 bits or 1 byte. The value is expressed in decimal by default. A binary value may be expressed with a <b>0b</b> prefix. A hexadecimal value may be expressed using a <b>0x</b> prefix. The offset increments by 1 prior to the next insertion.  </dd> 
<dt><b>word </b><i>integer</i></dt> 
<dd>An unsigned integer stored as 16 bits or 2 bytes. The value is expressed in decimal by default. A binary value may be expressed with a <b>0b</b> prefix. A hexadecimal value may be expressed using a <b>0x</b> prefix. The result will be sent in little endian byte order. The offset increments by 2 prior to the next insertion.  </dd> 
<dt><b>long </b><i>integer</i></dt> 
<dd>An unsigned integer stored as 32 bits or 4 bytes. The value is expressed in decimal by default. A binary value may be expressed with a <b>0b</b> prefix. A hexadecimal value may be expressed using a <b>0x</b> prefix. The result will be sent in little endian byte order. The offset increments by 4 prior to the next insertions.  </dd> 
<dt><b>huge </b><i>integer</i></dt> 
<dd>An unsigned integer stored as 64 bits or 8 bytes. The value is expressed in decimal by default. A binary value may be expressed with a <b>0b</b> prefix. A hexadecimal value may be expressed using a <b>0x</b> prefix. The offset increments by 8 prior to the next insertion. The result will be sent in little endian byte order. This type is only available on hosts that support 64 bit data values.  </dd> 
<dt><b>data </b><i>hex</i></dt> 
<dd>A sequence of hexadecimal octets. Octets may be separated by a colon for clarity. The number of octets determines the number of bytes written. The result is sent in the byte order specified on the command line. The offset increments by the number of bytes written. This is similar to &quot;<b>key</b>&quot; and &quot;<b>mac</b>&quot; below but accepts variable length input.  </dd> 
<dt><b>key </b><i>hex</i></dt> 
<dd>A sequence of hexadecimal octets. Octets may be separated by a colon for clarity. The number of octets must convert to 16 bytes or an error will occur. The result is sent in the byte order specified on the command line. The offset increments by 16 prior to the next insertion. This is similar &quot;<b>data</b>&quot; above but accepts ony fixed length input. This option may be used to set the DAK, NMK or NVAK values.  </dd> 
<dt><b>mac </b><i>hex</i></dt> 
<dd>A sequence of hexadecimal octets. Octets may be separated by a colon for clarity. The number of octets must convert to 6 bytes or an error will occur. The result is sent in the byte order specified on the command line. The offset increments by 6 prior to the next insertion. This is similar &quot;<b>data</b>&quot; above but accepts only fixed length input. This option may be used to set the DAK, NMK or NVAK values.  </dd> 
<dt><b>hfid </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 64 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 64 prior to the next insertion. This option may be used to enter user, network and manufacturer identification strings.  </dd> 
<dt><b>zero </b><i>count</i></dt> 
<dd>An unsigned integer representing the number of consecutive bytes to fill with <b>0x00</b>. The offset increments by the number of bytes written. This option may be used to erase regions of the PIB.  </dd> 
<dt><b>fill </b><i>count</i></dt> 
<dd>An unsigned integer representing the number of consecutive bytes to fill with <b>0xFF</b>. The offset increments by the number of bytes written. This option may be used to erase regions of the PIB.  </dd> 
<dt><b>skip </b><i>count</i></dt> 
<dd>An unsigned integer indicating the number of bytes to skip over before staring another change. Intervening data data locations are unchanged.  </dd>
</dl> <h2>TR69 DATA TYPES</h2>
<p>These data types are not currently recognized by the runtime firmware and so errors will certainly result if they are used.</p>

<dl> 
<dt><b>accesspassword </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 257 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 257 prior to the next insertion.  </dd> 
<dt><b>accessusername </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 33 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 33 prior to the next insertion.  </dd> 
<dt><b>adminpassword </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 33 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 33 prior to the next insertion.  </dd> 
<dt><b>adminusername </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 33 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 33 prior to the next insertion.  </dd> 
<dt><b>password </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 257 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 257 prior to the next insertion.  </dd> 
<dt><b>url </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 257 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 257 prior to the next insertion.  </dd> 
<dt><b>username </b><i>string</i></dt> 
<dd>An ASCII character string. The string is always stored as 257 bytes. Short strings are padded on the right with NUL characters. Long strings are truncated on the right and the last byte is forced to NUL. The offset increments by 257 prior to the next insertion.  </dd>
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
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for the latest information on available properties.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example sets the &quot;time-to-live&quot; property for each channel access priority type: <b>CAP0</b>, <b>CAP1</b>, <b>CAP2</b>, <b>CAP3</b> and <b>MME</b>. The property identifier is <b>101</b>. It needs five 32-bit decimal integer values in microseconds. Data type <b>long</b> specifies a 32-bit decimal value that will be converted to little endian format on output.</p>

<p> <br/> # plcset -n 101 long 100 long 200 long 250 long 300 long 100</p>

<p>The next example set the User HFID. The first occurance of option <b>-n</b> specifies the property by number as <b>105</b>. The second occurance specifies the property version as <b>1</b>. This is merely an example of how to specify the propery version. At the time of writing, property <b>105</b> is still version <b>0</b>.</p>

<p> <br/> # plcset -n 105 -n 1 hfid &quot;Intergalactic Software Pirates&quot;</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>getpib</b>(<b>1</b>), <b>modpib</b>(<b>1</b>), <b>plcset</b>(<b>1</b>), <b>setpib</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
