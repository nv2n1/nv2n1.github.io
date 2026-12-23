---
title: "pmc(8)"
name: "pmc"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pmc/"
description: "pmc – PTP management client"
---

<p>pmc – PTP management client</p>
 <h2>SYNOPSIS</h2>
<pre><code>pmc [ -f config-file ] [ -2 |
    -4 | -6 | -u ] [ -b boundary-hops ] [
    -d domain-number ] [ -i interface ] [
    -s uds-address ] [ -t transport-specific-field ]
    [ long-options ] [ -v ] [ -z ] [ command ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>pmc</b> is a program which implements a PTP management client according to IEEE standard 1588. The program reads from the standard input or from the command line actions specified by name and management ID, sends them over the selected transport and prints any received replies. There are three actions supported: <b>GET</b> retrieves the specified information, <b>SET</b> updates the specified information and <b>CMD</b> (or <b>COMMAND</b>) initiates the specified event.</p>
<p>By default the management commands are addressed to all ports. The <b>TARGET</b> command can be used to select a particular clock and port for the subsequent messages.</p>
<p>Command <b>help</b> can be used to get a list of supported actions and management IDs.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> config-file</i></dt> 
<dd>Read configuration from the specified file. No configuration file is read by default.</dd> 
<dt><b>-2</b></dt> 
<dd>Select the IEEE 802.3 network transport.</dd> 
<dt><b>-4</b></dt> 
<dd>Select the UDP IPv4 network transport. This is the default transport.</dd> 
<dt><b>-6</b></dt> 
<dd>Select the UDP IPv6 network transport.</dd> 
<dt><b>-u</b></dt> 
<dd>Select the Unix Domain Socket transport.</dd> 
<dt><b>-b</b><i> boundary-hops</i></dt> 
<dd>Specify the boundary hops value in sent messages. The default is 1.</dd> 
<dt><b>-d</b><i> domain-number</i></dt> 
<dd>Specify the domain number in sent messages. The default is 0.</dd> 
<dt><b>-i</b><i> interface</i></dt> 
<dd>Specify the network interface. The default is /var/run/pmc.$pid for the Unix Domain Socket transport and eth0 for the other transports.</dd> 
<dt><b>-s</b><i> uds-address</i></dt> 
<dd>Specifies the address of the server's UNIX domain socket. The default is /var/run/ptp4l.</dd> 
<dt><b>-t</b><i> transport-specific-field</i></dt> 
<dd>Specify the transport specific field in sent messages as a hexadecimal number. The default is 0x0.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints the software version and exits.</dd> 
<dt><b>-z</b></dt> 
<dd>The official interpretation of the 1588 standard mandates sending GET actions with valid (but meaningless) TLV values. Therefore the pmc program normally sends GET requests with properly formed TLV values. This option enables the legacy option of sending zero length TLV values instead.  </dd>
</dl> <h2>LONG OPTIONS</h2>
<p>Each and every configuration file option (see below in sections <b>PROGRAM OPTIONS</b> and <b>PORT OPTIONS</b>) may also appear as a &quot;long&quot; style command line argument. For example, the transportSpecific option may be set using either of these two forms:</p>

<p>--transportSpecific 1 --transportSpecific=1</p>
<p>Option values given on the command line override values in the global section of the configuration file (which, in turn, overrides default values).</p>
 <h2>CONFIGURATION FILE</h2>
<p>The configuration file is divided into sections. Each section starts with a line containing its name enclosed in brackets and it follows with settings. Each setting is placed on a separate line, it contains the name of the option and the value separated by whitespace characters. Empty lines and lines starting with # are ignored.</p>
<p>The global section (indicated as <b>[global]</b>) sets the global program options as well as the default port specific options. Other sections are port specific sections and they override the default port options. The name of the section is the name of the configured port (e.g. <b>[eth0]</b> ).</p>
 <h2>PROGRAM OPTIONS</h2>
<dl> 
<dt><b>domainNumber</b></dt> 
<dd>The domain attribute of the local clock. The default is 0.  </dd> 
<dt><b>sa_file</b></dt> 
<dd>Specifies the location of the file containing Security Associations used for immediate security processing of the Authentication TLV in support of the optional security mechanism defined in ieee1588-2019 ch 14.16. See <b>SECURITY ASSOCIATION OPTIONS</b> for information on how this file should be formatted. <b>spp</b> and <b>active_key_id</b> should be specifed for each port to indicate which Security Association from the /fBsa_file/fR should be used. The default is an empty string.  </dd>
</dl> <h2>PORT OPTIONS</h2>
<dl> 
<dt><b>active_key_id</b></dt> 
<dd>Used in conjunction with <b>spp</b> and <b>sa_file</b> directives to specify which key from the <b>spp</b> defined Security Association should be used for outbound icv calculations. All Security Assocations are read from the file specified by <b>sa_file</b>. Requires <b>spp</b> and <b>sa_file</b> directives. Must be in the range of 1 to 2^32-1, inclusive. The default is 0 (disabled).  </dd> 
<dt><b>allow_unauth</b></dt> 
<dd>Allows for pmc to accept unauthenticated management response and signaling messages when authentication is enabled and <b>spp</b>, <b>active_key_id</b> and <b>sa_file</b> are set. Possible values are: <br/> 0: normal receiving <br/> 1: accept mgmt resp/signaling without Authentication TLV <br/> 2: accept mgmt resp/signaling without Authentication TLV or with wrong <br/> Authentication TLV The default is 0 (disabled).  </dd> 
<dt><b>network_transport</b></dt> 
<dd>Select the network transport. Possible values are UDPv4, UDPv6 and L2. The default is UDPv4.  </dd> 
<dt><b>ptp_dst_mac</b></dt> 
<dd>The MAC address to which PTP management messages should be sent. Relevant only with L2 transport. The default is 01:1B:19:00:00:00.  </dd> 
<dt><b>spp</b></dt> 
<dd>Specifies the Security Parameters Pointer of the desired Security Association to be used for Authentication TLV support for a given port. Any port with an assigned spp will attach Authentication TLVs to all outbound messages and check for Authentication TLVs on all inbound messages in accordance to the corresponding security association sourced via the <b>sa_file</b> directive. Outbound Authentication TLVs are generated using the key specified by <b>active_key_id</b>. Not compatible with one step ports or advertised versions less then PTPv2.1. Requires <b>sa_file</b> and <b>active_key_id</b> directives. Must be in the range of 0 to 255, inclusive. The default is -1 (disabled).  </dd> 
<dt><b>transportSpecific</b></dt> 
<dd>The transport specific field. Must be in the range 0 to 255. The default is 0.  </dd>
</dl> <h2>MANAGEMENT IDS</h2>
<dl> 
<dt><b>ANNOUNCE_RECEIPT_TIMEOUT</b></dt> 
 
<dt><b>CLOCK_ACCURACY</b></dt> 
 
<dt><b>CLOCK_DESCRIPTION</b></dt> 
 
<dt><b>CURRENT_DATA_SET</b></dt> 
 
<dt><b>DEFAULT_DATA_SET</b></dt> 
 
<dt><b>DELAY_MECHANISM</b></dt> 
 
<dt><b>DOMAIN</b></dt> 
 
<dt><b>GRANDMASTER_SETTINGS_NP</b></dt> 
 
<dt><b>LOG_ANNOUNCE_INTERVAL</b></dt> 
 
<dt><b>LOG_MIN_PDELAY_REQ_INTERVAL</b></dt> 
 
<dt><b>LOG_SYNC_INTERVAL</b></dt> 
 
<dt><b>NULL_MANAGEMENT</b></dt> 
 
<dt><b>PARENT_DATA_SET</b></dt> 
 
<dt><b>PORT_DATA_SET</b></dt> 
 
<dt><b>PORT_DATA_SET_NP</b></dt> 
 
<dt><b>PORT_HWCLOCK_NP</b></dt> 
 
<dt><b>PORT_PROPERTIES_NP</b></dt> 
 
<dt><b>PORT_SERVICE_STATS_NP</b></dt> 
 
<dt><b>PORT_STATS_NP</b></dt> 
 
<dt><b>PRIORITY1</b></dt> 
 
<dt><b>PRIORITY2</b></dt> 
 
<dt><b>SLAVE_ONLY</b></dt> 
 
<dt><b>TIMESCALE_PROPERTIES</b></dt> 
 
<dt><b>TIME_PROPERTIES_DATA_SET</b></dt> 
 
<dt><b>TIME_STATUS_NP</b></dt> 
 
<dt><b>TRACEABILITY_PROPERTIES</b></dt> 
 
<dt><b>UNICAST_MASTER_TABLE_NP</b></dt> 
 
<dt><b>USER_DESCRIPTION</b></dt> 
 
<dt><b>VERSION_NUMBER</b></dt> 

</dl> <h2>WARNING</h2>
<p>Be cautious when the same configuration file is used for both ptp4l and pmc. Keep in mind that values specified in the configuration file take precedence over their default values. If a certain option which is common to ptp4l and pmc is specified to a non-default value in the configuration file (e.g. for ptp4l), then this non-default value applies also for pmc. This might be not what is expected.</p>
<p>To avoid securely these unexpected behaviour, different configuration files for ptp4l and pmc are recommended.</p>
 <h2>SEE ALSO</h2>
<p><b>ptp4l</b>(8)</p>
