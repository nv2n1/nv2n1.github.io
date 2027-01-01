---
title: "connman-vpn.conf(5)"
name: "connman-vpn-conf"
section: "5"
letter: "c"
url: "/docs/linux/man/5-connman-vpn-conf/"
description: "connman-vpn.conf – ConnMan-VPN configuration file"
---

<p>connman-vpn.conf – ConnMan-VPN configuration file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/connman/connman-vpn.conf</code></pre><h2>DESCRIPTION</h2>
<p><b>connman-vpn.conf</b> is a configuration file for ConnMan-VPN. The configuration file is optional but it can be used to set up various aspects of ConnMan-VPN's behavior. The location of the file may be changed through use of the <b>--config= </b>argument for <b>connman-vpn</b>(8).</p>
<p>DAC privileges (user, group and supplementary groups) of a VPN binary ran by <b>connman-vpn</b>(8) can be controlled by this configuration. Configuration in <b>connman-vpn.conf</b> is for all VPN types and can be overridden by defining separate configs into <b>/etc/connman/vpn-plugin/</b> using the plugin name + .conf suffix using the same syntax. For example, for OpenVPN the path to config is <b>/etc/connman/vpn-plugin/openvpn.conf</b> which will override any value in the main configuration.</p>
 <h2>FILE FORMAT</h2>
<p>The configuration file consists of sections (groups) of key-value pairs. Lines beginning with a '#' and blank lines are considered comments. Sections are started by a header line containing the section enclosed in '[' and ']', and ended implicitly by the start of the next section or the end of the file. Each key-value pair must be contained in a section.</p>
<p>Description of sections and available keys follows:</p> <h3>[General]</h3>
<p>This section is the only mandatory section of the configuration file.</p>
<dl> 
<dt><b>InputRequestTimeout=</b><i>secs</i></dt> 
<dd>Set input request timeout. Default is 300 seconds. The request for inputs like passphrase will timeout after certain amount of time. Use this setting to increase the value in case of different user interface designs.</dd>
</dl> <h3>[DACPrivileges]</h3>
<p>This section controls the DAC privileges to use for a VPN binary used by a VPN plugin. DAC privileges that can be set are user, group and supplementary groups.</p>
<dl> 
<dt><b>User=</b><i>username/uid</i></dt> 
<dd>User on the system to use for running VPN binary. Username or uid can be used.</dd> 
<dt><b>Group=</b><i>groupname/gid</i></dt> 
<dd>The main group to use for running VPN binary. Group name or gid can be used.</dd> 
<dt><b>SupplementaryGroups=</b><i>groupnames/gids</i></dt> 
<dd>Comma separated list of supplementary groups to set for the VPN binary. Groups can be defined with their names or gid's.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following example configuration sets InputRequestTimeout to 10 minutes, runs VPNs as user &quot;vpn_user&quot; of group &quot;vpn&quot; with additional supplementary groups &quot;inet&quot; and &quot;net_admin&quot;.</p>

<pre>[General]
InputRequestTimeout = 600
[DACPrivileges]
User = vpn_user
Group = vpn
SupplementaryGroups = inet, net_admin</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-connman/">connman</a></b>(8),<b> connman-vpn</b>(8)</p>
