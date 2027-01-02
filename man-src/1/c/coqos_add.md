---
title: "coqos_add(1)"
name: "coqos_add"
section: "1"
letter: "c"
url: "/docs/linux/man/1-coqos_add/"
description: "coqos_add – Add a managed data stream"
---

<p>coqos_add – Add a managed data stream</p>
 <h2>SYNOPSIS</h2>
<pre><code>coqos_add action priority rate ttl operand condition [condition] [...] [device] [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>This page is under construction.</b></p>

<p>Add a managed stream to one or more powerline devices using the VS_CONN_ADD message. Consult the Qualcomm Atheros Firmware Technical Reference Manual for a description of this vendor specific message type.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>BACKGROUND</h2>
<p>Bandwidth management prioritizes streams so that data from lowest priority stream is dropped first whenever one of the following conditions is detected. This ensures that the remaining streams continue operate at their full pontential.</p>

<dl> 
<dt><b>Degraded line condition</b></dt> 
<dd>The channel degrades to the point where the available PHY rate from the transmitter to the receiver is too low due to the variability of the power line.s characteristics.  </dd> 
<dt><b>Over subscription</b></dt> 
<dd>Too much data is being sent per second, resulting in packet loss due to excessive collisions due to excessive channel oversubscription.  </dd> 
<dt><b>Lack of channel Capacity</b></dt> 
<dd>On starting new source there is not enough channel capacity to support it.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention progress messages and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>r</b></dt> 
<dd>Display relative memory offsets on output. This option is the default.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Prints additional information on stdout. In particular, this option dumps outgoing Ethernet packets on stdout.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Displays program help information on stderr. This option takes precedence over all other options on the command line except version information.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Displays program version information on stderr. This option takes precedence over all other options on the command line except help information. Use this option when sending screen dumps to Atheros technical staff.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>action</i></dt> 
<dd>The action taken for frames that satisfy the selection criteria. Valid actions are &quot;<b>CAP0</b>&quot;, &quot;<b>CAP1</b>&quot;, &quot;<b>CAP2</b>&quot;, &quot;<b>CAP3</b>&quot; to specify the channel access priority queue. CAP0 and CAP1 are for best effort data. CAP2 is for video and non urgent MMEs. CAP3 is for voice, urgent MMEs and control messages such as IGMP and MLD.  </dd> 
<dt><i>priority</i></dt> 
<dd>The relative priority of this stream. Valid values are <b>0</b> through <b>15</b> where 0 is the lowest priority and 15 is the highest.  </dd> 
<dt><i>destination</i></dt> 
<dd>The destination MAC address.  </dd> 
<dt><i>rate</i></dt> 
<dd>The average expected data rate for this stream. Valid values are <b>1</b> to <b>9000</b> where units are in 10kbps so the minimum rate is 10kbps and the maximum rate is 90mbps.  </dd> 
<dt><i>ttl</i></dt> 
<dd>The time to live for this stream. Valid values are 10000 to 2000000 where units are in microseconds so the minimum is time is 10 milliseconds and the maximum time is 2 seconds.  </dd> 
<dt><i>operand</i></dt> 
<dd>The operand specifies the logical relationship between conditions before the <i>action</i> to be taken. Valid operands are listed and described under <b>OPERANDS</b>.  </dd> 
<dt><i>condition</i></dt> 
<dd>A conditional expression consisting of a <i>field</i>, <i>operator</i> and <i>value</i>. See <b>CONDITIONS</b> for more information.  </dd> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is &quot;<b>local</b>&quot;. See <b>DEVICES</b> for more information.  </dd>
</dl> <h2>CONDITIONS</h2>
<p>A condition consists of a <i>field</i>, an <i>operator</i> and a <i>value</i>. One condition is required but three are permitted. Condition order is not important but all conditions must appear after the <i>operand</i> and before the <i>control</i>.</p>

<dl> 
<dt><i>field</i></dt> 
<dd>The field is the part of the Ethernet frame to be examined. Some fields are not valid for some actions but this program does not enforce such rules since validation is performed by runtime firmware on each device. Recognized fields are listed and described under <b>FIELDS</b>.  </dd> 
<dt><i>operator</i></dt> 
<dd>The operator specifies the relationsip that must exist between the <i>field</i> and <i>value</i> in order for the <i>condition</i> to evaluate <b>True</b>. Currently, only equality operators are supported. Valid operators are listed and described under <b>OPERATORS</b>.  </dd> 
<dt><i>value</i></dt> 
<dd>The value must be appropriate to the field type. Some fields are MAC or IP addresses, some are integers, some are bitmaps and others are states. Integers and bitmaps may be expressed in binary, decimal or hexadecimal format. Binary values staRt with <b>0b</b>. Hexadecimal values start with <b>0x</b>. States are expressed using keywords. Users are responsible for knowing how many bits are significant for each type of value. Valid values are described along with fields under <b>FIELDS</b>.  </dd>
</dl> <h2>OPERANDS</h2>
<p>The <i>operand</i> indicates the logical relationship that must exist between conditions in the rule set before the action is applied to a frame. Operands are expressed as discrete alphanumeric strings entered in upper, lower or mixed character case. Failure to enter a known operand will result in an error message that lists all possible operands. They are positon sensitive. One operand is allowed and it must appear after the <i>action</i> and before any <i>condition</i>.</p>

<dl> 
<dt><b>Any</b></dt> 
<dd>Apply the action to frames that satisfy <b>any</b> of the conditions. This is equivalent to the logical <b>or</b> operation.  </dd> 
<dt><b>All</b></dt> 
<dd>Apply the action to frames that satisfy <b>all</b> of the conditions. This is equivalent to the logical <b>and</b> operation.  </dd> 
<dt><b>Always</b></dt> 
<dd>Apply the action to all frames, regardless of any and all conditions that may be specified.  </dd>
</dl> <h2>FIELDS</h2>
<p>Fields indicate the portion of the frame that is inspected during selection and the size and format of the value permited in the condition statement. They are expressed as discrete alphanumeric strings entered in upper, lower or mixed character case. Failure to enter a known field will result in an error message that lists all possible fields.</p>

<dl> 
<dt><b>ET</b></dt> 
<dd>A 16-bit Ethertype expressed in decimal, hexadecimal or binary. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>EthDA</b></dt> 
<dd>A 48-bit Ethernet destination address expressed in hexadecimal. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>EthSA</b></dt> 
<dd>A 48-bit Ethernet source address expressed in hexadecimal. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>VLANUP</b></dt> 
<dd>An 8-bit Ethernet VLAN tag where the lower 3 bits are the User Priority sub-field of a VLAN Tag defined in IEEE Std 802.1Q-1998 (Virtual Bridged Local Area Networks) [11]. The upper 5 bits should be zero.  </dd> 
<dt><b>VLANID</b></dt> 
<dd>A 16-bit VLAN identifier where the lower 12 bits are the VLAN Identifier (VID) defined in IEEE Std 802.1Q-1998 (Virtual Bridged Local Area Networks) [11]. The upper 4 bits should be zero.  </dd> 
<dt><b>IPV4TOS</b></dt> 
<dd>An 8-bit Type-of-Service code where the format is defined in the RFC 791 (Internet Protocol) [14].  </dd> 
<dt><b>IPV4PROT</b></dt> 
<dd>An 8-bit Ethernet Protocol identifier. The format is defined in the RFC 791 (Internet Protocol) [14].  </dd> 
<dt><b>IPV4SA</b></dt> 
<dd>A 32-bit Internet Protocol source address expressed in dotted-decimal notation. The official format is defined in RFC 791 (Internet Protocol) [14]. Our implementation permits empty octets and leading zeros within fields. For example, &quot;...&quot; is equivalent to &quot;0.0.0.0 and &quot;127..000.001&quot; is equivalent to &quot;127.0.0.1&quot;.</dd> 
<dt><b>IPV4DA</b></dt> 
<dd>A 32-bit Internet Protocol destination address expressed in dotted-decimal notation. The official format is defined in RFC 791 (internet Protocol) [14]. Our implementation permits empty octets and leading zeros within fields. For example, &quot;...&quot; is equivalent to &quot;0.0.0.0 and &quot;127..000.001&quot; is equivalent to &quot;127.0.0.1&quot;.  </dd> 
<dt><b>IPV6TC</b></dt> 
<dd>An 8-bit Internet Protocol V6 traffic class expressed as defined in RFC 2460 (Internet Protocol Version 6) [17].  </dd> 
<dt><b>IPV6FL</b></dt> 
<dd>A 24-bit IPV6 flow label where the lower 20 bits are the IPv6 Flow Label defined in RFC 2460 (Internat Protocol Version 6) [17]. The upper 4 bits should be zero. The value can be entered either as a decimal, binary or hex integer.  </dd> 
<dt><b>IPV6SA</b></dt> 
<dd>A 128-bit IPV6 source address expressed as colon-separated hexadecmial quartets (octet pairs). The official format is defined in RFC 2460 (Internet Protocol Version 6) [17]. Our implementation permits multiple empty fields, abreviated fields and leading zeros within fields. When multiple empty fields appear, only the right-most occurance expands to zeros. For example, &quot;FFFF::DDDD::BBBB::AAAA&quot; is equivalent to &quot;FFFF:0000:DDDD:0000:BBBB:0000:0000:AAAA&quot;.  </dd> 
<dt><b>IPV6DA</b></dt> 
<dd>A 128-bit IPV6 destination address expressed as colon-separated hexadecimal quartets (octet pairs). The official format is defined in RFC 2460 (Internet Protocol Version 6) [17]. Our implementation permits multiple empty fields, abbreviated fields and leading zeros within fields. When multiple empty fields appear, only the right-most occurance expands to zeros. For example, &quot;AAAA::BBBB::CCCC::DDDD&quot; is equivalent to &quot;AAAA:0000:BBBB:0000:CCCC:0000:0000:DDDD&quot;.  </dd> 
<dt><b>TCPSP</b></dt> 
<dd>A 16-bit TCP source port as a decimal integer. The format is defined in RFC 793 (Transmission Control Protocol [15]).  </dd> 
<dt><b>TCPDP</b></dt> 
<dd>A 16-bit TCP destination port expressed as a decimal integer. The format is defined in RFC 793 (Transmission Control Protocol [15]).  </dd> 
<dt><b>UDPSP</b></dt> 
<dd>A 16-bit UDP source port expressed as a decimal integer. The format is defined in RFC 768 (User Datagram Protocol [13]).  </dd> 
<dt><b>UDPDP</b></dt> 
<dd>A 16-bit UDP destination port expressed as a decimal integer. The format is defined in RFC 768 (User Datagram Protocol [13]).  </dd> 
<dt><b>IPSP</b></dt> 
<dd>A 16-bit IP source port expressed as a decimal integer. This condition applies to either TCP or UDP packets, depending on the protocol used, and is valid only for actions &quot;<b>CAP0</b>&quot;, &quot;<b>CAP1</b>&quot;, &quot;<b>CAP2</b>&quot;, &quot;<b>CAP3</b>&quot; and &quot;<b>Drop</b>&quot;.  </dd> 
<dt><b>IPDP</b></dt> 
<dd>A 16-bit IP destination port expressed as a decimal integer. This condition applies to either TCP or UDP packets, depending on the protocol used, and is valid only for actions &quot;<b>CAP0</b>&quot;, &quot;<b>CAP1</b>&quot;, &quot;<b>CAP2</b>&quot;, &quot;<b>CAP3</b>&quot; and &quot;<b>Drop</b>&quot;.  </dd> 
<dt><b>MME</b></dt> 
<dd>A 24-bit Atheros HomePlugAV Management Message type expressed in hexadecimal. The first byte is the MMV and the next two bytes are the MMTYPE for a HomePlug AV frame as defined in the HomePlug AV Specification. The MMTYPE will match any MME sub-type (Request; Confirm; Indicate; Response). This field is only valid for action &quot;<b>Boost</b>&quot;.  </dd>
</dl> <h2>OPERATORS</h2>
<p>An operator indicates an equality between a <i>field</i> and a <i>value</i>. An operator is an alphanumeric string entered in upper, lower or mixed character case. Failure to enter a known operator will result in an error message that lists all possible operators. Operators are position sensitive and must appear between each <i>field</i> and <i>value</i>.</p>

<dl> 
<dt><b>Is</b></dt> 
<dd>Indicates that the frame field must equal the associated value for the condition to evaluate true.  </dd> 
<dt><b>Not</b></dt> 
<dd>Indicates that the frame field must not equal the associated value for the condition to true true.  </dd>
</dl> <h2>STATES</h2>
<p>A state is a special case of <i>value</i>.</p>

<dl> 
<dt><b>True</b>,<b>On</b>,<b>Yes</b>,<b>Present</b></dt> 
<dd>Indicates a positive state or presence of some entity. All are equivalent and can be used interchangeably. Double negatives are permitted so &quot;Is True&quot; is equvalent to &quot;Not False&quot;.  </dd> 
<dt><b>False</b>,<b>Off</b>,<b>No</b>,<b>Missing</b></dt> 
<dd>Indicates a negative state or absence of some entity. ALl are equivalent and can be used interchangeably. Double negatives are permitted so &quot;Is False&quot; is equvalent to &quot;Not True&quot;.  </dd>
</dl> <h2>DEVICES</h2>
<p>Powerline devices use Ethernet Media Access Control (MAC) addresses. A MAC address is a 48-bit value entered as 12 hexadecimal digits in upper, lower or mixed character case. Octets may be separated with colons for clarity. For example, &quot;00b052000001&quot;, &quot;00:b0:52:00:00:01&quot; and &quot;00b052:000001&quot; are valid and equivalent.</p>

<p>The following MAC addresses are common or special and may be entered by name instead of number.</p>

<dl> 
<dt><b>all</b></dt> 
<dd>Same as &quot;broadcast&quot;.  </dd> 
<dt><b>broadcast</b></dt> 
<dd>A synonym for the Ethernet broadcast address, <b>FF:FF:FF:FF:FF:FF</b>. All devices, whether local, remote or foreign recognize messages sent to this address. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd> 
<dt><b>local</b></dt> 
<dd>A synonym for the Qualcomm Atheros vendor specific Local Management Address (LMA), <b>00:B0:52:00:00:01</b>. All local Atheros devices recognize this address but remote and foreign devices do not. A remote device is any device at the far end of a powerline connection. A foreign device is any device not manufactured by Atheros.  </dd>
</dl> <h2>REFERENCES</h2>
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information may not be available. Qualcomm Atheros reserves the right to modify message structure and content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>The following example adds a temporary stream to device <b>00:b0:52:BA:BE:01</b> which will then manage the bandwidth for that stream until removed with program <b>coqos_rel</b>.</p>

<p>	# coqos_add CAP2 15 5000 200000 any ethda is 192.168.105 00:B0:52:BA:BE:01</p>

<p>This adds a stream to the bandwidth manager that sets all traffic to destination address of 192.168.0.105 as priority 15 (the highest priority). This would then need to also be sent to each device on the network. Refer to int6krule for more details on how to specify conditions.</p>
 <h2>SEE ALSO</h2>
<p><b>coqos_info</b>(<b>1</b>), <b>coqos_man</b>(<b>1</b>), <b>coqos_mod</b>(<b>1</b>), <b>coqos_rel</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Bill Wike <br/> Nathaniel Houghton <br/> Charles Maier</p>
