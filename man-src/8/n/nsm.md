---
title: "nsm(8)"
name: "nsm"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nsm/"
description: "nsm – NetSync Monitor client"
---

<p>nsm – NetSync Monitor client</p>
 <h2>SYNOPSIS</h2>
<pre><code>nsm [ -f config ] [ -i
    interface ] [ long-options ] [ command ] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>nsm</b> is a program which implements a NetSync Monitor (NSM) client. NSM is an extension to the Precision Time Protocol (PTP), which enables a client to measure the offset of its clock against any PTP clock in the network which supports NSM. It uses unicast messages, but unlike PTP in the unicast mode it does not require the server to keep any state specific to the client. It is particularly useful for monitoring.</p>
<p>The program reads commands from the standard input or from the command line.</p>
 <h2>COMMANDS</h2>
<dl> 
<dt><b>NSM</b><i> address</i></dt> 
<dd>Send a NetSync Monitor request to the specified network address (IPv4 or MAC) and print the measured offset with the response.</dd> 
<dt><b>help</b></dt> 
<dd>Display a help message.  </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b><i> config</i></dt> 
<dd>Read configuration from the specified file. No configuration file is read by default.</dd> 
<dt><b>-i</b><i> interface</i></dt> 
<dd>Specify the network interface.</dd> 
<dt><b>-h</b></dt> 
<dd>Display a help message.</dd> 
<dt><b>-v</b></dt> 
<dd>Print the software version and exit.  </dd>
</dl> <h2>LONG OPTIONS</h2>
<p>Each and every configuration file option (see below in sections <b>PROGRAM OPTIONS</b> and <b>PORT OPTIONS</b>) may also appear as a &quot;long&quot; style command line argument. For example, the transportSpecific option may be set using either of these two forms:</p>

<p>--transportSpecific 1 --transportSpecific=1</p>
<p>Option values given on the command line override values in the global section of the configuration file (which, in turn, overrides default values).</p>
 <h2>CONFIGURATION FILE</h2>
<p>The configuration file is divided into sections. Each section starts with a line containing its name enclosed in brackets and it follows with settings. Each setting is placed on a separate line, it contains the name of the option and the value separated by whitespace characters. Empty lines and lines starting with # are ignored.</p>
<p>The global section (indicated as <b>[global]</b>) sets the global program options as well as the default port specific options. Other sections are port specific sections and they override the default port options. The name of the section is the name of the configured port (e.g. <b>[eth0]</b> ).</p>
 <h2>PORT OPTIONS</h2>
<dl> 
<dt><b>active_key_id</b></dt> 
<dd>Used in conjunction with <b>spp</b> and <b>sa_file</b> directives to specify which key from the <b>spp</b> defined Security Association should be used for outbound icv calculations. All Security Assocations are read from the file specified by <b>sa_file</b>. Requires <b>spp</b> and <b>sa_file</b> directives. Must be in the range of 1 to 2^32-1, inclusive. The default is 0 (disabled).</dd> 
<dt><b>delayAsymmetry</b></dt> 
<dd>The time difference in nanoseconds of the transmit and receive paths. This value should be positive when the master-to-slave propagation time is longer and negative when the slave-to-master time is longer. The default is 0 nanoseconds.</dd> 
<dt><b>network_transport</b></dt> 
<dd>Select the network transport. Possible values are UDPv4 and L2. The default is UDPv4.</dd> 
<dt><b>spp</b></dt> 
<dd>Specifies the Security Parameters Pointer of the desired Security Association to be used for Authentication TLV support for a given port. Any port with an assigned spp will attach Authentication TLVs to all outbound messages and check for Authentication TLVs on all inbound messages in accordance to the corresponding security association sourced via the <b>sa_file</b> directive. Outbound Authentication TLVs are generated using the key specified by <b>active_key_id</b>. Not compatible with one step ports or advertised versions less then PTPv2.1. Requires <b>sa_file</b> and <b>active_key_id</b> directives. Must be in the range of 0 to 255, inclusive. The default is -1 (disabled).</dd> 
<dt><b>transportSpecific</b></dt> 
<dd>The transport specific field. Must be in the range 0 to 255. The default is 0.  </dd>
</dl> <h2>PROGRAM OPTIONS</h2>
<dl> 
<dt><b>domainNumber</b></dt> 
<dd>The domain attribute of the local clock. The default is 0.</dd> 
<dt><b>sa_file</b></dt> 
<dd>Specifies the location of the file containing Security Associations used for immediate security processing of the Authentication TLV in support of the optional security mechanism defined in ieee1588-2019 ch 14.16. See <b>SECURITY ASSOCIATION OPTIONS</b> for information on how this file should be formatted. <b>spp</b> and <b>active_key_id</b> should be specifed for each port to indicate which Security Association from the /fBsa_file/fR should be used. The default is an empty string.</dd> 
<dt><b>time_stamping</b></dt> 
<dd>The time stamping method. The allowed values are hardware, software and legacy. The default is hardware.  </dd>
</dl> <h2>WARNING</h2>
<p>Be cautious when the same configuration file is used for both ptp4l and nsm. Keep in mind that values specified in the configuration file take precedence over their default values. If a certain option which is common to ptp4l and nsm is specified to a non-default value in the configuration file (e.g. for ptp4l), then this non-default value applies also for nsm. This might be not what is expected.</p>
<p>To avoid securely these unexpected behaviour, different configuration files for ptp4l and nsm are recommended.</p>
 <h2>SEE ALSO</h2>
<p><b>ptp4l</b>(8)</p>
