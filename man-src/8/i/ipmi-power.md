---
title: "ipmi-power(8)"
name: "ipmi-power"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmi-power/"
description: "ipmipower – IPMI power control utility"
---

<p>ipmipower – IPMI power control utility</p> <h2>SYNOPSIS</h2>
<pre><code>ipmipower [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ipmipower</b> allows users to remotely power on, off, cycle, hard reset, get a power status query, perform a pulse diagnostic interrupt, or initiate a soft-shutdown of the OS via ACPI through the IPMI over LAN protocol.</p>
<p>When a power command (<b>--on</b>, <b>--off</b>, <b>--cycle</b>, <b>--reset</b>, <b>--stat</b>, <b>--pulse</b>, or <b>--soft</b>) is specified on the command line, <b>Ipmipower</b> will attempt to run the power command on all hostnames listed on the command line then exit.</p>
<p>If no power commands are specified on the command line, <b>ipmipower</b> will run in interactive mode. Interactive mode gives the user a command line interface to enter various commands. Details of the interactive command line interface can be found below under INTERACTIVE COMMANDS.</p>
<p>Listed below are general IPMI options, tool specific options, trouble shooting information, workaround information, examples, and known issues. For a general introduction to FreeIPMI please see <b><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7).</b></p> <h2>GENERAL OPTIONS</h2>
<p>The following options are general options for configuring IPMI communication and executing general tool commands.</p>
<dl> 
<dt><b>-D</b> <i>IPMIDRIVER</i>, <b>--driver-type</b>=<i>IPMIDRIVER</i></dt> 
<dd>Specify the driver type to use instead of doing an auto selection. The currently available outofband drivers are LAN and LAN_2_0, which perform IPMI 1.5 and IPMI 2.0 respectively.</dd> 
<dt><b>-h</b> <i>IPMIHOST1,IPMIHOST2,...</i>, <b>--hostname</b>=<i>IPMIHOST1[:PORT],IPMIHOST2[:PORT],...</i></dt> 
<dd>Specify the remote host(s) to communicate with. Multiple hostnames may be separated by comma or may be specified in a range format; see HOSTRANGED SUPPORT below. An optional port can be specified with each host, which may be useful in port forwarding or similar situations. If specifying an IPv6 address and port, use the format [ADDRESS]:PORT.</dd> 
<dt><b>-u</b> <i>USERNAME</i>, <b>--username</b>=<i>USERNAME</i></dt> 
<dd>Specify the username to use when authenticating with the remote host. If not specified, a null (i.e. anonymous) username is assumed. The user must have atleast OPERATOR privileges to run the --on, --off, --reset, --cycle, --pulse, or --soft power control commands. The user must have atleast USER privileges to determine the power status of the machine through --stat.</dd> 
<dt><b>-p</b> <i>PASSWORD</i>, <b>--password</b>=<i>PASSWORD</i></dt> 
<dd>Specify the password to use when authenticationg with the remote host. If not specified, a null password is assumed. Maximum password length is 16 for IPMI 1.5 and 20 for IPMI 2.0.</dd> 
<dt><b>-P</b>, <b>--password-prompt</b></dt> 
<dd>Prompt for password to avoid possibility of listing it in process lists.</dd> 
<dt><b>-k</b> <i>K_G</i>, <b>--k-g</b>=<i>K_G</i></dt> 
<dd>Specify the K_g BMC key to use when authenticating with the remote host for IPMI 2.0. If not specified, a null key is assumed. To input the key in hexadecimal form, prefix the string with '0x'. E.g., the key 'abc' can be entered with the either the string 'abc' or the string '0x616263'</dd> 
<dt><b>-K</b>, <b>--k-g-prompt</b></dt> 
<dd>Prompt for k-g to avoid possibility of listing it in process lists.</dd> 
<dt><b>--session-timeout</b>=<i>MILLISECONDS</i></dt> 
<dd>Specify the session timeout in milliseconds. Defaults to 20000 milliseconds (20 seconds) if not specified.</dd> 
<dt><b>--retransmission-timeout</b>=<i>MILLISECONDS</i></dt> 
<dd>Specify the packet retransmission timeout in milliseconds. Defaults to 400 milliseconds (0.4 seconds) if not specified.</dd> 
<dt><b>-a</b> <i>AUTHENTICATION-TYPE</i>, <b>--authentication-type</b>=<i>AUTHENTICATION-TYPE</i></dt> 
<dd>Specify the IPMI 1.5 authentication type to use. The currently available authentication types are NONE, STRAIGHT_PASSWORD_KEY, MD2, and MD5. Defaults to MD5 if not specified.</dd> 
<dt><b>-I</b> <i>CIPHER-SUITE-ID</i>, <b>--cipher-suite-id</b>=<i>CIPHER-SUITE-ID</i></dt> 
<dd>Specify the IPMI 2.0 cipher suite ID to use. The Cipher Suite ID identifies a set of authentication, integrity, and confidentiality algorithms to use for IPMI 2.0 communication. The authentication algorithm identifies the algorithm to use for session setup, the integrity algorithm identifies the algorithm to use for session packet signatures, and the confidentiality algorithm identifies the algorithm to use for payload encryption. Defaults to cipher suite ID 3 if not specified. The following cipher suite ids are currently supported: <p>0 - Authentication Algorithm = None; Integrity Algorithm = None; Confidentiality Algorithm = None</p> <p>1 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = None; Confidentiality Algorithm = None</p> <p>2 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = HMAC-SHA1-96; Confidentiality Algorithm = None</p> <p>3 - Authentication Algorithm = HMAC-SHA1; Integrity Algorithm = HMAC-SHA1-96; Confidentiality Algorithm = AES-CBC-128</p> <p>6 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = None; Confidentiality Algorithm = None</p> <p>7 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = HMAC-MD5-128; Confidentiality Algorithm = None</p> <p>8 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = HMAC-MD5-128; Confidentiality Algorithm = AES-CBC-128</p> <p>11 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = MD5-128; Confidentiality Algorithm = None</p> <p>12 - Authentication Algorithm = HMAC-MD5; Integrity Algorithm = MD5-128; Confidentiality Algorithm = AES-CBC-128</p> <p>15 - Authentication Algorithm = HMAC-SHA256; Integrity Algorithm = None; Confidentiality Algorithm = None</p> <p>16 - Authentication Algorithm = HMAC-SHA256; Integrity Algorithm = HMAC_SHA256_128; Confidentiality Algorithm = None</p> <p>17 - Authentication Algorithm = HMAC-SHA256; Integrity Algorithm = HMAC_SHA256_128; Confidentiality Algorithm = AES-CBC-128</p> </dd> 
<dt><b>-l</b> <i>PRIVILEGE-LEVEL</i>, <b>--privilege-level</b>=<i>PRIVILEGE-LEVEL</i></dt> 
<dd>Specify the privilege level to be used. The currently available privilege levels are USER, OPERATOR, and ADMIN. Defaults to OPERATOR if not specified.</dd> 
<dt><b>--config-file</b>=<i>FILE</i></dt> 
<dd>Specify an alternate configuration file.</dd> 
<dt><b>-W</b> <i>WORKAROUNDS</i>, <b>--workaround-flags</b>=<i>WORKAROUNDS</i></dt> 
<dd>Specify workarounds to vendor compliance issues. Multiple workarounds can be specified separated by commas. A special command line flag of &quot;none&quot;, will indicate no workarounds (may be useful for overriding configured defaults). See WORKAROUNDS below for a list of available workarounds.</dd> 
<dt><b>--debug</b></dt> 
<dd>Turn on debugging.</dd> 
<dt><b>-?</b>, <b>--help</b></dt> 
<dd>Output a help list and exit.</dd> 
<dt><b>--usage</b></dt> 
<dd>Output a usage message and exit.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Output the program version and exit.</dd>
</dl> <h2>IPMIPOWER OPTIONS</h2>
<p>The following options are specific to <b>ipmipower.</b></p>
<dl> 
<dt><b>-n</b>, <b>--on</b></dt> 
<dd>Power on the target hosts.</dd> 
<dt><b>-f</b>, <b>--off</b></dt> 
<dd>Power off the target hosts.</dd> 
<dt><b>-c</b>, <b>--cycle</b></dt> 
<dd>Power cycle the target hosts.</dd> 
<dt><b>-r</b>, <b>--reset</b></dt> 
<dd>Reset the target hosts.</dd> 
<dt><b>-s</b>, <b>--stat</b></dt> 
<dd>Get power status of the target hosts.</dd> 
<dt><b>--pulse</b></dt> 
<dd>Send power diagnostic interrupt to target hosts.</dd> 
<dt><b>--soft</b></dt> 
<dd>Initiate a soft-shutdown of the OS via ACPI.</dd> 
<dt><b>--on-if-off</b></dt> 
<dd>The IPMI specification does not require the power cycle or hard reset commands to turn on a machine that is currently powered off. This option will force <b>ipmipower</b> to issue a power on command instead of a power cycle or hard reset command if the remote machine's power is currently off.</dd> 
<dt><b>--wait-until-on</b></dt> 
<dd>The IPMI specification allows power on commands to return prior to the power on actually taking place. This option will force <b>ipmipower</b> to regularly query the remote BMC and return only after the machine has powered on.</dd> 
<dt><b>--wait-until-off</b></dt> 
<dd>The IPMI specification allows power off commands to return prior the power off actually taking place. This option will force <b>ipmipower</b> to regularly query the remote BMC and return only after the machine has powered off.</dd> 
<dt><b>--oem-power-type</b>=<i>OEM-POWER-TYPE</i></dt> 
<dd>This option informs <b>ipmipower</b> to initiate power control operations via an IPMI OEM specific power control extension. The currently available POWERTYPEs are <i>NONE</i> and <i>C410X</i>. Please see OEM POWER EXTENSIONS below for additional information.</dd>
</dl> <h2>IPMIPOWER ADVANCED NETWORK OPTIONS</h2>
<p>The following options are used to change the networking behavior of <b>ipmipower.</b></p>
<dl> 
<dt><b>--retransmission-wait-timeout</b>=<i>MILLISECONDS</i></dt> 
<dd>Specify the retransmission wait timeout length in milliseconds. The retransmission wait timeout is similar to the retransmission timeout above, but is used specifically for power completion verification with the <b>--wait-until-on</b> and <b>--wait-until-off</b> options. Defaults to 500 milliseconds (0.5 seconds).</dd> 
<dt><b>--retransmission-backoff-count</b>=<i>COUNT</i></dt> 
<dd>Specify the retransmission backoff count for retransmissions. After ever COUNT retransmissions, the retransmission timeout length will be increased by another factor. Defaults to 8.</dd> 
<dt><b>--ping-interval</b>=<i>MILLISECONDS</i></dt> 
<dd>Specify the ping interval length in milliseconds. When running in interactive mode, RMCP (Remote Management Control Protocol) discovery messages will be sent to all configured remote hosts every MILLISECONDS to confirm their support of IPMI. Power commands cannot be sent to a host until it is discovered (or re-discovered if previously lost). Defaults to 5000 milliseconds (5 seconds). Ping discovery messages can be disabled by setting this value to 0. RMCP ping discovery messages are automatically disabled in non-interactive mode.</dd> 
<dt><b>--ping-timeout</b>=<i>MILLISECONDS</i></dt> 
<dd>Specify the ping timeout length in milliseconds. When running in interactive mode, RMCP (Remote Management Control Protocol) messages discovery will be sent to all configured remote hosts to confirm their support of IPMI. A remote host is considered undiscovered if the host does not respond in MILLISECONDS time. Defaults to 30000 milliseconds (30 seconds). The ping timeout cannot be larger than the ping interval.</dd> 
<dt><b>--ping-packet-count</b>=<i>COUNT</i></dt> 
<dd>Specify the ping packet count size. Defaults to 10. See the <b>--ping-percent-fR option below for more information on this</b> <b>option.</b></dd> 
<dt><b>--ping-percent</b>=<i>PERCENT</i></dt> 
<dd>Specify the ping percent value. Defaults to 50. Since IPMI is based on UDP, it is difficult for <b>ipmipower</b> to distinguish between a missing machine and a bad (or heavily loaded) network connection in interactive mode. when running in interactive mode. For example, suppose a link consistently drops 80% of the packets to a particular machine. The power control operation may have difficulty completing, although a recent pong response from RMCP makes <b>ipmipower</b> believe the machine is up and functioning properly. The ping packet count and percent options are used to alleviate this problem. <b>Ipmipower</b> will monitor RMCP ping packets in packet count chunks. If <b>ipmipower</b> does not receive a response to greater than ping percent of those packets, <b>ipmipower</b> will assume the link to this node is bad and will not send power control operations to that node until the connection is determined to be reliable. This heuristic can be disabled by setting either the ping packet count or ping percent to 0. This feature is not used if ping interval is set to 0.</dd> 
<dt><b>--ping-consec-count</b>=<i>COUNT</i></dt> 
<dd>Specify the ping consecutive count. This is another heuristic used to determine if a node should be considered discovered, undiscovered, or with a bad connection. If a valid RMCP pong response was received for the last COUNT ping packets, a node will be considered discovered, regardless of other heuristics listed above. Defaults to 5. This heuristic can be disabled by setting this value to 0. This feature is not used if other ping features described above are disabled.</dd>
</dl> <h2>HOSTRANGED OPTIONS</h2>
<p>The following options manipulate hostranged output. See HOSTRANGED SUPPORT below for additional information on hostranges.</p>
<dl> 
<dt><b>-B</b>, <b>--buffer-output</b></dt> 
<dd>Buffer hostranged output. For each node, buffer standard output until the node has completed its IPMI operation. When specifying this option, data may appear to output slower to the user since the the entire IPMI operation must complete before any data can be output. See HOSTRANGED SUPPORT below for additional information.</dd> 
<dt><b>-C</b>, <b>--consolidate-output</b></dt> 
<dd>Consolidate hostranged output. The complete standard output from every node specified will be consolidated so that nodes with identical output are not output twice. A header will list those nodes with the consolidated output. When this option is specified, no output can be seen until the IPMI operations to all nodes has completed. If the user breaks out of the program early, all currently consolidated output will be dumped. See HOSTRANGED SUPPORT below for additional information.</dd> 
<dt><b>-F</b> <i>NUM</i>, <b>--fanout</b>=<i>NUM</i></dt> 
<dd>Specify multiple host fanout. Indicates the maximum number of power control operations that can be executed in parallel.</dd> 
<dt><b>-E</b>, <b>--eliminate</b></dt> 
<dd>Eliminate hosts determined as undetected by <b>ipmidetect.</b> This attempts to remove the common issue of hostranged execution timing out due to several nodes being removed from service in a large cluster. The <b>ipmidetectd</b> daemon must be running on the node executing the command.</dd> 
<dt><b>--always-prefix</b></dt> 
<dd>Always prefix output, even if only one host is specified or communicating in-band. This option is primarily useful for scripting purposes. Option will be ignored if specified with the <b>-C</b> option.</dd>
</dl> <h2>INTERACTIVE COMMANDS</h2>
<p><b>Ipmipower</b> provides the following interactive commands at the ipmipower&gt; prompt. Before any power commands (on, off, cycle, reset, stat, pulse, or soft) can be used, hostnames must be configured into <b>ipmipower,</b> either through the command prompt or the hostname command below. The parameters and options to the commands below mirror their appropriate command line options.</p>
<dl> 
<dt><b>hostname</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Specify a new set of hosts. No input to unconfigure all hosts.</dd> 
<dt><b>username</b> <i>[USERNAME]</i></dt> 
<dd>Specify a new username. No input for null username.</dd> 
<dt><b>password</b> <i>[PASSWORD]</i></dt> 
<dd>Specify a new password. No input for null password.</dd> 
<dt><b>k_g</b> <i>[K_G]</i></dt> 
<dd>Specify a new K_g BMC Key. No input for null key. Prefix with '0x' to enter a key in hexadecimal</dd> 
<dt><b>ipmi-version</b> <i>IPMIVERSION</i></dt> 
<dd>Specify the ipmi version to use.</dd> 
<dt><b>session-timeout</b> <i>MILLISECONDS</i></dt> 
<dd>Specify a new session timeout length.</dd> 
<dt><b>retransmission-timeout</b> <i>MILLISECONDS</i></dt> 
<dd>Specify a new retransmiision timeout length.</dd> 
<dt><b>authentication-type</b> <i>AUTHENTICATION-TYPE</i></dt> 
<dd>Specify the authentication type to use.</dd> 
<dt><b>cipher-suite-id</b> <i>CIPHER-SUITE-ID</i></dt> 
<dd>Specify the cipher suite id to use.</dd> 
<dt><b>privilege-level</b> <i>PRIVILEGE-LEVEL</i></dt> 
<dd>Specify the privilege level to use.</dd> 
<dt><b>workaround-flags</b> <i>WORKAROUNDS</i></dt> 
<dd>Specify workaround flags.</dd> 
<dt><b>debug</b> <i>[on|off]</i></dt> 
<dd>Toggle debug output.</dd> 
<dt><b>on</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Turn on all configured hosts or specified hosts.</dd> 
<dt><b>off</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Turn off all configured hosts or specified hosts.</dd> 
<dt><b>cycle</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Power cycle all configured hosts or specified hosts.</dd> 
<dt><b>reset</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Reset all configured hosts or specified hosts.</dd> 
<dt><b>stat</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Query power status for all configured hosts or specified hosts.</dd> 
<dt><b>pulse</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Pulse diagnostic interrupt all configured hosts or specified hosts.</dd> 
<dt><b>soft</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Initiate a soft-shutdown for all configured hosts or specified hosts.</dd> 
<dt><b>identify-on</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Turn on physical system identification.</dd> 
<dt><b>identify-off</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Turn off physical system identification.</dd> 
<dt><b>identify-status</b> <i>[IPMIHOST(s)]</i></dt> 
<dd>Query physical system identification status.</dd> 
<dt><b>on-if-off</b> <i>[on|off]</i></dt> 
<dd>Toggle on-if-off functionality.</dd> 
<dt><b>wait-until-on</b> <i>[on|off]</i></dt> 
<dd>Toggle wait-until-on functionality.</dd> 
<dt><b>wait-until-off</b> <i>[on|off]</i></dt> 
<dd>Toggle wait-until-off functionality.</dd> 
<dt><b>retransmission-wait-timeout</b> <i>MILLISECONDS</i></dt> 
<dd>Specify a new retransmission wait timeout length.</dd> 
<dt><b>retransmission-backoff-count</b> <i>COUNT</i></dt> 
<dd>Specify a new retransmission backoff count.</dd> 
<dt><b>ping-interval</b> <i>MILLISECONDS</i></dt> 
<dd>Specify a new ping interval length.</dd> 
<dt><b>ping-timeout</b> <i>MILLISECONDS</i></dt> 
<dd>Specify a new ping timeout length.</dd> 
<dt><b>ping-packet-count</b> <i>COUNT</i></dt> 
<dd>Specify a new ping packet count.</dd> 
<dt><b>ping-percent</b> <i>PERCENT</i></dt> 
<dd>Specify a new ping percent.</dd> 
<dt><b>ping-consec-count</b> <i>COUNT</i></dt> 
<dd>Specify a new ping consec count.</dd> 
<dt><b>buffer-output</b> <i>[on|off]</i></dt> 
<dd>Toggle buffer-output functionality.</dd> 
<dt><b>consolidate-output</b> <i>[on|off]</i></dt> 
<dd>Toggle consolidate-output functionality.</dd> 
<dt><b>fanout</b> <i>COUNT</i></dt> 
<dd>Specify a fanout.</dd> 
<dt><b>always-prefix</b> <i>[on|off]</i></dt> 
<dd>Toggle always-prefix functionality.</dd> 
<dt><b>help</b></dt> 
<dd>Output help menu.</dd> 
<dt><b>version</b></dt> 
<dd>Output version.</dd> 
<dt><b>config</b></dt> 
<dd>Output the current configuration.</dd> 
<dt><b>quit</b></dt> 
<dd>Quit program.</dd>
</dl> <h2>OEM POWER EXTENSIONS</h2>
<p>Some motherboards include IPMI OEM extensions for alternate power control mechanisms. For example, these power control mechanisms may allow you to power control a sub-device within the system rather than the entire system itself.</p>
<p>By specifying an OEM power type via <b>--oem-power-type</b> on the command line or <b><a href="/docs/linux/man/5-freeipmi-conf/">freeipmi.conf</a>(5),</b> you can instruct <b>ipmipower</b> to execute alternate power control implementations over the standard ones. Depending on the OEM extension, some power control commands may no longer be available. For example, an OEM extension may allow <b>on</b> but not <b>cycle</b>. Specific <b>ipmipower</b> options may not longer function either.</p>
<p>Some OEM extensions may require additional arguments for their power control action, such as a sub-device identifier. Additional arguments can be provided by appending a plus sign ('+') and the extra information to the end of the hostname. This can be done on the command line or in interactive mode. For example, the hostname <i>mynode+18</i> would indicate the power control operation should be sent to the host <i>mynode</i>, and <i>18</i> is the identifier of a possible sub-device to be power controlled. The <i>--consolidate-output</i> option is commonly disabled when using an OEM power control that requires extra arguments.</p>
<p>Because OEM power control may involve subtypes, it is possible a user may wish to power control multiple sub-devices on the same host. For example, you might specify the hosts <i>mynode+1,mynode+2</i>, indicating to power control subdevice 1 and 2 on <i>mynode</i>. Because many BMCs cannot handle multiple IPMI sessions, power control operations to the same host will be serialized internally by <b>ipmipower.</b></p>
<p>The following are the current OEM power types available, along with information on the systems they work with and the power control operations available.</p>
<dl> 
<dt><b>C410X</b></dt> 
<dd>This OEM power type supports the power control of PCIe slots on Dell Poweredge C410x systems. It supports <b>on</b>, <b>off</b>, and <b>stat</b>. The PCIe slot number ranges from 1-16 and must always be specified when attempting to power control with this extension. For example, the hostname <i>mynode+2</i> would inform <b>ipmipower</b> to operate on slot number <i>2</i> on <i>mynode</i>. The C410x appears to have difficulty handling new slot power control requests until prior ones have completed. Users may wish to strongly consider using the <b>--wait-until-on</b> and <b>--wait-until-off</b> options if multiple slots will be power controlled in short succession.</dd> 
<dt><b>NONE</b></dt> 
<dd>This informs <b>ipmipower</b> that no OEM power type extension is to be used and standard IPMI power control is used. This is the default.</dd>
</dl> <h2>HOSTRANGED SUPPORT</h2>
<p>Multiple hosts can be input either as an explicit comma separated lists of hosts or a range of hostnames in the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc. The later form should not be confused with regular expression character classes (also denoted by []). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.</p>
<p>This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].</p>
<p>Some examples of range usage follow:</p>
<pre>    foo[01-05] instead of foo01,foo02,foo03,foo04,foo05
    foo[7,9-10] instead of foo7,foo9,foo10
    foo[0-3] instead of foo0,foo1,foo2,foo3</pre>
<p>As a reminder to the reader, some shells will interpret brackets ([ and ]) for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes.</p>
<p>When multiple hosts are specified by the user, a socket will be created for each host and polled on, effectively allowing communication to all hosts in parallel. This will allow communication to large numbers of nodes far more quickly than if done in serial. The <b>-F</b> option can configure the number of nodes that can be communicated with in parallel at the same time.</p>
<p>By default, standard output from each node specified will be output with the hostname prepended to each line. Although this output is readable in many situations, it may be difficult to read in other situations. For example, output from multiple nodes may be mixed together. The <b>-B</b> and <b>-C</b> options can be used to change this default.</p> <h2>EXAMPLES</h2>
<p>Determine the power status of foo[0-2] with null username and password <br/> ipmipower -h foo[0-2] --stat</p>
<p>Determine the power status of foo[0-2] with non-null username and password <br/> ipmipower -h foo[0-2] -u foo -p bar --stat</p>
<p>Hard reset nodes foo[0-2] with non-null username and password <br/> ipmipower -h foo[0-2] -u foo -p bar --reset</p> <h2>GENERAL TROUBLESHOOTING</h2>
<p>Most often, IPMI problems are due to configuration problems.</p>
<p>IPMI over LAN problems involve a misconfiguration of the remote machine's BMC. Double check to make sure the following are configured properly in the remote machine's BMC: IP address, MAC address, subnet mask, username, user enablement, user privilege, password, LAN privilege, LAN enablement, and allowed authentication type(s). For IPMI 2.0 connections, double check to make sure the cipher suite privilege(s) and K_g key are configured properly. The <b>ipmi-config(8)</b> tool can be used to check and/or change these configuration settings.</p>
<p>In addition to the troubleshooting tips below, please see WORKAROUNDS below to also if there are any vendor specific bugs that have been discovered and worked around.</p>
<p>Listed below are many of the common issues for error messages. For additional support, please e-mail the &lt;freeipmi-users@gnu.org&gt; mailing list.</p>
<p>&quot;username invalid&quot; - The username entered (or a NULL username if none was entered) is not available on the remote machine. It may also be possible the remote BMC's username configuration is incorrect.</p>
<p>&quot;password invalid&quot; - The password entered (or a NULL password if none was entered) is not correct. It may also be possible the password for the user is not correctly configured on the remote BMC.</p>
<p>&quot;password verification timeout&quot; - Password verification has timed out. A &quot;password invalid&quot; error (described above) or a generic &quot;session timeout&quot; (described below) occurred. During this point in the protocol it cannot be differentiated which occurred.</p>
<p>&quot;k_g invalid&quot; - The K_g key entered (or a NULL K_g key if none was entered) is not correct. It may also be possible the K_g key is not correctly configured on the remote BMC.</p>
<p>&quot;privilege level insufficient&quot; - An IPMI command requires a higher user privilege than the one authenticated with. Please try to authenticate with a higher privilege. This may require authenticating to a different user which has a higher maximum privilege.</p>
<p>&quot;privilege level cannot be obtained for this user&quot; - The privilege level you are attempting to authenticate with is higher than the maximum allowed for this user. Please try again with a lower privilege. It may also be possible the maximum privilege level allowed for a user is not configured properly on the remote BMC.</p>
<p>&quot;authentication type unavailable for attempted privilege level&quot; - The authentication type you wish to authenticate with is not available for this privilege level. Please try again with an alternate authentication type or alternate privilege level. It may also be possible the available authentication types you can authenticate with are not correctly configured on the remote BMC.</p>
<p>&quot;cipher suite id unavailable&quot; - The cipher suite id you wish to authenticate with is not available on the remote BMC. Please try again with an alternate cipher suite id. It may also be possible the available cipher suite ids are not correctly configured on the remote BMC.</p>
<p>&quot;ipmi 2.0 unavailable&quot; - IPMI 2.0 was not discovered on the remote machine. Please try to use IPMI 1.5 instead.</p>
<p>&quot;connection timeout&quot; - Initial IPMI communication failed. A number of potential errors are possible, including an invalid hostname specified, an IPMI IP address cannot be resolved, IPMI is not enabled on the remote server, the network connection is bad, etc. Please verify configuration and connectivity.</p>
<p>&quot;session timeout&quot; - The IPMI session has timed out. Please reconnect. If this error occurs often, you may wish to increase the retransmission timeout. Some remote BMCs are considerably slower than others.</p>
<p>&quot;internal IPMI error&quot; - An IPMI error has occurred that FreeIPMI does not know how to handle. Please e-mail &lt;freeipmi-users@gnu.org&gt; to report the issue.</p> <h2>IPMIPOWER TROUBLESHOOTING</h2>
<p>When powering on a powered off machine, the client must have a means by which to resolve the MAC address of the remote machine's ethernet card. While most modern IPMI solutions support the ability to ARP and resolve addresses when the machine is powered off, some older machines do not. This is typically solved in one of two ways:</p>
<p>1) Enable gratuitous ARPs on the remote machine. The remote machine will send out a gratuitous ARP, which advertises the ethernet IP and MAC address so that other machines on the network this information their local ARP cache. For large clusters, this method is not recommended since gratuitous ARPs can flood the network with unnecessary traffic.</p>
<p>2) Permanently store the remote machine's MAC address in the local ARP cache. This is the more common approach on large clusters.</p>
<p>Other methods are listed in the IPMI specification.</p> <h2>WORKAROUNDS</h2>
<p>With so many different vendors implementing their own IPMI solutions, different vendors may implement their IPMI protocols incorrectly. The following describes a number of workarounds currently available to handle discovered compliance issues. When possible, workarounds have been implemented so they will be transparent to the user. However, some will require the user to specify a workaround be used via the -W option.</p>
<p>The hardware listed below may only indicate the hardware that a problem was discovered on. Newer versions of hardware may fix the problems indicated below. Similar machines from vendors may or may not exhibit the same problems. Different vendors may license their firmware from the same IPMI firmware developer, so it may be worthwhile to try workarounds listed below even if your motherboard is not listed.</p>
<p>If you believe your hardware has an additional compliance issue that needs a workaround to be implemented, please contact the FreeIPMI maintainers on &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p>
<p><i>authcap</i> - This workaround flag will skip early checks for username capabilities, authentication capabilities, and K_g support and allow IPMI authentication to succeed. It works around multiple issues in which the remote system does not properly report username capabilities, authentication capabilities, or K_g status. Those hitting this issue may see &quot;username invalid&quot;, &quot;authentication type unavailable for attempted privilege level&quot;, or &quot;k_g invalid&quot; errors. Issue observed on Asus P5M2/P5MT-R/RS162-E4/RX4, Intel SR1520ML/X38ML, and Sun Fire 2200/4150/4450 with ELOM.</p>
<p><i>nochecksumcheck</i> - This workaround flag will tell FreeIPMI to not check the checksums returned from IPMI command responses. It works around systems that return invalid checksums due to implementation errors, but the packet is otherwise valid. Users are cautioned on the use of this option, as it removes validation of packet integrity in a number of circumstances. However, it is unlikely to be an issue in most situations. Those hitting this issue may see &quot;connection timeout&quot;, &quot;session timeout&quot;, or &quot;password verification timeout&quot; errors. On IPMI 1.5 connections, the &quot;noauthcodecheck&quot; workaround may also needed too. Issue observed on Supermicro X9SCM-iiF, Supermicro X9DRi-F, and Supermicro X9DRFR.</p>
<p><i>idzero</i> - This workaround flag will allow empty session IDs to be accepted by the client. It works around IPMI sessions that report empty session IDs to the client. Those hitting this issue may see &quot;session timeout&quot; errors. Issue observed on Tyan S2882 with M3289 BMC.</p>
<p><i>unexpectedauth</i> - This workaround flag will allow unexpected non-null authcodes to be checked as though they were expected. It works around an issue when packets contain non-null authentication data when they should be null due to disabled per-message authentication. Those hitting this issue may see &quot;session timeout&quot; errors. Issue observed on Dell PowerEdge 2850,SC1425. Confirmed fixed on newer firmware.</p>
<p><i>forcepermsg</i> - This workaround flag will force per-message authentication to be used no matter what is advertised by the remote system. It works around an issue when per-message authentication is advertised as disabled on the remote system, but it is actually required for the protocol. Those hitting this issue may see &quot;session timeout&quot; errors. Issue observed on IBM eServer 325.</p>
<p><i>endianseq</i> - This workaround flag will flip the endian of the session sequence numbers to allow the session to continue properly. It works around IPMI 1.5 session sequence numbers that are the wrong endian. Those hitting this issue may see &quot;session timeout&quot; errors. Issue observed on some Sun ILOM 1.0/2.0 (depends on service processor endian).</p>
<p><i>noauthcodecheck</i> - This workaround flag will tell FreeIPMI to not check the authentication codes returned from IPMI 1.5 command responses. It works around systems that return invalid authentication codes due to hashing or implementation errors. Users are cautioned on the use of this option, as it removes an authentication check verifying the validity of a packet. However, in most organizations, this is unlikely to be a security issue. Those hitting this issue may see &quot;connection timeout&quot;, &quot;session timeout&quot;, or &quot;password verification timeout&quot; errors. Issue observed on Xyratex FB-H8-SRAY, Intel Windmill, Quanta Winterfell, and Wiwynn Windmill.</p>
<p><i>intel20</i> - This workaround flag will work around several Intel IPMI 2.0 authentication issues. The issues covered include padding of usernames, and password truncation if the authentication algorithm is HMAC-MD5-128. Those hitting this issue may see &quot;username invalid&quot;, &quot;password invalid&quot;, or &quot;k_g invalid&quot; errors. Issue observed on Intel SE7520AF2 with Intel Server Management Module (Professional Edition).</p>
<p><i>supermicro20</i> - This workaround flag will work around several Supermicro IPMI 2.0 authentication issues on motherboards w/ Peppercon IPMI firmware. The issues covered include handling invalid length authentication codes. Those hitting this issue may see &quot;password invalid&quot; errors. Issue observed on Supermicro H8QME with SIMSO daughter card. Confirmed fixed on newerver firmware.</p>
<p><i>sun20</i> - This workaround flag will work work around several Sun IPMI 2.0 authentication issues. The issues covered include invalid lengthed hash keys, improperly hashed keys, and invalid cipher suite records. Those hitting this issue may see &quot;password invalid&quot; or &quot;bmc error&quot; errors. Issue observed on Sun Fire 4100/4200/4500 with ILOM. This workaround automatically includes the &quot;opensesspriv&quot; workaround.</p>
<p><i>opensesspriv</i> - This workaround flag will slightly alter FreeIPMI's IPMI 2.0 connection protocol to workaround an invalid hashing algorithm used by the remote system. The privilege level sent during the Open Session stage of an IPMI 2.0 connection is used for hashing keys instead of the privilege level sent during the RAKP1 connection stage. Those hitting this issue may see &quot;password invalid&quot;, &quot;k_g invalid&quot;, &quot;bad rmcpplus status code&quot;, or &quot;privilege level cannot be obtained for this user&quot; errors. Issue observed on Sun Fire 4100/4200/4500 with ILOM, Inventec 5441/Dell Xanadu II, Supermicro X8DTH, Supermicro X8DTG, Intel S5500WBV/Penguin Relion 700, Intel S2600JF/Appro 512X, Quanta QSSC-S4R/Appro GB812X-CN, Dell C5220, and the OpenIPMI software BMC. This workaround is automatically triggered with the &quot;sun20&quot; workaround.</p>
<p><i>integritycheckvalue</i> - This workaround flag will work around an invalid integrity check value during an IPMI 2.0 session establishment when using Cipher Suite ID 0. The integrity check value should be 0 length, however the remote motherboard responds with a non-empty field. Those hitting this issue may see &quot;k_g invalid&quot; errors. Issue observed on Supermicro X8DTG, Supermicro X8DTU, and Intel S5500WBV/Penguin Relion 700, and Intel S2600JF/Appro 512X.</p>
<p><i>ipmiping</i> - This workaround option will inform <b>ipmipower</b> to use IPMI based ping packets instead of RMCP ping packets. Some motherboards have been observed to not implement RMCP ping/pong support despite being required by the IPMI specification. Those hitting this issue may see &quot;not discovered&quot; errors in shell mode. Issue observed on Intel M50FCP, Intel Windmill, Quanta Winterfell, and Wiwynn Windmill.</p>
<p>No IPMI 1.5 Support - Some motherboards that support IPMI 2.0 have been found to not support IPMI 1.5. Those hitting this issue may see &quot;ipmi 2.0 unavailable&quot; or &quot;connection timeout&quot; errors. This issue can be worked around by using IPMI 2.0 instead of IPMI 1.5 by specifying <b>--driver-type</b>=<i>LAN_2_0</i>. Issue observed on a number of HP and Supermicro motherboards.</p> <h2>DIAGNOSTICS</h2>
<p>Upon successful execution, exit status is 0. On error, exit status is 1.</p>
<p>If multiple hosts are specified for communication, the exit status is 0 if and only if all targets successfully execute. Otherwise the exit status is 1.</p>
<p>When operating in interactive mode, the exit value will be based on the last power operation executed.</p> <h2>KNOWN ISSUES</h2>
<p>On older operating systems, if you input your username, password, and other potentially security relevant information on the command line, this information may be discovered by other users when using tools like the <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b> command or looking in the /proc file system. It is generally more secure to input password information with options like the -P or -K options. Configuring security relevant information in the FreeIPMI configuration file would also be an appropriate way to hide this information.</p>
<p>In order to prevent brute force attacks, some BMCs will temporarily &quot;lock up&quot; after a number of remote authentication errors. You may need to wait awhile in order to this temporary &quot;lock up&quot; to pass before you may authenticate again.</p>
<p>IPMI specifications do not require BMCs to perform a power control operation before returning a completion code to the caller. Therefore, it is possible for <b>ipmipower</b> to return power status queries opposite of what you are expecting. For example, if a &quot;power off&quot; operation is performed, a BMC may return a successful completion code to <b>ipmipower</b> before the &quot;power off&quot; operation is actually performed. Subsequent power status queries may return &quot;on&quot; for several seconds, until the BMC actually performs the &quot;power off&quot; operation.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2015 Lawrence Livermore National Security, LLC. <br/> Copyright (C) 2003-2007 The Regents of the University of California.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-freeipmi-conf/">freeipmi.conf</a>(5), <a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7), ipmi-config(8), <a href="/docs/linux/man/8-ipmi-oem/">ipmi-oem</a>(8)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
