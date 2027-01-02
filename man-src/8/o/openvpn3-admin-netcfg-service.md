---
title: "openvpn3-admin-netcfg-service(8)"
name: "openvpn3-admin-netcfg-service"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin-netcfg-service/"
description: "openvpn3-admin-netcfg-service – OpenVPN 3 Linux Administration - Network Configuration Service"
---

<p>openvpn3-admin-netcfg-service - OpenVPN 3 Linux Administration - Network Configuration Service</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin netcfg-service [OPTIONS]
openvpn3-admin netcfg-service -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This is the management interface for the openvpn3-service-netcfg service, with the net.openvpn.v3.netcfg D-Bus service name.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--config-show</b></dt> 
<dd>Shows the contents of the configuration file used by <b>openvpn3-service-netcfg</b>(8).</dd> 
<dt><b>--config-set</b></dt> 
<dd>Modifies a configuration setting in the configuration file. Changing the configuration file will require the <b>openvpn3-service-netcfg</b>(8) process to be restarted before they become active. This option requires two arguments: <i>CONFIG-NAME</i> and <i>CONFIG-VALUE</i>. Valid <i>CONFIG-NAMEs</i> are:</dd>
</dl> <dl> 
<dt><b><b>log-level</b></b></dt> 
<dd>Defines the default log-level to use when <b>openvpn3-service-netcfg</b>(8) starts. Valid values are integers between <b>0</b> and <b>6</b>.</dd> 
<dt><b><b>log-file</b></b></dt> 
<dd>Sets the log destination for log events. See the <b>--log-file</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details.</dd> 
<dt><b><b>idle-exit</b></b></dt> 
<dd>Sets the automatic idle shut down time-out. See the <b>--idle-exit</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details.</dd> 
<dt><b><b>resolv-conf</b></b></dt> 
<dd>Defines which <b>resolv.conf</b> file should be used for DNS resolver configuration. See the <b>--resolv-conf</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details.</dd> 
<dt><b><b>systemd-resolved</b></b></dt> 
<dd>Configures the DNS resolver configuration to use <b><a href="/docs/linux/man/8-systemd-resolved/">systemd-resolved</a></b>(8). See the <b>--systemd-resolved</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details. To activate this feature, the <i>CONFIG-VALUE</i> must be <b>1</b> or <b>yes</b>.</dd> 
<dt><b><b>redirect-method</b></b></dt> 
<dd>Configures the host route/redirect method to use to access the VPN server when <b>--redirect-gateway</b> is used. See the <b>--redirect-method</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details. Valid <i>CONFIG-VALUEs</i> are: <b>host-route</b>, <b>bind-device</b> or <b>none</b>.</dd> 
<dt><b><b>set-somark</b></b></dt> 
<dd>Configures the Netfilter SO_MARK value to use for OpenVPN traffic. See the <b>--redirect-method</b> option in the man page to <b>openvpn3-service-netcfg</b>(8) for details.</dd>
</dl>
<dl> 
<dt><b>--config-unset</b></dt> 
<dd>Similar to <b>--config-set</b> but removes a setting from the configuration file.</dd> 
<dt><b>--list-subscribers</b></dt> 
<dd>Lists all services which has been granted a subscription for NetworkChange signals and which change types they have requested a notification for. These signals are sent each time a virtual network adapter is created, modified or destroyed, including DNS changes.</dd> 
<dt><b>--unsubscribe</b><i> DBUS-UNIQUE-NAME</i></dt> 
<dd>This can forcefully unsubscribe a service from receiving NetworkChange signals. The argument must be the unique D-Bus name (typically <b>:1.xxxx</b> where <b>x</b> denotes an integer).</dd>
</dl><h2>SEE ALSO</h2>
<p><b>openvpn3</b>(1) <b>openvpn3-service-netcfg</b>(8)</p>
