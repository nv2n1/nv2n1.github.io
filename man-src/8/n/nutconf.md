---
title: "nutconf(8)"
name: "nutconf"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nutconf/"
description: "nutconf – NUT configuration tool"
---

<p>nutconf – NUT configuration tool</p> <h2>SYNOPSIS</h2>
<p>nutconf --help</p><p>nutconf [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>nutconf</b> tool is used to create and manipulate NUT configuration files. It also supports device scanning (to suggest configuration of devices).</p> <h2>INSTALLATION</h2>
<p>The scanning feature depends on the very same compile time and run time dependencies as the <b>nut-scanner</b>.</p> <h2>OPTIONS</h2>
<p><b>-h</b> | <b>-help</b> | <b>--help</b></p>
<p>Display the help text.</p>
<p><b>-v</b> | <b>--verbose</b></p>
<p>Increase output verbosity (may be used multiple times).</p>
<p><b>--is-configured</b></p>
<p>Checks whether NUT was configured, before.</p>
<p><b>--system</b></p>
<p>System configuration directory shall be used.</p>
<p><b>--local</b> <i>directory</i></p>
<p>Sets alternative configuration directory.</p>
<p><b>--get-mode</b></p>
<p>Prints current NUT configuration mode</p>
<p><b>--set-mode</b> <i>mode</i></p>
<p>Sets NUT configuration mode.</p><p>Known modes are:</p>

<p>•standalone</p>

<p>•netserver</p>

<p>•netclient</p>

<p>•controlled</p>

<p>•manual</p>

<p>•none</p> <h2>CONFIGURATION ENTRY SET/ADD OPTIONS</h2>
<p>These options mostly have 2 forms: <i>--set-...</i> or <i>--add-...</i>.</p>
<p>The difference is that the set options discard previous settings while the add options keep them.</p>
<p>Note that such options may be specified multiple times for one run (to enable setting multiple entries at once).</p>
<p><b>--set-monitor</b> | <b>--add-monitor</b> <i>&lt;arguments&gt;</i></p>
<p>Sets/adds a NUT monitor.</p>
<p>•Arguments:</p> <pre>'&lt;ups_ID&gt;' '&lt;host&gt;[:&lt;port&gt;]' '&lt;power_value&gt;' '&lt;user&gt;' '&lt;passwd&gt;' '(\&quot;master\&quot;|\&quot;slave\&quot;)'</pre> <p><b>--set-listen</b> | <b>--add-listen</b> <i>&lt;address&gt;</i> <i>[&lt;port&gt;]</i></p>
<p>Sets/adds <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) daemon listen address.</p>
<p><b>--set-device</b> | <b>--add-device</b> <i>&lt;arguments&gt;</i></p>
<p>Sets/adds a device (typically a UPS).</p>
<p>•Arguments:</p> <pre>'&lt;ups_ID&gt;' '&lt;driver&gt;' '&lt;port&gt;' '[&lt;attribute&gt;=&lt;value&gt;]*'</pre> <p>The attribute/value pairs follow device configuration syntax. Devices may have very different configuration attributes depending on the driver. Exhaustive description of them is beyond this man page and may be found in NUT documentation.</p> <p><b>--set-notifyflags</b> | <b>--add-notifyflags</b> <i>&lt;type&gt;</i> <i>&lt;flag&gt;+</i></p>
<p>Sets/adds notification flags for the notification type.</p>
<p>•Notification types are:</p>
<p>•<i>ONLINE</i> (mains is present)</p>

<p>•<i>ONBATT</i> (mains is gone)</p>

<p>•<i>LOWBATT</i> (remaining battery capacity is low)</p>

<p>•<i>FSD</i> (shutdown was forced)</p>

<p>•<i>COMMOK</i> (communication with device established)</p>

<p>•<i>COMMBAD</i> (lost communication with device)</p>

<p>•<i>SHUTDOWN</i> (system is going down, now)</p>

<p>•<i>REPLBATT</i> (UPS battery needs replacing)</p>

<p>•<i>NOCOMM</i> (device is unavailable)</p>

<p>•<i>NOPARENT</i> (upsmon parent process died, shutdown is impossible)</p>

<p>•<i>CAL</i> (calibration in progress)</p>

<p>•<i>NOTCAL</i> (calibration finished)</p>

<p>•<i>OFF</i> (UPS is administratively OFF or asleep, should wake up on command)</p>

<p>•<i>NOTOFF</i> (UPS is no longer administratively OFF or asleep)</p>

<p>•<i>BYPASS</i> (on bypass = powered, not protecting)</p>

<p>•<i>NOTBYPASS</i> (no longer on bypass)</p>

<p>•<i>ALARM</i> (UPS is in an alarm state (has active alarms))</p>

<p>•<i>NOTALARM</i> (UPS is no longer in an alarm state (no active alarms))</p>

<p>•<i>OVER</i> (overloaded)</p>

<p>•<i>NOTOVER</i> (no longer overloaded)</p>

<p>•<i>TRIM</i> (trimming incoming voltage)</p>

<p>•<i>NOTTRIM</i> (no longer trimming incoming voltage)</p>

<p>•<i>BOOST</i> (boosting incoming voltage)</p>

<p>•<i>NOTBOOST</i> (no longer boosting incoming voltage)</p>

<p>•<i>OTHER</i> (UPS has at least one unclassified status token)</p>

<p>•<i>NOTOTHER</i> (UPS has no unclassified status tokens anymore)</p>

<p>•<i>SUSPEND_STARTING</i> (OS is entering sleep/suspend/hibernate mode)</p>

<p>•<i>SUSPEND_FINISHED</i> (OS just finished sleep/suspend/hibernate mode)</p> 
<p>•Notification flags:</p>
<p>•<i>SYSLOG</i> (use syslogd to log the notification)</p>

<p>•<i>WALL</i> (push a message to users' terminals)</p>

<p>•<i>EXEC</i> (execute a command)</p>

<p>•<i>IGNORE</i> (don’t act)</p> <p><b>--set-notifymsg</b> <i>&lt;type&gt;</i> <i>&lt;message&gt;</i></p>
<p>Sets message for the specified notification type.</p>
<p><b>--set-shutdowncmd</b> <i>&lt;command&gt;</i></p>
<p>Sets command used to shut the system down.</p>
<p><b>--set-user</b> | <b>--add-user</b> <i>&lt;arguments&gt;</i></p>
<p>Sets/adds NUT user.</p>
<p>•Arguments:</p>
<p>•<i>&lt;username&gt;</i> (specifies user name). For <i>upsmon</i> user, it has a special form of upsmon=(primary|master|secondary|slave) which specifies the monitoring mode.</p>

<p>•<i>password=&lt;passwd&gt;</i> sets password for the user</p>

<p>•<i>actions=&lt;actions&gt;</i> sets actions (<i>SET</i>, <i>FSD</i> are supported)</p>

<p>•<i>instcmds=&lt;command&gt;</i> sets instant commands allowed for the user (may be used multiple times)</p> <h2>SCANNING OPTIONS</h2>
<p>Availability of each scanning option depends on availability of various 3rd-party libraries both at compile time and run time.</p>
<p>Run the tool with the <b>--help</b> option to check which of the <b>--scan-...</b> options are actually supported.</p>
<p>All timeouts are in microseconds.</p>
<p><b>--scan-snmp</b> <i>&lt;start IP&gt;</i> <i>&lt;stop IP&gt;</i> <i>[&lt;attribute&gt;=&lt;value&gt;]*</i></p>
<p>Scans for SNMP devices on IP addresses from the specified range.</p>
<p>•Known attributes are:</p>
<p>•<i>timeout</i> device scan timeout</p>

<p>•<i>community</i> SNMP community (default: <b>public</b>)</p>

<p>•<i>sec-level</i> security level (SNMPv3); one of <b>noAuthNoPriv</b> <b>authNoPriv</b>, <b>authPriv</b></p>

<p>•<i>sec-name</i> security name (SNMPv3); mandatory companion of <b>sec-level</b></p>

<p>•<i>auth-password</i> authentication password (SNMPv3); mandatory for <b>authNoPriv</b> and <b>authPriv</b></p>

<p>•<i>priv-password</i> privacy password (SNMPv3); mandatory for <b>authPriv</b></p>

<p>•<i>auth-protocol</i> authentication protocol (SNMPv3): <b>MD5</b> or <b>SHA</b>, <b>MD5</b> is the default</p>

<p>•<i>priv-protocol</i> priv. protocol (SNMPv3): <b>DES</b> or <b>AES</b>, <b>DES</b> is the default</p>

<p>•<i>peer-name</i> peer name</p> <p><b>--scan-usb</b></p>
<p>Scans the USB bus for known devices</p>
<p><b>--scan-xml-http</b> <i>[&lt;timeout&gt;]</i></p>
<p>Scans for XML/HTTP devices on the network.</p>
<p><b>--scan-nut</b> <i>&lt;start IP&gt;</i> <i>&lt;stop IP&gt;</i> <i>&lt;port&gt;</i> <i>[&lt;timeout&gt;]</i></p>
<p>Scans for NUT (pseudo-)devices on the network.</p>
<p><b>--scan-avahi</b> <i>[&lt;timeout&gt;]</i></p>
<p>Scans for Avahi devices.</p>
<p><b>--scan-ipmi</b> <i>&lt;start IP&gt;</i> <i>&lt;stop IP&gt;</i> <i>[&lt;attribute&gt;=&lt;value&gt;]</i>*</p>
<p>Scans for IPMI devices on IP addresses from the specified range.</p>
<p>•Known attributes are:</p>
<p>•<i>username</i> username (mandatory for IPMI/LAN)</p>

<p>•<i>password</i> user password (mandatory for IPMI/LAN)</p>

<p>•<i>auth-type</i> authentication type (see below)</p>

<p>•<i>cipher-suite-id</i> cipher suite ID (see below)</p>

<p>•<i>K-g-BMC-key</i> optional second key (???)</p>

<p>•<i>priv-level</i> priv. level</p>

<p>•<i>workaround-flags</i></p>

<p>•<i>version</i> (1.5 or 2.0)</p> 
<p>•Authentication types:</p><p>Specifies the IPMI 1.5 authentication type to use (NONE, STRAIGHT_PASSWORD_KEY, MD2, and MD5) with the remote host (default=MD5). This forces connection through the <i>lan</i> IPMI interface, thus in IPMI 1.5 mode.</p>

<p>•<i>none</i> (authentication is disabled)</p>

<p>•<i>MD2</i></p>

<p>•<i>MD5</i> (default)</p>

<p>•<i>plain-password</i> (no ciphering used for password sending)</p>

<p>•<i>OEM</i></p>

<p>•<i>RMCPplus</i></p> 
<p>•Cipher suite IDs:</p><p>Specifies the IPMI 2.0 cipher suite ID to use.</p>
<p>The Cipher Suite ID identifies a set of authentication, integrity, and confidentiality algorithms to use for IPMI 2.0 communication.</p>
<p>The authentication algorithm identifies the algorithm to use for session setup, the integrity algorithm identifies the algorithm to use for session packet signatures, and the confidentiality algorithm identifies the algorithm to use for payload encryption (default=3).</p>
<p>The following cipher suite IDs are currently supported:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Code</b></td> <td style="vertical-align: top;"><b>Authentication</b></td> <td style="vertical-align: top;"><b>Integrity</b></td> <td style="vertical-align: top;"><b>Confidentiality</b></td> </tr> <tr> <td style="vertical-align: top;"><i>0</i></td> <td style="vertical-align: top;">None</td> <td style="vertical-align: top;">None</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>1</i></td> <td style="vertical-align: top;">HMAC-SHA1</td> <td style="vertical-align: top;">None</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>2</i></td> <td style="vertical-align: top;">HMAC-SHA1</td> <td style="vertical-align: top;">HMAC-SHA1-96</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>3</i></td> <td style="vertical-align: top;">HMAC-SHA1</td> <td style="vertical-align: top;">HMAC-SHA1-96</td> <td style="vertical-align: top;">AES-CBC-128</td> </tr> <tr> <td style="vertical-align: top;"><i>6</i></td> <td style="vertical-align: top;">HMAC-MD5</td> <td style="vertical-align: top;">None</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>7</i></td> <td style="vertical-align: top;">HMAC-MD5</td> <td style="vertical-align: top;">HMAC-MD5-128</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>8</i></td> <td style="vertical-align: top;">HMAC-MD5</td> <td style="vertical-align: top;">HMAC-MD5-128</td> <td style="vertical-align: top;">AES-CBC-128</td> </tr> <tr> <td style="vertical-align: top;"><i>11</i></td> <td style="vertical-align: top;">HMAC-MD5</td> <td style="vertical-align: top;">MD5-128</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>12</i></td> <td style="vertical-align: top;">HMAC-MD5</td> <td style="vertical-align: top;">MD5-128</td> <td style="vertical-align: top;">AES-CBC-128</td> </tr> <tr> <td style="vertical-align: top;"><i>15</i></td> <td style="vertical-align: top;">HMAC-SHA256</td> <td style="vertical-align: top;">None</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>16</i></td> <td style="vertical-align: top;">HMAC-SHA256</td> <td style="vertical-align: top;">HMAC_SHA256_128</td> <td style="vertical-align: top;">None</td> </tr> <tr> <td style="vertical-align: top;"><i>17</i></td> <td style="vertical-align: top;">HMAC-SHA256</td> <td style="vertical-align: top;">HMAC_SHA256_128</td> <td style="vertical-align: top;">AES-CBC-128</td> </tr>
</table>
 <p><b>--scan-serial</b> <i>&lt;port&gt;</i>*</p>
<p>Scans for serial devices (of supported types) on the specified serial port(s).</p> <h2>EXAMPLES</h2>
<p>To set alternative directory for configuration files:</p>
 <pre>:; nutconf --local ~/test/nut/etc</pre> <p>To add another user (keeping the existing ones):</p>
 <pre>:; nutconf --add-user bart password=qwerty</pre> <p>To scan USB devices and serial devices (on the first two ports):</p>
 <pre>:; nutconf --scan-usb --scan-serial /dev/ttyS1 /dev/ttyS2</pre> <h2>SEE ALSO</h2>
<p><b>ups.conf</b>(5) <b><a href="/docs/linux/man/8-nut-scanner/">nut-scanner</a></b>(8)</p> <h2>INTERNET RESOURCES</h2>
<p>The NUT (Network UPS Tools) home page: http://www.networkupstools.org/</p>
