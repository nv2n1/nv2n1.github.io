---
title: "fcoemon(8)"
name: "fcoemon"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcoemon/"
description: "fcoemon – Open-FCoE service daemon"
---

<p>fcoemon – Open-FCoE service daemon</p> <h2>SYNOPSIS</h2>
<p>fcoemon [-f|--foreground] [-l|--legacy] [-d|--debug] [-s|--syslog]</p><p>fcoemon -h|--help</p><p>fcoemon -v|--version</p><h2>DESCRIPTION</h2>
<p>The <b>fcoemon</b> daemon is the core component of the <i>Open-FCoE</i> management service.</p>
<p>The primary function of <b>fcoemon</b> is to control FCoE instances. <b>fcoemon</b> will create, destroy, reset, enable and disable FCoE instances based on system configuration, administrative commands, and runtime events.</p>
<p>On startup, <b>fcoemon</b> will create FCoE instances defined by the configuration files (see <i>FILES</i> section below). Since FCoE typically relies on the Data Center Bridging (DCB) capabilities of an Ethernet interface, <b>fcoemon</b> establishes a connection with the LLDP daemon <b>lldpad</b> to query the status of the DCB features on relevant Ethernet interfaces and receive DCB configuration change events.</p>
<p>During runtime, <b>fcoemon</b> will monitor network and <b>lldpad</b> events for the relevant Ethernet interfaces and perform appropriate actions (create, destroy, enable, disable) on the FCoE instances. <b>fcoemon</b> also provides a client interface via which the <b>fcoeadm</b> utility is able to issue commands.</p>
<p>Installation of the <i>fcoe-utils</i> package will set up an <i>fcoe</i> service which will control the execution of the <b>fcoemon</b> daemon.</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--foreground</b></p>
<p>Run <b>fcoemon</b> in the foreground.</p>
<p><b>-d</b>, <b>--debug</b></p>
<p>Enable debugging messages.</p>
<p><b>-l</b>, <b>--legacy</b></p>
<p>Force fcoemon to use the legacy /sys/module/libfcoe/parameters/ interface. The default is to use the newer /sys/bus/fcoe/ interfaces if they are available.</p>
<p><b>-s</b>, <b>--syslog</b></p>
<p>Use syslogd for logging. The default behavior is to log to stdout and stderr.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help message with basic usage instructions</p>
<p><b>-v</b>, <b>--version</b></p>
<p>Show the version of the <b>fcoemon</b> command.</p> <h2>TERMINOLOGY</h2>
<p><i>DCB</i></p>
<p>Data Center Bridging A set of Ethernet enhancement standards developed by the IEEE 802.1 Working Group.</p>
<p> </p>
<p>See http://www.ieee802.org/1/pages/dcbridges.html for more information.</p>
<p><i>DCBX</i></p>
<p>DCB Capabilities Exchange Protocol, implemented by the DCB module of <b>lldpad</b>. DCBX exchanges DCB capabilities and configuration with a link partner as a series of values transferred using the Link Layer Discovery Protocol (LLDP).</p>
<p><i>PFC</i></p>
<p>Priority-based Flow Control, a <i>DCB</i> feature.</p>
<p><i>App:FCoE</i></p>
<p>The FCoE instance of application specific parameters in DCBX.</p> <h2>CRITERIA USED FOR CONTROLLING THE FCOE INSTANCE</h2>
<p><b>fcoemon</b> uses two information sources for determining when to create an FCoE instance: the state of the network interface, which may be a VLAN interface, and, if required for the FCoE instance, the state of the DCB configuration on the physical Ethernet interface.</p>
<p>First of all, the network interface must be &quot;up&quot; for the FCoE instance to be created. Secondly, if the FCoE configuration indicates that DCB is required, then the following criteria must be satisfied before the FCoE interface is created:</p>

<p>•DCB is enabled on the Ethernet interface.</p>

<p>•The PFC DCB feature is enabled and operational.</p>

<p>•The App:FCoE DCB feature is enabled and operational.</p>

<p>•The priority indicated by the App:FCoE feature is also enabled for PFC.</p>
<p>Once the FCoE instance is created by <b>fcoemon</b>, it will only be destroyed under the following conditions:</p>

<p>•The driver for the Ethernet interface is unloaded.</p>

<p>•A user administratively destroys the FCoE instance using <b>fcoeadm</b>.</p>

<p>•The <b>fcoemon</b> daemon is terminated.</p>
<p>If DCB is required for the FCoE instance, and the DCB settings change after the interface is created, the following criteria are used to disable the FCoE instance:</p>

<p>•DCB is disabled on the Ethernet interface.</p>

<p>•The App:FCoE DCB feature is not enabled.</p>

<p>•The App:FCoE and PFC features are operational AND the priority indicated by App:FCoE is not enabled for PFC.</p>
<p>Otherwise, the FCoE instance will always remain enabled.</p> <h2>CONFIGURATION</h2>
<p>Once the <i>fcoe-utils</i> and <b>lldpad</b> packages have been installed and the corresponding services are running, there are a few simple configuration steps required to get an FCoE instance up and running. The following assumes that DCB will be required for the interface.</p>

<p>•Ensure that the configuration on the peer device (e.g. FCoE capable switch) has the necessary configurations (VLANs, DCB, DCBX).</p>

<p>•Configure any needed VLAN interfaces on the local system.</p>

<p>•Create and configure <i>/etc/fcoe/cfg-&lt;ifname&gt;</i> files for the network interfaces over which FCoE instances need to be created. See the <i>FILES</i> sections for details. Note that <i>ifname</i> may be for a VLAN interface.</p>

<p>•Restart the <b>fcoe</b> service (i.e. <b>fcoemon</b>).</p>

<p>•The default DCB configuration of an Ethernet interface managed by <b>lldpad</b> requires the following configuration using <b>dcbtool</b>.</p> <pre>dcbtool sc ethX dcb on          &lt;-- enable DCB on the interface
dcbtool sc ethX app:fcoe e:1    &lt;-- enable App:FCoE on the interface</pre> <p>These steps only need to be done one time. Note that if other DCB configuration changes have been made with <b>dcbtool</b>, then additional changes may need to be made in order to satisfy the DCB criteria for creating an FCoE instance. Consult <b>dcbtool</b> for details.</p>
<p>Once these configuration steps have been performed, use <b>fcoeadm</b> to query the status of the FCoE instances.</p> <h2>FILES</h2> <h3>/etc/fcoe/config</h3>
<p>This is the primary configuration file for the <b>fcoe</b> system service. The default options in this file are: <b>DEBUG=&quot;no&quot;</b> and <b>USE_SYSLOG=&quot;yes&quot;</b>. The former is used to enable debugging messages from the fcoe service script and <b>fcoemon</b> (via the <b>--debug</b> option). The latter is to indicate if the log messages are to be output to the system log (via the <b>--syslog</b> option). <b>SUPPORTED_DRIVERS</b> is the list of drivers to automatically load during fcoe service start. Any changes to this file will require a restart of the <b>fcoe</b> service.</p> <h3>/etc/sysconfig/fcoe</h3>
<p>On systemd-enabled systems, this is the primary configuration file used for the <b>fcoe</b> system service. Add <b>--debug</b> to <b>FCOEMON_OPTS</b> to enable debug log messages. Any changes to this file will require a restart of the <b>fcoe</b> service.</p> <h3>/etc/fcoe/cfg-&lt;ifname&gt;</h3>
<p>These files are read by <b>fcoemon</b> on initialization. They are used to indicate which Ethernet or VLAN interfaces should have FCoE instances created. The option values in this file normally are: <b>FCOE_ENABLE=&quot;yes&quot;</b>, <b>DCB_REQUIRED=&quot;yes&quot;</b>, and <b>AUTO_VLAN=&quot;yes&quot;</b>, though if the variable values are omitted, they default to &quot;no&quot;.</p>
<p><i>FCOE_ENABLE</i></p>
<p>is used to enable/disable creation of the FCoE instance. If FCoE_ENABLE is set to &quot;no&quot;, then the other configuration values have no effect.</p>
<p><i>DCB_REQUIRED</i></p>
<p>indicates if the DCB service is required on the Ethernet interface.</p>
<p><i>AUTO_VLAN</i></p>
<p>indicates if VLAN discovery should be performed. If AUTO_VLAN is set to &quot;yes&quot;, then once the link configuration has been validated, <b>fcoemon</b> will run run the FIP VLAN discovery protocol on the Ethernet interface. Network interfaces for any discovered FCoE VLANs will be automatically created, if they are not already configured, and FCoE instances will be created on the VLAN interfaces. If the network interface specified by the filename is already a VLAN interface, the AUTO_VLAN setting is ignored.</p>
<p><i>MODE</i></p>
<p>indicates whether operation will be in fabric or vn2vn mode. The default is fabric.</p>
<p><i>FIP_RESP</i></p>
<p>indicates whether a FIP responder should be activated on this device to support VLAN discovery in a vn2vn environment. The default is &quot;no&quot;. Often this will be used on a vn2vn node also serving as a target. When using this option, the AUTO_VLAN should not be set and the supported VLANs should have configuration files supplied, constituting a static VLAN configuration that provides the information for the FIP responder to return. This should be set on a base device, which should probably have FCOE_ENABLE set to &quot;no&quot; since presumably FCoE operation will be on the configured VLANs.</p>
<p>Note that the attached Ethernet peer device (e.g. FCoE capable switch port) must have compatible settings For DCB and FCoE to function properly.</p> <h3>/etc/init.d/fcoe</h3>
<p>This is the <b>fcoe</b> system service script. This script is invoked by the init process or by the service command to start and stop the <b>fcoemon</b>. On systemd-enabled systems, <b>fcoemon</b> is controlled via the <b>fcoe.service</b> unit.</p> <h2>VLAN NAMING CONVENTIONS</h2>
<p>If a new VLAN device is created (see the description of the <i>AUTO_VLAN</i> setting above), it will have the name <i>dev</i>.<i>vlan</i>-fcoe; where <i>dev</i> is the name of the Ethernet parent device and <i>vlan</i> is the discovered VLAN ID number.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoeadm/">fcoeadm</a></b>(8) <b><a href="/docs/linux/man/8-lldpad/">lldpad</a></b>(8) <b><a href="/docs/linux/man/8-lldptool/">lldptool</a></b>(8) <b><a href="/docs/linux/man/8-dcbtool/">dcbtool</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fcoemon</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/</p>
