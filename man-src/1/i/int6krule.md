---
title: "int6krule(1)"
name: "int6krule"
section: "1"
letter: "i"
url: "/docs/linux/man/1-int6krule/"
description: "int6krule – Stream Classification Utility"
---

<p>int6krule – Stream Classification Utility</p>
 <h2>SYNOPSIS</h2>
<p>int6krule [options] action operand condition [condition] [condition] control volatility [device] [device] [...]</p><p>where condition is a field operator value sequence.</p><h2>DESCRIPTION</h2>
<p>Format and send stream classification rules to one or more devices. Rules specify an action to be taken when a frame satisfies selection criteria. Selection criteria consists of one, two or three conditions where any or all conditions must be satisfied. Each condition consists of a field type, a relational operator and a value. Rules may be added to a device, or removed from a device, so that they have permanent or temporary effect.</p>

<p>Classification rules are cumulative. If a new rule set is identical to an old rule set then an error will occur unless it contains a different Transmission Action. In that case the old rule will be replaced. Identical classification rule sets are permitted if one of the sets is associated with a VLAN tag action. Classification is based on the original frame before is is altered by VLAN Tag insertion or removal.</p>

<p>Classification is multi-dimensional and the terminology used here may seem strange at first. Refer to the Qualcomm Atheros Firmware Techncial Reference Manual description of the VS_CLASSIFICATION management message for a full explanation.</p>

<p>This program is part of the Qualcomm Atheros Powerline Toolkit. See the <b>plc</b> man page for an overview and installation instructions.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>e</b></dt> 
<dd>Redirects stderr messages to stdout. By convention status and error messages are printed on stderr while primary program output is printed on stdout. This option prints all output on stdout in cases where this is desired.  </dd> 
<dt>-<b>i</b> <i>interface</i></dt> 
<dd>Select the host Ethernet interface. All requests are sent via this host interface and only reponses received via this host interface are recognized. The default interface is <b>eth1</b> because most people use <b>eth0</b> as their principle network connection; however, if environment string &quot;PLC&quot; is defined then it takes precedence over the default interface. This option then takes precedence over either default.  </dd> 
<dt>-r</dt> 
<dd>Read rules from a device and display them on stdout.  </dd> 
<dt>-<b>q</b></dt> 
<dd>Suppresses status messages on stderr.  </dd> 
<dt>-<b>s</b></dt> 
<dd>Print a list of program keywords on stdout. This option over-rides all others, except <b>-?</b> and <b>-!</b>, and the program will terminate without further action.  </dd> 
<dt>-<b>t </b><i>milliseconds</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is shown in brackets on the program menu. -<b>T </b><i>tag</i> The VLAN tag to be inserted into frames before they are transmitted. The tag is a 32-bit hexadecimal integer with optional &quot;<b>0x</b>&quot; prefix. This option is required for action <b>TagTX</b> and must be omitted for all other actions.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Print additional information on stdout. In particular, this option dumps incoming and outgoing packets which can be saved as text files for reference.  </dd> 
<dt>-<b>V </b><i>version</i></dt> 
<dd>The CSPEC version number expressed as a small decimal integer. This option is required (and should be <b>2</b>) for action <b>TagTX</b> and must be omitted for all other actions.  </dd> 
<dt>-<b>?</b>,--<b>help</b></dt> 
<dd>Print program help summary on stdout. This option takes precedence over other options on the command line.  </dd> 
<dt>-<b>!</b>,--<b>version</b></dt> 
<dd>Print program version information on stdout. This option takes precedence over other options on the command line. Use this option when sending screen dumps to Atheros Technical Support so that they know exactly which version of the Linux Toolkit you are using.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>action</i></dt> 
<dd>The action to be taken for frames that meet any (or all) selection criteria. Valid actions are listed and described under <b>ACTIONS</b>.  </dd> 
<dt><i>operand</i></dt> 
<dd>The operand specifies the logical relationship between conditions before the <i>action</i> to be taken. Valid operands are listed and described under <b>OPERANDS</b>.  </dd> 
<dt><i>condition</i></dt> 
<dd>A conditional expression consisting of a <i>field</i>, <i>operator</i> and <i>value</i>. See <b>CONDITIONS</b> for more information.  </dd> 
<dt><i>control</i></dt> 
<dd>The control specifies the action to be taken by the device upon receipt of the rule. The basic actions are to add it to, or remove it from, the list of existing rules. Valid controls are listed and described under <b>CONTROLS</b>.  </dd> 
<dt><i>volatility</i></dt> 
<dd>The volatility specifies the effective lifetime of the rule. Temoprary rules are stored in SDRAM and are lost then the device is reset. Permanent rules are stored in NVRAM and are restored after the device is reset. Valid volatilities are listed and described under <b>VOLATILITY</b>.  </dd> 
<dt><i>device</i></dt> 
<dd>The MAC address of some powerline device. More than one address may be specified on the command line. If more than one address is specified then operations are performed on each device in turn. The default address is &quot;<b>local</b>&quot;. See <b>DEVICES</b> for more information.  </dd>
</dl> <h2>ACTIONS</h2>
<p>Actions indcate the disposition of frames that match selection criteria. They are expressed as discrete alphanumeric strings entered in upper, lower or mixed character case. They are position sensitive. Failure to enter a known action will results in an error message that lists permitted actions.</p>

<dl> 
<dt><b>CAP0</b>,<b>CAP1</b>,<b>CAP2</b>,<b>CAP3</b></dt> 
<dd>Assign a specific Channel Access Priority to frames.  </dd> 
<dt><b>Drop</b>,<b>DropTX</b></dt> 
<dd>Do not forward frames over powerline.  </dd> 
<dt><b>DropRX</b></dt> 
<dd>Do not forward frames to host.  </dd> 
<dt><b>Boost</b></dt> 
<dd>Boost frame priority to CAP3 for MMEs only. At least one condition must be &quot;<b>MME</b>&quot;.  </dd> 
<dt><b>StripTX</b></dt> 
<dd>Remove the VLAN Tag from frames before transmission over powerline. This option checks for a VLAN Tag even when there are no VLAN related conditions.  </dd> 
<dt><b>StripRX</b></dt> 
<dd>Remove the VLAN Tag from frames before forwarding to host. This option checks for a VLAN Tag even when there are no VLAN related conditions.  </dd> 
<dt><b>TagTX</b></dt> 
<dd>Insert a given VLAN Tag into frames before transmission over powerline. This action requires option <b>-T</b> to specify the tag and option <b>-V</b> to specify the CSPEC version.  </dd>
</dl> <h2>OPERANDS</h2>
<p>The <i>operand</i> indicates the logical relationship that must exist between conditions in the rule set before the action is applied to a frame. Operands are expressed as discrete alphanumeric strings entered in upper, lower or mixed character case. Failure to enter a known operand will result in an error message that lists permitted operands. They are positon sensitive. One operand is allowed and it must appear after the <i>action</i> and before any <i>condition</i>.</p>

<dl> 
<dt><b>Any</b></dt> 
<dd>Apply the action to frames that satisfy <b>any</b> of the conditions. This is equivalent to the logical <b>or</b> operation.  </dd> 
<dt><b>All</b></dt> 
<dd>Apply the action to frames that satisfy <b>all</b> of the conditions. This is equivalent to the logical <b>and</b> operation.  </dd> 
<dt><b>Always</b></dt> 
<dd>Apply the action to all frames. All conditions are ignored.  </dd>
</dl> <h2>CONDITIONS</h2>
<p>A condition consists of a <i>field</i>, an <i>operator</i> and a <i>value</i>. One condition is required but three are permitted. Condition order is not important but all conditions must appear after the <i>operand</i> and before the <i>control</i>.</p>

<dl> 
<dt><i>field</i></dt> 
<dd>The field is the part of the Ethernet frame to be examined. Some fields are not valid for some actions but this program does not enforce such rules since validation is performed by runtime firmware on each device. Recognized fields are listed and described under <b>FIELDS</b>.  </dd> 
<dt><i>operator</i></dt> 
<dd>The operator specifies the relationsip that must exist between the <i>field</i> and <i>value</i> in order for the <i>condition</i> to evaluate <b>True</b>. Currently, only equality operators are supported. Valid operators are listed and described under <b>OPERATORS</b>.  </dd> 
<dt><i>value</i></dt> 
<dd>The value must be appropriate to the field type. Some fields are MAC or IP addresses, some are integers, some are bitmaps and others are states. Integers and bitmaps may be expressed in binary, decimal or hexadecimal format. Binary values staRt with <b>0b</b>. Hexadecimal values start with <b>0x</b>. States are expressed using keywords. Users are responsible for knowing how many bits are significant for each type of value. Valid values are described along with fields under <b>FIELDS</b>.  </dd>
</dl> <h2>FIELDS</h2>
<p>Fields indicate the portion of the frame that is inspected during selection and the size and format of the value permited in the condition statement. They are expressed as discrete alphanumeric strings entered in upper, lower or mixed character case. Failure to enter a known field will result in an error message that lists permitted fields.</p>

<dl> 
<dt><b>ET</b></dt> 
<dd>A 16-bit Ethertype expressed in hexadecimal with optional &quot;<b>0x</b>&quot; prefix. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>EthDA</b></dt> 
<dd>A 48-bit Ethernet destination address expressed in hexadecimal. Octets may be separated with optional colons for clarity. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>EthSA</b></dt> 
<dd>A 48-bit Ethernet source address expressed in hexadecimal. Octets may be separated with optional colons for clarity. The format is described in IEEE Standard 802-2001 [4].  </dd> 
<dt><b>IPSP</b></dt> 
<dd>A 16-bit IP source port expressed as a decimal integer. This condition applies to either TCP or UDP packets, depending on the protocol used, and is valid only for actions &quot;<b>CAP0</b>&quot;, &quot;<b>CAP1</b>&quot;, &quot;<b>CAP2</b>&quot;, &quot;<b>CAP3</b>&quot; and &quot;<b>Drop</b>&quot;.  </dd> 
<dt><b>IPDP</b></dt> 
<dd>A 16-bit IP destination port expressed as a decimal integer. This condition applies to either TCP or UDP packets, depending on the protocol used, and is valid only for actions &quot;<b>CAP0</b>&quot;, &quot;<b>CAP1</b>&quot;, &quot;<b>CAP2</b>&quot;, &quot;<b>CAP3</b>&quot; and &quot;<b>Drop</b>&quot;.  </dd> 
<dt><b>IPV4TOS</b></dt> 
<dd>An 8-bit Type-of-Service code where the format is defined in the RFC 791 (Internet Protocol) [14].  </dd> 
<dt><b>IPV4PROT</b></dt> 
<dd>An 8-bit Ethernet protocol code. The format is defined in the RFC 791 (Internet Protocol) [14].  </dd> 
<dt><b>IPV4SA</b></dt> 
<dd>A 32-bit Internet Protocol source address expressed in dotted-decimal notation. The official format is defined in RFC 791 (Internet Protocol) [14]. Our implementation permits empty octets and leading zeros within fields. For example, &quot;...&quot; is equivalent to &quot;0.0.0.0 and &quot;127..000.001&quot; is equivalent to &quot;127.0.0.1&quot;.</dd> 
<dt><b>IPV4DA</b></dt> 
<dd>A 32-bit Internet Protocol destination address expressed in dotted-decimal notation. The official format is defined in RFC 791 (internet Protocol) [14]. Our implementation permits empty octets and leading zeros within fields. For example, &quot;...&quot; is equivalent to &quot;0.0.0.0 and &quot;127..000.001&quot; is equivalent to &quot;127.0.0.1&quot;.  </dd> 
<dt><b>IPV6TC</b></dt> 
<dd>An 8-bit Internet Protocol V6 traffic class expressed as defined in RFC 2460 (Internet Protocol Version 6) [17].  </dd> 
<dt><b>IPV6FL</b></dt> 
<dd>A 24-bit IPV6 flow label where the lower 20 bits are the IPv6 Flow Label defined in RFC 2460 (Internat Protocol Version 6) [17]. The upper 4 bits should be zero. The value can be entered either as a decimal, binary or hex integer.  </dd> 
<dt><b>IPV6SA</b></dt> 
<dd>A 128-bit IPV6 source address expressed as colon-separated hexadecmial quartets (octet pairs). The official format is defined in RFC 2460 (Internet Protocol Version 6) [17]. Our implementation permits multiple empty fields, abreviated fields and leading zeros within fields. When multiple empty fields appear, the right-most occurance expands to multiple zeros. For example, &quot;AAAA::BBBB::CCCC&quot; is equivalent to &quot;AAAA:0000:BBBB:0000:0000:0000:0000:CCCC&quot;.  </dd> 
<dt><b>IPV6DA</b></dt> 
<dd>A 128-bit IPV6 destination address expressed as colon-separated hexadecimal quartets (octet pairs). The official format is defined in RFC 2460 (Internet Protocol Version 6) [17]. Our implementation permits multiple empty fields, abbreviated fields and leading zeros within fields. When multiple empty fields appear, the right-most occurance expands to zeros. For example, &quot;:1::2&quot; is equivalent to &quot;0000:0001:0000:0000:0000:0000:0000:0002&quot;.  </dd> 
<dt><b>MME</b></dt> 
<dd>A 24-bit Atheros HomePlugAV Management Message type expressed as a hex byte stream. For clarity, the recommeded format it &quot;xx:xxxx&quot;. The first byte is the MMV. The next two bytes are the MMTYPE. Both are defined in the HomePlug AV Specification. The MMTYPE will match all MME variants, such as Request, Confirm, Indicate and Response because the lower two bits are ignored. This field is only valid for action &quot;<b>Boost</b>&quot;.  </dd> 
<dt><b>TCPAck</b></dt> 
<dd>The string &quot;<b>True</b>&quot; or &quot;<b>False</b>&quot; to indicate that the frame is (or is not) a TCP Acknowledgement. Double negatives are allowed so &quot;Is True&quot; is equvalent to &quot;Not False&quot; and &quot;Is False&quot; is equivalent to &quot;Not True&quot;.  </dd> 
<dt><b>TCPSP</b></dt> 
<dd>A 16-bit TCP source port as a decimal integer. The format is defined in RFC 793 (Transmission Control Protocol [15]).  </dd> 
<dt><b>TCPDP</b></dt> 
<dd>A 16-bit TCP destination port expressed as a decimal integer. The format is defined in RFC 793 (Transmission Control Protocol [15]).  </dd> 
<dt><b>UDPSP</b></dt> 
<dd>A 16-bit UDP source port expressed as a decimal integer. The format is defined in RFC 768 (User Datagram Protocol [13]).  </dd> 
<dt><b>UDPDP</b></dt> 
<dd>A 16-bit UDP destination port expressed as a decimal integer. The format is defined in RFC 768 (User Datagram Protocol [13]).  </dd> 
<dt><b>VLANID</b></dt> 
<dd>A 16-bit VLAN identifier where the lower 12 bits are the VLAN Identifier (VID) defined in IEEE Std 802.1Q-1998 (Virtual Bridged Local Area Networks) [11]. The upper 4 bits should be zero.  </dd> 
<dt><b>VLANUP</b></dt> 
<dd>An 8-bit Ethernet VLAN tag where the lower 3 bits are the User Priority sub-field of a VLAN Tag defined in IEEE Std 802.1Q-1998 (Virtual Bridged Local Area Networks) [11]. The upper 5 bits should be zero.  </dd> 
<dt><b>VLANTag</b></dt> 
<dd>The string &quot;<b>Present</b>&quot; or &quot;<b>Missing</b>&quot; to indicate the presence (or absence) of one or more VLAN Tags within a frame. This classifier is essentially equivalent to &quot;<b>ET Is 0x8100</b>&quot;. Double negatives are allowed so &quot;Is Present&quot; is equivalent to &quot;Not Missing&quot; and &quot;Is Missing&quot; is equivalent to &quot;Not Present&quot;.  </dd>
</dl> <h2>OPERATORS</h2>
<p>An operator indicates an equality between a <i>field</i> and a <i>value</i>. An operator is an alphanumeric string entered in upper, lower or mixed character case. Failure to enter a known operator will result in an error message that lists permitted operators. Operators are position sensitive and must appear between each <i>field</i> and <i>value</i>.</p>

<dl> 
<dt><b>Is</b></dt> 
<dd>Indicates that the frame field must equal the associated value for the condition to evaluate true.  </dd> 
<dt><b>Not</b></dt> 
<dd>Indicates that the frame field must not equal the associated value for the condition to evaluate true.  </dd>
</dl> <h2>STATES</h2>
<p>A state is a special case of <i>value</i>.</p>

<dl> 
<dt><b>True</b>,<b>On</b>,<b>Yes</b>,<b>Present</b></dt> 
<dd>Indicates a positive state or presence of some entity. All are equivalent and can be used interchangeably. Double negatives are permitted so &quot;Is True&quot; is equvalent to &quot;Not False&quot;.  </dd> 
<dt><b>False</b>,<b>Off</b>,<b>No</b>,<b>Missing</b></dt> 
<dd>Indicates a negative state or absence of some entity. All are equivalent and can be used interchangeably. Double negatives are permitted so &quot;Is False&quot; is equvalent to &quot;Not True&quot;.  </dd>
</dl> <h2>CONTROLS</h2>
<p>The control determines how the devices will handle the rule after it is validated. It is expressed as a discrete alphanumeric string entered in upper, lower or mixed character case. Failure to enter a known control will result in an error message that lists permitted controls. The control is position sensitive and must occur after <i>condition</i> and before <i>volatility</i>.</p>

<dl> 
<dt><b>Add</b></dt> 
<dd>Adds the rule to the current list of rules unless a violation occurs. In some cases, a rule may replace an existing rule instead of being added.  </dd> 
<dt><b>Rem</b>,<b>Remove</b></dt> 
<dd>Remove the rule from the current list of rules unless a violation occurs.  </dd>
</dl> <h2>VOLATILITY</h2>
<p>The volatility determines which device rule set will be affected by the action. It is expressed as a discrete alphanumeric string entered in upper, lower or mixed character case. Failure to enter a known volatility will result in an error message that lists permitted volatilities. The volatility is position sensitive and must occur after <i>control</i>.</p>

<dl> 
<dt><b>Temp</b></dt> 
<dd>The temporary rule set will be modified. The temporary rule set resides in the working PIB stored in SDRAM.  </dd> 
<dt><b>Perm</b></dt> 
<dd>The permanent rule set will be modified. The permanent rule set resides in the user PIB stored in NVRAM.  </dd>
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
<p>See the Qualcomm Atheros HomePlug AV Firmware Technical Reference Manual for more information.</p>
 <h2>DISCLAIMER</h2>
<p>Atheros HomePlug AV Vendor Specific Management Message structure and content is proprietary to Qualcomm Atheros, Ocala FL USA. Consequently, public information is not available. Qualcomm Atheros reserves the right to modify message structure or content in future firmware releases without any obligation to notify or compensate users of this program.</p>
 <h2>EXAMPLES</h2>
<p>This command adds a temporary classification rule to the classification table on device B00:B0:52:BA:BE:01. The rule instructs the device to drop frames that match either (any) of two conditions. The first condition states that the IPv4 source address is 192.168.99.2. The second conditon states that the IPv4 destination address is 192.168.99.100.</p>

<p> <br/> # int6krule drop any IPv4SA is 192.168.99.2 IPv4DA is 192.168.99.100 add temp 00:B0:52:BA:BE:01</p>

<p>Observe that the <i>action</i>, <i>operand</i> and <i>conditions</i> come first then the <i>control</i> and <i>volatility</i> then the affected <i>devices</i>. Up to three conditions may be specified. Keyword order is important. Character case is not important.</p>

<p>The following example prints a list of programmed keywords on stdout for reference. The example shown here has been abbreviate due to formatting limitations.</p>

<p> <br/> # int6krule -s</p>
<p> <br/> Controls are 'Add'|'Rem'|'Remove' <br/> Volatilities are 'Temp'|'Perm' <br/> Actions are 'CAP0'|'CAP1'|'CAP2'|'CAP3'|'Boost'|...|'StripTX'|'StripRX'|'TagRX' <br/> Operands are 'All'|'Any'|'Always' <br/> Fields are 'EthDA'|'EthSA'|'VLANUP'|'VLANID'|'IPv4TOS'|...|'TCPAck'|'VLANTag' <br/> Operators are 'Is'|'Not'</p>

<p>More example follow:</p>

<p><b>Ethernet Address Rules</b></p>

<p>Ethernet address rules have the following general format:</p>

<p> <br/> | CAP0 | ANY | EthSA | IS | xx:xx:xx:xx:xx:xx | ADD | TEMP | xx:xx:xx:xx:xx:xx <br/> | CAP1 | ALL | EthDA | NOT | | REMOVE | PERM | <br/> | CAP2 | <br/> | CAP3 | <br/> | DROP |</p>

<p>For example, instruct device 00:B0:52:BA:BE:FF to temporarily add a rule to forward frames from 00:2B:FE:CA:FE:BA at CAP3. Observe Ethernet hardware addresses are used both in the condition and for the affected powerline devices.</p>

<p> <br/> # int6krule cap3 any ethsa is 00:2b:fe:ca:fe:ba add temp 00:b0;52:ba:be:ff</p>

<p><b>IP Address Rules</b></p>

<p>IP address rules have the following general format:</p>

<p> <br/> | CAP0 | ANY | IPv4SA | IS | ddd.ddd.ddd.ddd | ADD | TEMP | xx:xx:xx:xx:xx:xx <br/> | CAP1 | ALL | IPv4DA | NOT | | REMOVE | PERM | <br/> | CAP2 | <br/> | CAP3 | <br/> | DROP |</p>

<p>For example, instruct device 00:B0:52:BA:BE:FF to permanently remove the rule that drops packets from 192.168.99.1. Notice that the IP address is specified in dotted decimal format but the device address is specified in hexadecimal octet format. Dotted decimal format permits empty and variable length octets but octet delimiters are mandatory. Hexadecimal octet format requires fixed length octets but octet delimiters are optional.</p>

<p> <br/> # int6krule drop any ipv4sa is 192.168.99.1 remove perm 00:b0:52:ba:be:ff</p>

<p><b>IP Protocol Rules</b></p>

<p>IP protocol rules have the following general format:</p>

<p> <br/> | CAP0 | ANY | IPv4PROT | IS | xxxx | ADD | TEMP | xx:xx:xx:xx:xx:xx <br/> | CAP1 | ALL | | NOT | | REMOVE | PERM | <br/> | CAP2 | <br/> | CAP3 | <br/> | DROP |</p>

<p>For example, to instruct device 00:B0:52:BA:BE:FF to permanently add a rule to forward non-IP packets at CAP2. In this example, delmiters have been omitted from the device Ethernet address.</p>

<p> <br/> # int6krule CAP2 all ipv4prot not 0x0800 add perm 00b052babeff</p>
 <h2>SEE ALSO</h2>
<p><b>plc</b>(<b>1</b>), <b>int6krate</b>(<b>1</b>), <b>int6kstat</b>(<b>1</b>), <b>int6ktone</b>(<b>7)</b></p>
 <h2>CREDITS</h2><p> Charles Maier</p>
