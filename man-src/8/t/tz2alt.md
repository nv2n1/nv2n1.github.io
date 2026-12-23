---
title: "tz2alt(8)"
name: "tz2alt"
section: "8"
letter: "t"
url: "/docs/linux/man/8-tz2alt/"
description: "tz2alt – Monitors daylight savings time changes and publishes them to PTP stack."
---

<p>tz2alt – Monitors daylight savings time changes and publishes them to PTP stack.</p>
 <h2>SYNOPSIS</h2>
<pre><code>ts2alt [ -hmqv ] [ -f conf ] [
    -k key ] [ -p period ] [ -w window
    ] [ -z timezone ] [ long-options ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>tz2alt</b> leverages the local time zone database to monitor for changes in daylight savings time and publishes the pending changes to the PTP stack.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> config</i></dt> 
<dd>Read configuration from the specified file. No configuration file is read by default.</dd> 
<dt><b>-h</b></dt> 
<dd>Displays the command line help summary.</dd> 
<dt><b>-l</b><i> print-level</i></dt> 
<dd>Sets the maximum syslog level of messages which should be printed or sent to the system logger. The default is 6 (LOG_INFO).</dd> 
<dt><b>-m</b></dt> 
<dd>Prints log messages to the standard output.</dd> 
<dt><b>-q</b></dt> 
<dd>Prevents sending log messages to the system logger.</dd> 
<dt><b>-v</b></dt> 
<dd>Prints the software version and exits.  </dd>
</dl> <h2>LONG OPTIONS</h2>
<p>Each and every configuration file option (see below) may also appear as a &quot;long&quot; style command line argument. For example, the use_syslog option may be set using either of these two forms.</p>

<p>--use_syslog 1 --use_syslog=1</p>
<p>Option values given on the command line override values in the global section of the configuration file.</p>
 <h2>CONFIGURATION FILE</h2>
<p>The configuration file is divided into sections. Each section starts with a line containing its name enclosed in brackets and it follows with settings. Each setting is placed on a separate line, it contains the name of the option and the value separated by whitespace characters. Empty lines and lines starting with # are ignored.</p>
 <h2>GLOBAL OPTIONS</h2>
<dl> 
<dt><b>active_key_id</b></dt> 
<dd>Used in conjunction with <b>spp</b> and <b>sa_file</b> directives to specify which key from the <b>spp</b> defined Security Association should be used for outbound icv calculations. All Security Assocations are read from the file specified by <b>sa_file</b>. Requires <b>spp</b> and <b>sa_file</b> directives. Must be in the range of 1 to 2^32-1, inclusive. The default is 0 (disabled).  </dd> 
<dt><b>domainNumber</b></dt> 
<dd>The domain attribute of the local clock. The default is 0.  </dd> 
<dt><b>leapfile</b></dt> 
<dd>The path to the current leap seconds definition file. In a Debian system this file is provided by the tzdata package and can be found at /usr/share/zoneinfo/leap-seconds.list. If a leapfile is configured it will be reloaded if modified. The default is an empty string, which causes the program to use a hard coded table that reflects the known leap seconds on the date of the software's release.  </dd> 
<dt><b>logging_level</b></dt> 
<dd>The maximum logging level of messages which should be printed. The default is 6 (LOG_INFO).  </dd> 
<dt><b>message_tag</b></dt> 
<dd>The tag which is added to all messages printed to the standard output or system log. If the tag contains the string &quot;{level}&quot;, it will be replaced with the log level of the message as a number. The default is an empty string (which cannot be set in the configuration file as the option requires an argument).  </dd> 
<dt><b>sa_file</b></dt> 
<dd>Specifies the location of the file containing Security Associations used for immediate security processing of the Authentication TLV in support of the optional security mechanism defined in ieee1588-2019 ch 14.16. See <b>SECURITY ASSOCIATION OPTIONS</b> for more info on file contents. The default is an empty string. (disabled).  </dd> 
<dt><b>spp</b></dt> 
<dd>Specifies the security parameters pointer for the desired security association to be used for authentication tlv support. If specified, the port owning the spp will attempt to attach (outbound) and check (inbound) authentication tlvs for all messages in accordance to the corresponding security association sourced via the <b>sa_file</b> directive. Not compatible with one step ports. Must be in the range of -1 to 255, inclusive. The default is -1 (disabled).  </dd> 
<dt><b>transportSpecific</b></dt> 
<dd>The transport specific field. Must be in the range 0 to 255. The default is 0.  </dd> 
<dt><b>use_syslog</b></dt> 
<dd>Print messages to the system log if enabled. The default is 1 (enabled).  </dd> 
<dt><b>verbose</b></dt> 
<dd>Print messages to the standard output if enabled. The default is 0 (disabled).  </dd>
</dl> <h2>WARNING</h2>
<p>Be cautious when sharing the same configuration file between ptp4l, phc2sys, and tz2alt. Keep in mind that values specified in the configuration file take precedence over the default values. If an option which is common to the other programs is set in the configuration file, then the value will be applied to all the programs using the file, and this might not be what is expected.</p>
<p>It is recommended to use separate configuration files for ptp4l, phc2sys, and tz2alt in order to avoid any unexpected behavior.</p>
 <h2>SEE ALSO</h2>
<p><b>ptp4l</b>(8)</p>
