---
title: "nut-scanner(8)"
name: "nut-scanner"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nut-scanner/"
description: "nut-scanner – Tool to scan communication buses for NUT devices"
---

<p>nut-scanner – Tool to scan communication buses for NUT devices</p> <h2>SYNOPSIS</h2>
<p>nut-scanner -h</p><p>nut-scanner [OPTIONS]</p><h2>DESCRIPTION</h2>
<p><b>nut-scanner</b> scans available communication buses and displays any NUT-compatible devices it has found.</p>
<p><b>nut-scanner</b> can also display the detected devices in various formats, including ups.conf, and ensures that the generated devices name are unique across buses.</p> <h2>INSTALLATION</h2>
<p><b>nut-scanner</b> is only built if libltdl (part of libtool development suite) is available.</p>
<p>Available scanning options (USB, SNMP, IPMI, ...) will vary according to the available compile-time and run-time dependencies. For example, if Net-SNMP is installed, thus providing libsnmp libraries (*.so or *.dll) and header files during compilation, and at least the library files on the monitoring system, then SNMP discovery will be available.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Display the help text.</p> <h2>DISPLAY OPTIONS</h2>
<p><b>-Q</b> | <b>--disp_nut_conf_with_sanity_check</b></p>
<p>Display result in the ups.conf format with sanity-check warnings (if any) as comments (default).</p>
<p><b>-N</b> | <b>--disp_nut_conf</b></p>
<p>Display result in the ups.conf format.</p>
<p><b>-P</b> | <b>--disp_parsable</b></p>
<p>Display result in a parsable format.</p> <h2>BUS OPTIONS</h2>
<p><b>-C</b> | <b>--complete_scan</b></p>
<p>Scan all available communication buses (default behavior)</p>
<p><b>-U</b> | <b>--usb_scan</b></p>
<p>List all NUT-compatible USB devices currently plugged in.</p><p>This option can be specified several times, for more hardware link-specific details; these can be counter-productive in case of USB enumeration changes over time:</p>
<table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;"><b>Option count</b></td> <td style="vertical-align: top;"><b>Practical meaning</b></td> </tr> <tr> <td style="vertical-align: top;">-U</td> <td style="vertical-align: top;">do not report any `bus`/`device`/`busport` details</td> </tr>
</table> <pre></pre> <table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">-UU</td> <td style="vertical-align: top;">report `bus` and `busport`, if available</td> </tr>
</table> <pre></pre> <table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">-UUU</td> <td style="vertical-align: top;">report `bus`/`device`/`busport` details</td> </tr>
</table> <pre></pre> <table border="1" style="border-style: solid;"> <tr> <td style="vertical-align: top;">-UUUU</td> <td style="vertical-align: top;">report `bus`/`device`/`busport` details, and `bcdDevice` (limited use and benefit)</td> </tr>
</table> <pre></pre> 

<p><br/>
<b>Note</b>
<br/>
For reliability, it is preferable to match just by vendor and product identification, and a serial number if available and unique.</p> <p><b>-S</b> | <b>--snmp_scan</b></p>
<p>Scan SNMP devices. Requires at least a <i>start IP</i>, and optionally, an <i>end IP</i>. See specific SNMP OPTIONS for community and security settings.</p>
<p><b>-M</b> | <b>--xml_scan</b></p>
<p>Scan XML/HTTP devices. Can broadcast a network message on the current network interface(s) to retrieve XML/HTTP capable devices. No IP required in this mode. If IP address ranges are specified, they would be scanned instead of a broadcast.</p>
<p><b>-O</b> | <b>--oldnut_scan</b></p>
<p>Scan NUT devices (i.e. upsd daemon) on IP ranging from <i>start IP</i> to <i>end IP</i>.</p>
<p><b>-n</b> | <b>--nut_simulation_scan</b></p>
<p>Scan NUT simulated devices (.dev files in the built-in &quot;sysconfig&quot; location).</p>
<p><br/>
<b>Warning</b>
<br/>
The NUT_CONFPATH environment variable override is not currently supported.</p> <p><b>-A</b> | <b>--avahi_scan</b></p>
<p>Scan NUT servers using Avahi request on the current network interface(s). No IP address options are required or used.</p>
<p><b>-I</b> | <b>--ipmi_scan</b></p>
<p>Scan NUT compatible power supplies available via IPMI on the current host, or over the network if IP address ranges are specified.</p>
<p><b>-E</b> | <b>--eaton_serial</b> <i>serial ports</i></p>
<p>Scan Eaton devices (XCP and SHUT) available via serial bus on the current host. This option must be requested explicitly, even for a complete scan. <i>serial ports</i> can be expressed in various forms:</p>
<p>•<i>auto</i> to scan all serial ports.</p>

<p>•a single character indicating a port number (<i>0</i> (zero) for /dev/ttyS0 and /dev/ttyUSB0 on Linux, <i>1</i> for COM1 on Windows, <i>a</i> for /dev/ttya on Solaris...)</p>

<p>•a range of N characters, hyphen separated, describing the range of ports using X-Y syntax, where <i>X</i> and <i>Y</i> are characters referring to the port number.</p>

<p>•a single port name.</p>

<p>•a list of ports name, comma separated, like /dev/ttyS1,/dev/ttyS4.</p> <h2>NETWORK OPTIONS</h2>
<p><br/>
<b>Note</b></p><p>The networked buses (such as SNMP, NetXML, IPMI and &quot;Old NUT&quot;) allow to specify several IP (IPv4 or IPv6) address ranges, down to individual single IP addresses.</p>
<p>Normally a new range is specified by a set of one -s and one -e options following each other (in any order on the command line).</p>
<p>Lone or consecutive -s or -e options present on the command line would translate to single-IP queries.</p>
<p>Also, a -m option squashed between two -s and -e options would be a new range, turning those two into single-IP queries. This feature does not by itself recombine &quot;neighboring&quot; addresses into one range, nor even check for duplicate or overlapping specifications.</p>
<p>A single-address range may be a host name which would be resolved into one IP address by the system resolver. A CIDR using a host name and netmask length would be resolved into an IP address and subjected to the mask application, to query hosts &quot;near&quot; the named one.</p>
 <p>Also note that some buses require IP address(es) to scan, and others have a different behavior when exactly no addresses are specified (it is not currently possible to mix the two behaviors in one invocation of the nut-scanner tool).</p>
<p>Finally note that currently even if multi-threaded support is available, each range specification is a separate fan-out of queries constrained by the timeout. Requests to scan many single IP addresses will take a while to complete, much longer than if they were a single range. This will be hopefully fixed in later releases.</p>

<p><br/>
<b>Note</b></p><p>Colon-separated IPv6 addresses must be passed in square brackets.</p>
 <p><b>-t</b> | <b>--timeout</b> <i>timeout</i></p>
<p>Set the network timeout in seconds. Default timeout is 5 seconds.</p>
<p><b>-s</b> | <b>--start_ip</b> <i>start IP</i></p>
<p>Set the first IP (IPv4 or IPv6) when a range of IP is required (SNMP, old_nut) or optional (XML/HTTP).</p>
<p><b>-e</b> | <b>--end_ip</b> <i>end IP</i></p>
<p>Set the last IP (IPv4 or IPv6) when a range of IP is required (SNMP, old_nut) or optional (XML/HTTP). If this parameter is omitted, only the <i>start IP</i> is scanned. If <i>end IP</i> is less than <i>start IP</i>, both parameters are internally permuted.</p>
<p><b>-m</b> | <b>--mask_cidr</b> <i>IP address/mask</i></p>
<p>Set a range of IP addresses by using CIDR notation.</p><p>A special form -m auto allows nut-scanner to detect local IP address(es) and scan corresponding subnet(s) on supported platforms, and -m auto4 or -m auto6 limits the selected addresses to IPv4 and IPv6 respectively. Only the first &quot;auto*&quot; request would be honoured, others ignored with a warning.</p>
<p>An /ADDRLEN suffix can be added to the option, to filter out discovered subnets with too many bits available for the host address part (avoiding millions of scans in the extreme cases). For example, if your IPv4 LAN’s network range is 10.2.3.0/24, its address part is (32-24)=8. Note that while this is applied to IPv6 networks also, their typical /64 subnets are not likely to have a NUT/SNMP/NetXML/... server <b>that</b> close nearby (in addressing terms), for a tight filter to find them. Default is 8.</p> <h2>NUT DEVICE OPTION</h2>
<p><b>-p</b> | <b>--port</b> <i>port number</i></p>
<p>Set the port number of scanned NUT devices (default 3493).</p> <h2>SNMP V1 OPTION</h2>
<p><b>-c</b> | <b>--community</b> <i>community</i></p>
<p>Set SNMP v1 community name (default = public).</p> <h2>SNMP V3 OPTIONS</h2>
<p><b>-l</b> | <b>--secLevel</b> <i>security level</i></p>
<p>Set the <i>security level</i> used for SNMPv3 messages. Allowed values are: noAuthNoPriv, authNoPriv and authPriv. This parameter is mandatory if you use non-trivial authentication.</p>
<p><b>-u</b> | <b>--secName</b> <i>security name</i></p>
<p>Set the <i>security name</i> used for authenticated SNMPv3 messages. This parameter is mandatory if you set <i>security level</i>.</p>
<p><b>-w</b> | <b>--authProtocol</b> <i>authentication protocol</i></p>
<p>Set the <i>authentication protocol</i> used for authenticated SNMPv3 messages. Allowed values are MD5, SHA, SHA256, SHA384 or SHA512 (depending on Net-SNMP library capabilities; check help of the nut-scanner binary program for the run-time supported list). Default value is MD5.</p>
<p><b>-W</b> | <b>--authPassword</b> <i>authentication pass phrase</i></p>
<p>Set the <i>authentication pass phrase</i> used for authenticated SNMPv3 messages. This parameter is mandatory if you set <i>security level</i> to authNoPriv or authPriv.</p>
<p><b>-x</b> | <b>--privProtocol</b> <i>privacy protocol</i></p>
<p>Set the <i>privacy protocol</i> used for encrypted SNMPv3 messages. Allowed values are DES, AES, AES192 or AES256 (depending on Net-SNMP library capabilities; check help of the nut-scanner binary program for the run-time supported list). Default value is DES.</p>
<p><b>-X</b> | <b>--privPassword</b> <i>privacy pass phrase</i></p>
<p>Set the <i>privacy pass phrase</i> used for encrypted SNMPv3 messages. This parameter is mandatory if you set <i>security level</i> to authPriv.</p> <h2>IPMI OPTIONS</h2>
<p><b>-b</b> | <b>--username</b> <i>username</i></p>
<p>Set the username used for authenticating IPMI over LAN connections (mandatory for IPMI over LAN. No default).</p>
<p><b>-B</b> | <b>--password</b> <i>password</i></p>
<p>Specify the password to use when authenticating with the remote host (mandatory for IPMI over LAN. No default).</p>
<p><b>-d</b> | <b>--authType</b> <i>authentication type</i></p>
<p>Specify the IPMI 1.5 authentication type to use (NONE, STRAIGHT_PASSWORD_KEY, MD2, and MD5) with the remote host (default=MD5). This forces connection through the <i>lan</i> IPMI interface , thus in IPMI 1.5 mode.</p>
<p><b>-L</b> | <b>--cipher_suite_id</b> <i>cipher suite identifier</i></p>
<p>Specify the IPMI 2.0 cipher suite ID to use. The Cipher Suite ID identifies a set of authentication, integrity, and confidentiality algorithms to use for IPMI 2.0 communication.</p><p>The authentication algorithm identifies the algorithm to use for session setup, the integrity algorithm identifies the algorithm to use for session packet signatures, and the confidentiality algorithm identifies the algorithm to use for payload encryption (default=3).</p>
<p>The following cipher suite ids are currently supported (Authentication; Integrity; Confidentiality):</p>

<p>•<b>0</b>: None; None; None</p>

<p>•<b>1</b>: HMAC-SHA1; None; None</p>

<p>•<b>2</b>: HMAC-SHA1; HMAC-SHA1-96; None</p>

<p>•<b>3</b>: HMAC-SHA1; HMAC-SHA1-96; AES-CBC-128</p>

<p>•<b>6</b>: HMAC-MD5; None; None</p>

<p>•<b>7</b>: HMAC-MD5; HMAC-MD5-128; None</p>

<p>•<b>8</b>: HMAC-MD5; HMAC-MD5-128; AES-CBC-128</p>

<p>•<b>11</b>: HMAC-MD5; MD5-128; None</p>

<p>•<b>12</b>: HMAC-MD5; MD5-128; AES-CBC-128</p>

<p>•<b>15</b>: HMAC-SHA256; None; None</p>

<p>•<b>16</b>: HMAC-SHA256; HMAC_SHA256_128; None</p>

<p>•<b>17</b>: HMAC-SHA256; HMAC_SHA256_128; AES-CBC-128</p> <h2>MISCELLANEOUS OPTIONS</h2>
<p><b>-V</b> | <b>--version</b></p>
<p>Display NUT version.</p>
<p><b>-a</b> | <b>--available</b></p>
<p>Display available buses that can be scanned, depending on how the nut-scanner binary program has been compiled. (e.g. OLDNUT, USB, SNMP, XML, AVAHI, IPMI).</p>
<p><b>-q</b> | <b>--quiet</b></p>
<p>Display only scan result. No information on currently scanned bus is displayed.</p>
<p><b>-D</b> | <b>--nut_debug_level</b></p>
<p>Raise the debugging level. Use this multiple times to see more details.</p>

<p><br/>
<b>Note</b></p><p>The level of debugging needed depends both on nut-scanner and the problem you’re trying to diagnose. Therefore, first explain the problem you have with nut-scanner to a developer/maintainer, before sending them debugging output. More often than not, if you just pick a level, the output may be either too limited or too verbose to be of any use.</p>
 <h2>EXAMPLES</h2>
<p>To scan USB devices only:</p>
 <pre>:; nut-scanner -U
[nutdev-usb1]
        driver = &quot;snmp-ups&quot;
        port = &quot;192.168.0.42&quot;</pre> <p>To scan SNMP v1 device with <i>public</i> (default) community on address range <i>192.168.0.0 to 192.168.0.255</i>:</p>
 <pre>:; nut-scanner -S -s 192.168.0.0 -e 192.168.0.255
[nutdev-snmp1]
        driver = &quot;snmp-ups&quot;
        port = &quot;192.168.0.42&quot;</pre> <p>The same using CIDR notation:</p>
 <pre>:; nut-scanner -S -m 192.168.0.0/24
[nutdev-snmp1]
        driver = &quot;snmp-ups&quot;
        port = &quot;192.168.0.42&quot;</pre> <p>To scan NUT servers with a timeout of <i>10</i> seconds on IP range <i>192.168.0.0 to 192.168.0.127</i> using CIDR notation:</p>
 <pre>:; nut-scanner -O -t 10 -m 192.168.0.0/25
[nutdev-nut1]
        driver = &quot;dummy-ups&quot;
        port = &quot;dummy-test@192.168.1.28&quot;</pre> <p>To scan for power supplies, through IPMI (1.5 mode) over the network, on address range <i>192.168.0.0 to 192.168.0.255</i> using CIDR notation:</p>
 <pre>:; nut-scanner -I -m 192.168.0.0/24 -b username -B password</pre> <p>To scan for Eaton serial devices on ports <i>0</i> and <i>1</i> (/dev/ttyS0, /dev/ttyUSB0, /dev/ttyS1 and /dev/ttyUSB1 on Linux):</p>
 <pre>:; nut-scanner --eaton_serial 0-1</pre> <p>To scan for Eaton serial devices on ports <i>1</i> and <i>2</i> (COM1 and COM2 on Windows):</p>
 <pre>:; nut-scanner --eaton_serial 1-2</pre> <h2>SEE ALSO</h2>
<p><b>ups.conf</b>(5)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
