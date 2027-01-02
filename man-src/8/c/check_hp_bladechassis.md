---
title: "check_hp_bladechassis(8)"
name: "check_hp_bladechassis"
section: "8"
letter: "c"
url: "/docs/linux/man/8-check_hp_bladechassis/"
description: "check_hp_bladechassis – Nagios plugin for checking the status of HP blade enclosures via SNMP"
---

<p>check_hp_bladechassis – Nagios plugin for checking the status of HP blade enclosures via SNMP</p> <h2>SYNOPSIS</h2>
<pre><code>check_hp_bladechassis -H &lt;HOSTNAME&gt; [OPTION]...</code></pre><h2>DESCRIPTION</h2>
<p>check_hp_bladechassis is a plugin for the Nagios monitoring software that checks the hardware health status of a HP blade enclosure/chassis. The plugin is only tested with the c7000 enclosure.</p> <h2>COMMON OPTIONS</h2>
<dl> 
<dt>-H, --hostname <i>HOSTNAME</i></dt> 
<dd>The transport address (hostname or IP) of the blade enclosure you want to monitor. This option is mandatory.</dd> 
<dt>-C, --community <i>COMMUNITY</i></dt> 
<dd>This option expects a string that is to be used as the SNMP community name when using SNMP version 1 or 2c. By default the community name is set to &quot;public&quot; if the option is not present.</dd> 
<dt>-p, --perfdata</dt> 
<dd>Collect performance data. Performance data collected is total power usage.</dd> 
<dt>-t, --timeout <i>SECONDS</i></dt> 
<dd>The number of seconds after which the plugin will abort. Default timeout is 30 seconds if the option is not present.</dd> 
<dt>-i, --info</dt> 
<dd>Prefix any alerts with the enclosure serial number.</dd> 
<dt>-v, --verbose</dt> 
<dd>In case of an alert, the part number, spare part number and serial number of the failed component is appended to the alert message.</dd> 
<dt>-e, --extinfo</dt> 
<dd>Display a short summary of system information (product, serial number, firmware and the number of blades and I/O modules) in case of an alert.</dd> 
<dt>-s, --state</dt> 
<dd>Prefix each alert with its corresponding service state (i.e. warning, critical etc.). This is useful in case of several alerts from the same monitored system.</dd> 
<dt>--short-state</dt> 
<dd>Same as the <b>--state</b> option above, except that the state is abbreviated to a single letter (W=warning, C=critical etc.).</dd> 
<dt>-d, --debug</dt> 
<dd>Debug output. Will report status on all monitored subsystems, regardless of their alert state. Will also report total power usage.</dd> 
<dt>-h, --help</dt> 
<dd>Display help text.</dd> 
<dt>-V, --version</dt> 
<dd>Display version info.</dd>
</dl> <h2>ADVANCED OPTIONS</h2>
<dl> 
<dt>-P, --protocol <i>PROTOCOL</i></dt> 
<dd>SNMP protocol version. This option is optional and expects a digit (i.e. 1, 2 or 3) to define the SNMP version. The default is 2, i.e. SNMP version 2c.</dd> 
<dt>--port <i>PORT</i></dt> 
<dd>SNMP port of the remote (monitored) system. Defaults to the well-known SNMP port 161.</dd> 
<dt>-U, --username <i>SECURITYNAME</i></dt> 
<dd>[SNMPv3] The User-based Security Model (USM) used by SNMPv3 requires that a securityName be specified. This option is required when using SNMP version 3, and expects a string 1 to 32 octets in lenght.</dd> 
<dt>--authpassword <i>PASSWORD</i>, --authkey <i>KEY</i></dt> 
<dd>[SNMPv3] By default a securityLevel of &quot;noAuthNoPriv&quot; is assumed. If the --authpassword option is specified, the securityLevel becomes &quot;authNoPriv&quot;. The --authpassword option expects a string which is at least 1 octet in length as argument. <p>Optionally, instead of the --authpassword option, the --authkey option can be used so that a plain text password does not have to be specified in a script. The --authkey option expects a hexadecimal string produced by localizing the password with the authoritativeEngineID for the specific destination device. The &quot;snmpkey&quot; utility included with the Net::SNMP distribution can be used to create the hexadecimal string (see snmpkey).</p> </dd> 
<dt>--authprotocol <i>ALGORITHM</i></dt> 
<dd>[SNMPv3] Two different hash algorithms are defined by SNMPv3 which can be used by the Security Model for authentication. These algorithms are HMAC-MD5-96 &quot;MD5&quot; (RFC 1321) and HMAC-SHA-96 &quot;SHA-1&quot; (NIST FIPS PUB 180-1). The default algorithm used by the plugin is HMAC-MD5-96. This behavior can be changed by using this option. The option expects either the string &quot;md5&quot; or &quot;sha&quot; to be passed as argument to modify the hash algorithm.</dd> 
<dt>--privpassword <i>PASSWORD</i>, --privkey <i>KEY</i></dt> 
<dd>[SNMPv3] By specifying the options --privkey or --privpassword, the securityLevel associated with the object becomes &quot;authPriv&quot;. According to SNMPv3, privacy requires the use of authentication. Therefore, if either of these two options are present and the --authkey or --authpassword arguments are missing, the creation of the object fails. The --privkey and --privpassword options expect the same input as the --authkey and --authpassword options respectively.</dd> 
<dt>--privprotocol <i>ALGORITHM</i></dt> 
<dd>[SNMPv3] The User-based Security Model described in RFC 3414 defines a single encryption protocol to be used for privacy. This protocol, CBC-DES &quot;DES&quot; (NIST FIPS PUB 46-1), is used by default or if the string &quot;des&quot; is passed to the --privprotocol option. The Net::SNMP module also supports RFC 3826 which describes the use of CFB128-AES-128 &quot;AES&quot; (NIST FIPS PUB 197) in the USM. The AES encryption protocol can be selected by passing &quot;aes&quot; or &quot;aes128&quot; to the --privprotocol option. <p>One of the following arguments are required: des, aes, aes128, 3des, 3desde</p> </dd> 
<dt>--linebreak=<i>STRING</i></dt> 
<dd>check_hp_bladechassis will sometimes report more than one line, e.g. if there are several alerts. If the script has a TTY, it will use regular linebreaks. If not (which is the case with NRPE) it will use HTML linebreaks. Sometimes it can be useful to control what the plugin uses as a line separator, and this option provides that control. <p>The argument is the exact string to be used as the line separator. There are two exceptions, i.e. two keywords that translates to the following:</p> </dd>
</dl> <dl> 
<dt><b>REG</b></dt> 
<dd>Regular linebreaks, i.e. &quot;\n&quot;.</dd> 
<dt><b>HTML</b></dt> 
<dd>HTML linebreaks, i.e. &quot;&lt;br/&gt;&quot;.</dd>
</dl> <p>This is a rather special option that is normally not needed. The default behaviour should be sufficient for most users.</p> <h2>DIAGNOSTICS</h2>
<p>The option &quot;--debug&quot; (or &quot;-d&quot;) can be specified to display status of all components.</p> <h2>DEPENDENCIES</h2>
<p>The perl module Net::SNMP is required on the Nagios host.</p> <h2>EXIT STATUS</h2>
<p>If no errors are discovered, a value of 0 (OK) is returned. An exit value of 1 (WARNING) signifies one or more non-critical errors, while 2 (CRITICAL) signifies one or more critical errors.</p>
<p>The exit value 3 (UNKNOWN) is reserved for errors within the script, or errors getting values via SNMP.</p> <h2>AUTHOR</h2>
<p>Written by Trond H. Amundsen &lt;t.h.amundsen@usit.uio.no&gt;</p> <h2>BUGS AND LIMITATIONS</h2>
<p>None known at present.</p> <h2>INCOMPATIBILITIES</h2>
<p>None known at present.</p>
<p>Note that as of this writing, the plugin is only tested against the c7000 enclosure.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;t.h.amundsen@usit.uio.no&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software: you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h2>SEE ALSO</h2>
<p>&lt;http://folk.uio.no/trondham/software/check_hp_bladechassis.html&gt;</p>
