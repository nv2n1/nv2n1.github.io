---
title: "ipmi-sel(8)"
name: "ipmi-sel"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipmi-sel/"
description: "ipmi-sel – display SEL entries"
---

<p>ipmi-sel – display SEL entries</p> <h2>SYNOPSIS</h2>
<pre><code>ipmi-sel [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ipmi-sel</b> is used to view and manage System Event Log (SEL) entries. SEL records store system event information and may be useful for debugging problems. <b>Ipmi-sel</b> does not inform the user if an event is particularly good or bad, just that the event occurred. Users may wish to use the <b>--output-event-state</b> option to output the analyzed state.</p>
<p>Listed below are general IPMI options, tool specific options, trouble shooting information, workaround information, examples, and known issues. For a general introduction to FreeIPMI please see <b><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7).</b> To perform some advanced SEL management, please see <b><a href="/docs/linux/man/8-bmc-device/">bmc-device</a>(8).</b></p> <h2>GENERAL OPTIONS</h2>
<p>The following options are general options for configuring IPMI communication and executing general tool commands.</p>
<dl> 
<dt><b>-D</b> <i>IPMIDRIVER</i>, <b>--driver-type</b>=<i>IPMIDRIVER</i></dt> 
<dd>Specify the driver type to use instead of doing an auto selection. The currently available outofband drivers are LAN and LAN_2_0, which perform IPMI 1.5 and IPMI 2.0 respectively. The currently available inband drivers are KCS, SSIF, OPENIPMI, SUNBMC, and INTELDCMI.</dd> 
<dt><b>--disable-auto-probe</b></dt> 
<dd>Do not probe in-band IPMI devices for default settings.</dd> 
<dt><b>--driver-address</b>=<i>DRIVER-ADDRESS</i></dt> 
<dd>Specify the in-band driver address to be used instead of the probed value. <i>DRIVER-ADDRESS</i> should be prefixed with &quot;0x&quot; for a hex value and '0' for an octal value.</dd> 
<dt><b>--driver-device</b>=<i>DEVICE</i></dt> 
<dd>Specify the in-band driver device path to be used instead of the probed path.</dd> 
<dt><b>--register-spacing</b>=<i>REGISTER-SPACING</i></dt> 
<dd>Specify the in-band driver register spacing instead of the probed value. Argument is in bytes (i.e. 32bit register spacing = 4)</dd> 
<dt><b>--target-channel-number</b>=<i>CHANNEL-NUMBER</i></dt> 
<dd>Specify the in-band driver target channel number to send IPMI requests to.</dd> 
<dt><b>--target-slave-address</b>=<i>SLAVE-ADDRESS</i></dt> 
<dd>Specify the in-band driver target slave number to send IPMI requests to.</dd> 
<dt><b>-h</b> <i>IPMIHOST1,IPMIHOST2,...</i>, <b>--hostname</b>=<i>IPMIHOST1[:PORT],IPMIHOST2[:PORT],...</i></dt> 
<dd>Specify the remote host(s) to communicate with. Multiple hostnames may be separated by comma or may be specified in a range format; see HOSTRANGED SUPPORT below. An optional port can be specified with each host, which may be useful in port forwarding or similar situations. If specifying an IPv6 address and port, use the format [ADDRESS]:PORT.</dd> 
<dt><b>-u</b> <i>USERNAME</i>, <b>--username</b>=<i>USERNAME</i></dt> 
<dd>Specify the username to use when authenticating with the remote host. If not specified, a null (i.e. anonymous) username is assumed. The user must have atleast USER privileges in order for this tool to operate fully.</dd> 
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
<dd>Specify the packet retransmission timeout in milliseconds. Defaults to 1000 milliseconds (1 second) if not specified. The retransmission timeout cannot be larger than the session timeout.</dd> 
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
</dl> <h2>IPMI-SEL OPTIONS</h2>
<p>The following options are specific to <b>ipmi-sel.</b></p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Output verbose output. This option will output event direction. Event direction may be useful to differentiate severity between some events. For example, some motherboards may issue an event both when a temperature exceeds a threshold and when it goes back down below it.</dd> 
<dt><b>-vv</b></dt> 
<dd>Output very verbose output. This option will output additional information than verbose output. Most notably it will output additional hex codes to given information on ambiguous SEL entries, such as OEM codes. For example, it will output Generator ID hex codes for sensors without names, event type codes for OEM events, and record types for OEM records. This information may be useful if you are writing a parser outside of <b>ipmi-sel</b> to interpret OEM information.</dd> 
<dt><b>-i</b>, <b>--info</b></dt> 
<dd>Show general information about the SEL.</dd> 
<dt><b>--display</b>=<i>RECORD-IDS-LIST</i></dt> 
<dd>Display SEL records by record id. Accepts space or comma separated lists.</dd> 
<dt><b>--exclude-display</b>=<i>RECORD-IDS-LIST</i></dt> 
<dd>Exclude display of SEL records by record id. Accepts space or comma separated lists.</dd> 
<dt><b>--display-range</b>=<i>START-END</i></dt> 
<dd>Display SEL records from record id START to END.</dd> 
<dt><b>--exclude-display-range</b>=<i>START-END</i></dt> 
<dd>Exclude display of SEL records from record id START to END.</dd> 
<dt><b>--date-range</b>=<i>DATE-DATE</i></dt> 
<dd>Display SEL records with events occurring in the specified date range. Dates may be specified in MM/DD/YYYY, MM-DD-YYYY or the ISO 8601 YYYY-MM-DDTHH:MM:SS format. For the non ISO 8601 formats, the month may be specified as a numeral or its abbreviated string name. The current local system time can be specified with &quot;now&quot;. Note that non-timestamped records will not be displayed automatically because they do not possess a timestamp.</dd> 
<dt><b>--exclude-date-range</b>=<i>DATE-DATE</i></dt> 
<dd>Exclude display of SEL records with events occurring in the specified date range. Dates may be specified in MM/DD/YYYY, MM-DD-YYYY or the ISO 8601 YYYY-MM-DDTHH:MM:SS format. For the non ISO 8601 formats, the month may be specified as a numeral or its abbreviated string name. The current local system time can be specified with &quot;now&quot;. Note that non-timestamped records will be displayed automatically because they do not possess a timestamp.</dd> 
<dt><b>-t</b> <i>SENSOR-TYPE-LIST</i>, <b>--sensor-types</b>=<i>SENSOR-TYPE-LIST</i></dt> 
<dd>Specify sensor types to show SEL events for. Multiple types can be separated by commas or spaces. A special command line type of &quot;all&quot;, will indicate all types should be shown (may be useful for overriding configured defaults). Users may specify sensor types by string (see <b>--list-sensor-types</b> below) or by number (decimal or hex).</dd> 
<dt><b>-T</b> <i>SENSOR-TYPE-LIST</i>, <b>--exclude-sensor-types</b>=<i>SENSOR-TYPE-LIST</i></dt> 
<dd>Specify sensor types to not show SEL events for. Multiple types can be separated by commas or spaces. A special command line type of &quot;none&quot;, will indicate no types should be excluded (may be useful for overriding configured defaults). Users may specify sensor types by string (see <b>--list-sensor-types</b> below) or by number (decimal or hex).</dd> 
<dt><b>-L</b>, <b>--list-sensor-types</b></dt> 
<dd>List sensor types.</dd> 
<dt><b>--tail</b>=<i>count</i></dt> 
<dd>Display approximately the last <i>count</i> SEL records. The display count is calculated by approximating the record ids of the last SEL records. It's correctness depends highly on the SEL implementation by the vendor.</dd> 
<dt><b>--clear</b></dt> 
<dd>Clear SEL.</dd> 
<dt><b>--post-clear</b></dt> 
<dd>Identical to <b>--clear</b>, except the SEL clearing will be performed after SEL event records are displayed. This option is useful for scripting if users intend to log SEL events to another log, then immediately clear SEL. Unlike calling <b>--clear</b> in another execution of <b>ipmi-sel,</b> this option will use SEL reservations to notify the user if a SEL change has occurred while displaying and clearing the SEL. This can protect users from a race, where a new SEL event is unknowingly generated before clearing the SEL. Note that SEL reservations are optionally implemented by vendors and may not be available on all machines.</dd> 
<dt><b>--delete</b>=<i>RECORD-IDS-LIST</i></dt> 
<dd>Delete records by record id in the SEL. Accepts space or comma separated lists.</dd> 
<dt><b>--delete-range</b>=<i>START-END</i></dt> 
<dd>Delete record ids from START to END in the SEL.</dd> 
<dt><b>--system-event-only</b></dt> 
<dd>Output only system event records (i.e. don't output OEM records).</dd> 
<dt><b>--oem-event-only</b></dt> 
<dd>Output only OEM event records (i.e. don't output system event records).</dd> 
<dt><b>--output-manufacturer-id</b></dt> 
<dd>For OEM SEL record types, output the manufacturer ID along with event data when available.</dd> 
<dt><b>--output-event-state</b></dt> 
<dd>Output event state in output. This will add an additional output reporting if an event should be viewed as NOMINAL, WARNING, or CRITICAL. The event state is an interpreted value based on the configuration file /etc/freeipmi//freeipmi_interpret_sel.conf and the event direction. See <b><a href="/docs/linux/man/5-freeipmi_interpret_sel-conf/">freeipmi_interpret_sel.conf</a>(5)</b> for more information.</dd> 
<dt><b>--event-state-config-file</b>=<i>FILE</i></dt> 
<dd>Specify an alternate event state configuration file. Option ignored if <b>--output-event-state</b> not specified.</dd> 
<dt><b>--hex-dump</b></dt> 
<dd>Hex-dump SEL entries.</dd> 
<dt><b>--interpret-oem-data</b></dt> 
<dd>Attempt to interpret OEM data, such as event data, sensor readings, or general extra info, etc. If an OEM interpretation is not available, the default output will be generated. Correctness of OEM interpretations cannot be guaranteed due to potential changes OEM vendors may make in products, firmware, etc. See OEM INTERPRETATION below for confirmed supported motherboard interpretations.</dd> 
<dt><b>--output-oem-event-strings</b></dt> 
<dd>Some motherboards support an IPMI OEM extension that returns the string output for a system event. Such string output may be beneficial for determining the meaning behind OEM specific events. This option will use the OEM event string to describe all system events in the <b>ipmi-sel</b> output. This option differs from <i>--interpret-oem-data</i> option in that all system events will output the vendor supplied event string, not just events that are OEM specific. The event string may be very different from the normal FreeIPMI event string output. If an OEM event strings is not available, the default output will be output. This option is confirmed to work for Fujitsu iRMC S1 and iRMC S2 systems.</dd> 
<dt><b>--entity-sensor-names</b></dt> 
<dd>Output sensor names prefixed with their entity id and instance number when appropriate. This may be necessary on some motherboards to help identify what sensors are referencing. For example, a motherboard may have multiple sensors named 'TEMP'. The entity id and instance number may help clarify which sensor refers to &quot;Processor 1&quot; vs. &quot;Processor 2&quot;.</dd> 
<dt><b>--no-sensor-type-output</b></dt> 
<dd>Do not show sensor type output for each entry. On many systems, the sensor type is redundant to the name of the sensor. This can especially be true if <b>--entity-sensor-names</b> is specified. If the sensor name is sufficient, or if the sensor type is of no interest to the user, this option can be specified to condense output.</dd> 
<dt><b>--comma-separated-output</b></dt> 
<dd>Output fields in comma separated format.</dd> 
<dt><b>--no-header-output</b></dt> 
<dd>Do not output column headers. May be useful in scripting.</dd> 
<dt><b>--non-abbreviated-units</b></dt> 
<dd>Output non-abbreviated units (e.g. 'Amps' instead of 'A'). May aid in disambiguation of units (e.g. 'C' for Celsius or Coulombs).</dd> 
<dt><b>--legacy-output</b></dt> 
<dd>Output in legacy format. Newer options may not be applicable to legacy output.</dd>
</dl> <h2>SDR CACHE OPTIONS</h2>
<p>This tool requires access to the sensor data repository (SDR) cache for general operation. By default, SDR data will be downloaded and cached on the local machine. The following options apply to the SDR cache.</p>
<dl> 
<dt><b>--flush-cache</b></dt> 
<dd>Flush a cached version of the sensor data repository (SDR) cache. The SDR is typically cached for faster subsequent access. However, it may need to be flushed and re-generated if the SDR has been updated on a system.</dd> 
<dt><b>--quiet-cache</b></dt> 
<dd>Do not output information about cache creation/deletion. May be useful in scripting.</dd> 
<dt><b>--sdr-cache-recreate</b></dt> 
<dd>If the SDR cache is out of date or invalid, automatically recreate the sensor data repository (SDR) cache. This option may be useful for scripting purposes.</dd> 
<dt><b>--sdr-cache-file</b>=<i>FILE</i></dt> 
<dd>Specify a specific sensor data repository (SDR) cache file to be stored or read from. If this option is used when multiple hosts are specified, the same SDR cache file will be used for all hosts.</dd> 
<dt><b>--sdr-cache-directory</b>=<i>DIRECTORY</i></dt> 
<dd>Specify an alternate directory for sensor data repository (SDR) caches to be stored or read from. Defaults to the home directory if not specified.</dd> 
<dt><b>--ignore-sdr-cache</b></dt> 
<dd>Ignore SDR cache related processing. May lead to incomplete or less useful information being output, however it will allow functionality for systems without SDRs or when the correct SDR cannot be loaded.</dd>
</dl> <h2>TIME OPTIONS</h2>
<p>By IPMI definition, all IPMI times and timestamps are stored in localtime. However, in many situations, the timestamps will not be stored in localtime. Whether or not a system truly stored the timestamps in localtime varies on many factors, such as the vendor, BIOS, and operating system. The following options will allow the user to adjust the interpretation of the stored timestamps and how they should be output.</p>
<dl> 
<dt><b>--utc-to-localtime</b></dt> 
<dd>Assume all times are reported in UTC time and convert the time to localtime before being output.</dd> 
<dt><b>--localtime-to-utc</b></dt> 
<dd>Convert all localtime timestamps to UTC before being output.</dd> 
<dt><b>--utc-offset</b>=<i>SECONDS</i></dt> 
<dd>Specify a specific UTC offset in seconds to be added to timestamps. Value can range from -86400 to 86400 seconds. Defaults to 0.</dd>
</dl> <h2>HOSTRANGED OPTIONS</h2>
<p>The following options manipulate hostranged output. See HOSTRANGED SUPPORT below for additional information on hostranges.</p>
<dl> 
<dt><b>-B</b>, <b>--buffer-output</b></dt> 
<dd>Buffer hostranged output. For each node, buffer standard output until the node has completed its IPMI operation. When specifying this option, data may appear to output slower to the user since the the entire IPMI operation must complete before any data can be output. See HOSTRANGED SUPPORT below for additional information.</dd> 
<dt><b>-C</b>, <b>--consolidate-output</b></dt> 
<dd>Consolidate hostranged output. The complete standard output from every node specified will be consolidated so that nodes with identical output are not output twice. A header will list those nodes with the consolidated output. When this option is specified, no output can be seen until the IPMI operations to all nodes has completed. If the user breaks out of the program early, all currently consolidated output will be dumped. See HOSTRANGED SUPPORT below for additional information.</dd> 
<dt><b>-F</b> <i>NUM</i>, <b>--fanout</b>=<i>NUM</i></dt> 
<dd>Specify multiple host fanout. A &quot;sliding window&quot; (or fanout) algorithm is used for parallel IPMI communication so that slower nodes or timed out nodes will not impede parallel communication. The maximum number of threads available at the same time is limited by the fanout. The default is 64.</dd> 
<dt><b>-E</b>, <b>--eliminate</b></dt> 
<dd>Eliminate hosts determined as undetected by <b>ipmidetect.</b> This attempts to remove the common issue of hostranged execution timing out due to several nodes being removed from service in a large cluster. The <b>ipmidetectd</b> daemon must be running on the node executing the command.</dd> 
<dt><b>--always-prefix</b></dt> 
<dd>Always prefix output, even if only one host is specified or communicating in-band. This option is primarily useful for scripting purposes. Option will be ignored if specified with the <b>-C</b> option.</dd>
</dl> <h2>HOSTRANGED SUPPORT</h2>
<p>Multiple hosts can be input either as an explicit comma separated lists of hosts or a range of hostnames in the general form: prefix[n-m,l-k,...], where n &lt; m and l &lt; k, etc. The later form should not be confused with regular expression character classes (also denoted by []). For example, foo[19] does not represent foo1 or foo9, but rather represents a degenerate range: foo19.</p>
<p>This range syntax is meant only as a convenience on clusters with a prefixNN naming convention and specification of ranges should not be considered necessary -- the list foo1,foo9 could be specified as such, or by the range foo[1,9].</p>
<p>Some examples of range usage follow:</p>
<pre>    foo[01-05] instead of foo01,foo02,foo03,foo04,foo05
    foo[7,9-10] instead of foo7,foo9,foo10
    foo[0-3] instead of foo0,foo1,foo2,foo3</pre>
<p>As a reminder to the reader, some shells will interpret brackets ([ and ]) for pattern matching. Depending on your shell, it may be necessary to enclose ranged lists within quotes.</p>
<p>When multiple hosts are specified by the user, a thread will be executed for each host in parallel up to the configured fanout (which can be adjusted via the <b>-F</b> option). This will allow communication to large numbers of nodes far more quickly than if done in serial.</p>
<p>By default, standard output from each node specified will be output with the hostname prepended to each line. Although this output is readable in many situations, it may be difficult to read in other situations. For example, output from multiple nodes may be mixed together. The <b>-B</b> and <b>-C</b> options can be used to change this default.</p>
<p>In-band IPMI Communication will be used when the host &quot;localhost&quot; is specified. This allows the user to add the localhost into the hostranged output.</p> <h2>GENERAL TROUBLESHOOTING</h2>
<p>Most often, IPMI problems are due to configuration problems.</p>
<p>IPMI over LAN problems involve a misconfiguration of the remote machine's BMC. Double check to make sure the following are configured properly in the remote machine's BMC: IP address, MAC address, subnet mask, username, user enablement, user privilege, password, LAN privilege, LAN enablement, and allowed authentication type(s). For IPMI 2.0 connections, double check to make sure the cipher suite privilege(s) and K_g key are configured properly. The <b>ipmi-config(8)</b> tool can be used to check and/or change these configuration settings.</p>
<p>Inband IPMI problems are typically caused by improperly configured drivers or non-standard BMCs.</p>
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
<p>&quot;device not found&quot; - The specified device could not be found. Please check configuration or inputs and try again.</p>
<p>&quot;driver timeout&quot; - Communication with the driver or device has timed out. Please try again.</p>
<p>&quot;message timeout&quot; - Communication with the driver or device has timed out. Please try again.</p>
<p>&quot;BMC busy&quot; - The BMC is currently busy. It may be processing information or have too many simultaneous sessions to manage. Please wait and try again.</p>
<p>&quot;could not find inband device&quot; - An inband device could not be found. Please check configuration or specify specific device or driver on the command line.</p>
<p>&quot;driver timeout&quot; - The inband driver has timed out communicating to the local BMC or service processor. The BMC or service processor may be busy or (worst case) possibly non-functioning.</p>
<p>&quot;internal IPMI error&quot; - An IPMI error has occurred that FreeIPMI does not know how to handle. Please e-mail &lt;freeipmi-users@gnu.org&gt; to report the issue.</p> <h2>IPMI-SEL TROUBLESHOOTING</h2>
<p>Some timestamps in the SEL may report a date of 1-Jan-1970, the epoch for SEL timestamps. This timestamp is not necessarily incorrect. It usually indicates a hardware event that occurred before a timestamp in firmware has been initialized. For example, certain hardware components will have their internal clocks reset during a power cycle.</p>
<p>However, if the internal clock of the SEL appears to be regularly incorrect, you may need to set the SEL time. This can be done using <b><a href="/docs/linux/man/8-bmc-device/">bmc-device</a>(8).</b></p>
<p>The following are common SEL related messages.</p>
<p>&quot;sel config file parse error&quot; - A parse error was found in the sel event interpretation configuration file. Please see <b><a href="/docs/linux/man/5-freeipmi_interpret_sel-conf/">freeipmi_interpret_sel.conf</a>(5).</b></p> <h2>WORKAROUNDS</h2>
<p>With so many different vendors implementing their own IPMI solutions, different vendors may implement their IPMI protocols incorrectly. The following describes a number of workarounds currently available to handle discovered compliance issues. When possible, workarounds have been implemented so they will be transparent to the user. However, some will require the user to specify a workaround be used via the -W option.</p>
<p>The hardware listed below may only indicate the hardware that a problem was discovered on. Newer versions of hardware may fix the problems indicated below. Similar machines from vendors may or may not exhibit the same problems. Different vendors may license their firmware from the same IPMI firmware developer, so it may be worthwhile to try workarounds listed below even if your motherboard is not listed.</p>
<p>If you believe your hardware has an additional compliance issue that needs a workaround to be implemented, please contact the FreeIPMI maintainers on &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p>
<p><i>assumeio</i> - This workaround flag will assume inband interfaces communicate with system I/O rather than being memory-mapped. This will work around systems that report invalid base addresses. Those hitting this issue may see &quot;device not supported&quot; or &quot;could not find inband device&quot; errors. Issue observed on HP ProLiant DL145 G1.</p>
<p><i>spinpoll</i> - This workaround flag will inform some inband drivers (most notably the KCS driver) to spin while polling rather than putting the process to sleep. This may significantly improve the wall clock running time of tools because an operating system scheduler's granularity may be much larger than the time it takes to perform a single IPMI message transaction. However, by spinning, your system may be performing less useful work by not contexting out the tool for a more useful task.</p>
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
<p><i>assumemaxsdrrecordcount</i> - This workaround will inform SDR reading to stop reading after a known maximum number of SDR records have been read. This will work around systems that have miss-implemented SDR reading functions. Those hitting this issue may see &quot;SDR record count invalid&quot; errors. Issue observed on unspecified Inspur motherboard.</p>
<p><i>assumesystemevent</i> - This workaround option will assume invalid SEL record types are system event records. Records may be formatted correctly but report invalid record types. Those hitting this issue may see &quot;Unknown SEL Record Type&quot; errors. Output may be unknown, pray for the best. This option is confirmed to work around compliances issues on HP DL 380 G5 motherboards.</p>
<p>No IPMI 1.5 Support - Some motherboards that support IPMI 2.0 have been found to not support IPMI 1.5. Those hitting this issue may see &quot;ipmi 2.0 unavailable&quot; or &quot;connection timeout&quot; errors. This issue can be worked around by using IPMI 2.0 instead of IPMI 1.5 by specifying <b>--driver-type</b>=<i>LAN_2_0</i>. Issue observed on a number of HP and Supermicro motherboards.</p> <h2>OEM INTERPRETATION</h2>
<p>The following motherboards are confirmed to have atleast some support by the <b>--interpret-oem-data</b> option. While highly probable the OEM data interpretations would work across other motherboards by the same manufacturer, there are no guarantees. Some of the motherboards below may be rebranded by vendors/distributors.</p>
<p>Dell Poweredge 2900, Dell Poweredge 2950, Dell Poweredge R610, Dell Poweredge R710, Fujitsu iRMC S1 and iRMC S2 systems, Gigabyte MD90-FS0-ZB, Gigabyte MG20-OP0-ZB/Penguin Computing Relgion X1904GT, Intel S5500WB/Penguin Computing Relion 700, Intel S2600JF/Appro 512X, Intel S2600GZ, Intel S2600WP, Intel S5000PAL, Intel Windmill, Intel S2600KP, Intel S2600KPR, Intel S2600WT2, Intel S2600WTT, Inventec 5441/Dell Xanadu II, Inventec 5442/Dell Xanadu III, Quanta S99Q/Dell FS12-TY, Quanta QSSC-S4R/Appro GB812X-CN, Quanta Winterfell, Sun X4140 Supermicro X7DBR-3, Supermicro X7DB8, Supermicro X8DTN, Supermicro X7SBI-LN4, Supermicro X8DTH, Supermicro X8DTG, Supermicro X8DTU, Supermicro X8DT3-LN4F, Supermicro X8DTU-6+, Supermicro X8DTL, Supermicro X8DTL-3F, Supermicro X8SIL-F, Supermicro X9SCL, Supermicro X9SCM, Supermicro X8DTN+-F, Supermicro X8SIE, Supermicro X9SCA-F-O, Supermicro H8DGU-F, Supermicro X9DRi-F, Supermicro X9DRI-LN4F+, Supermicro X9SPU-F-O, Supermicro X9SCM-iiF, Supermicro X10SLM-F, Wiwynn Windmill, Wistron/Dell Poweredge C6220.</p> <h2>EXAMPLES</h2>
<p><b># ipmi-sel</b></p>
<p>Show all SEL records on the local machine.</p>
<p><b># ipmi-sel -h ahost -u myusername -p mypassword</b></p>
<p>Show all SEL records of a remote machine using IPMI over LAN.</p>
<p><b># ipmi-sel -h mycluster[0-127] -u myusername -p mypassword</b></p>
<p>Show all SEL records across a cluster using IPMI over LAN.</p>
<p><b># ipmi-sel --delete=44,82</b></p>
<p>Delete SEL records 44 and 82 on the local machine.</p>
<p><b># ipmi-sel --delete-all</b></p>
<p>Delete all SEL entries on the local machine.</p>
<p><b># ipmi-sel --delete-range=12-42</b></p>
<p>Delete SEL entries in the range 12 to 42 on the local machine.</p> <h2>DIAGNOSTICS</h2>
<p>Upon successful execution, exit status is 0. On error, exit status is 1.</p>
<p>If multiple hosts are specified for communication, the exit status is 0 if and only if all targets successfully execute. Otherwise the exit status is 1.</p> <h2>KNOWN ISSUES</h2>
<p>On older operating systems, if you input your username, password, and other potentially security relevant information on the command line, this information may be discovered by other users when using tools like the <b><a href="/docs/linux/man/1-ps/">ps</a>(1)</b> command or looking in the /proc file system. It is generally more secure to input password information with options like the -P or -K options. Configuring security relevant information in the FreeIPMI configuration file would also be an appropriate way to hide this information.</p>
<p>In order to prevent brute force attacks, some BMCs will temporarily &quot;lock up&quot; after a number of remote authentication errors. You may need to wait awhile in order to this temporary &quot;lock up&quot; to pass before you may authenticate again.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;freeipmi-users@gnu.org&gt; or &lt;freeipmi-devel@gnu.org&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2003-2015 FreeIPMI Core Team.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or (at your option) any later version.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-freeipmi/">freeipmi</a>(7), <a href="/docs/linux/man/8-bmc-device/">bmc-device</a>(8), <a href="/docs/linux/man/8-ipmiseld/">ipmiseld</a>(8), ipmi-config(8), <a href="/docs/linux/man/5-freeipmi_interpret_sel-conf/">freeipmi_interpret_sel.conf</a>(5)</p>
<p>http://www.gnu.org/software/freeipmi/</p>
