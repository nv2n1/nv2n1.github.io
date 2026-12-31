---
title: "eurephia-variables(7)"
name: "eurephia-variables"
section: "7"
letter: "e"
url: "/docs/linux/man/7-eurephia-variables/"
description: "eurephia-variables – eurephia configuration variables"
---

<p>eurephia-variables – eurephia configuration variables</p> <h2>DESCRIPTION</h2>
<p>Overview over all eurephia configuration variables. These variables are stored in the database and can be modified by the <b>eurephiadm config</b> command.</p> <h2>PASSWORD HASH</h2>
<p>These variables are related to the password hash configuration. All of them must be set, but they can be changed over time without affecting the functionality of the already stored passwords.</p>
<dl> 
<dt>These parameters are the first to be set when <b>eurephia_init</b> is run. The minimum and maximum hash rounds are bechmarked for you with this tool to find more suitable numbers for the hardware eurephia will be running on.</dt> 
 
<dt><b>passwordhash_salt_length</b></dt> 
<dd>Sets number of bytes to use for the password hash salt.</dd> 
<dt><b>passwordhash_rounds_min</b></dt> 
<dd>Sets the minimum number of hashing rounds to perform when calculating new password hashes.</dd> 
<dt><b>passwordhash_rounds_max</b></dt> 
<dd>Sets the maximum number of hashing rounds to perform when calculating new password hashes</dd>
</dl> <h2>ATTEMPTS SETTINGS</h2>
<p>eurephia can blacklist user names, certificates and IP addresses based on number of failed attempts. The following parameters defines the limits of how many attempts you are willing to allow before blacklisting them.</p>
<dl> 
<dt><b>allow_cert_attempts</b></dt> 
<dd>Defines the number of attempts of failed login attempts you allow before you will blacklist the OpenVPN clients cerrtificate. This number should normally be higher than <b>allow_username_attempts</b>. Default is 5.</dd> 
<dt><b>allow_username_attempts</b></dt> 
<dd>Defines the number of failed ttempts for a user name can be tried before you will blacklist the user name from further attempts. Default is 3.</dd> 
<dt><b>allow_ipaddr_attempts</b></dt> 
<dd>Defines the number of failed attempts for an IP address to be used before you will blacklist the IP address from further attempts. This one should be the least strictest limit. You also need to consider if your clients will log in via a proxy or NATed network and how many of your clients will do so. If you experience many users failing to log on and more of them are behind the same proxy or NAT gateway, this may blacklist the IP address quicker than intended. But if among many failing attempts a valid authentication happens, the attempts counter will be reset again, so this limit do not need to be too forgiving. Default is 10.</dd>
</dl> <h2>FIREWALL INTEGRATION</h2>
<p>If you are running the OpenVPN server with eurephia on a Linux server, it is possible to let eurephia interact with the firewall as well. These settings will enable the firewall integration and tell eurephia how to interact with the firewall. These parameters are very <b>iptables</b> oriented. The <b>iptables</b> firewall module must be enabled at compile time and be installed to work.</p>
<dl> 
<dt><b>firewall_interface</b></dt> 
<dd>This is the variable which enables firewall integration. This variable must point at the firewall driver, which is a shared object file which eurephia will load dynamically. These drivers are prefixed <b>efw</b> and will be found in the same <b>lib</b> or <b>lib64</b> directory as the <b>eurephia-auth</b> and <b>edb-sqlite</b> modules. The variable must contain the full path to the driver module.</dd> 
<dt><b>firewall_command</b></dt> 
<dd>This defines the binary the firewall module will execute to help update the firewall. For <b>iptables</b> this defaults to <b>/sbin/iptables</b>.</dd> 
<dt><b>firewall_destination</b></dt> 
<dd>Defines which predefined firewall rule to use when updating the firewall. The default value is <b>vpn_users</b>.</dd> 
<dt><b>firewall_blacklist_destination</b></dt> 
<dd>This activates firewall based IP address blacklisting in addition to the internal blacklist in eurephia. This variable defines which firewall rule to use when wanting to blacklist an IP address.</dd> 
<dt><b>firewall_blacklist_send_to</b></dt> 
<dd>This is an optional parameter. Normally when eurephia blacklists an IP address it will default to drop the network packets from that client. You can use this variable to send it to a different firewall target. This is useful if you to, for example, log the incident to the system log before dropping the packets.</dd>
</dl> <h2>EUREPHIA UTILITIES</h2>
<p>These settings are used by the eurephia administration utility, <b>eurephiadm</b>.</p>
<dl> 
<dt><b>eurephiadmin_autologout</b></dt> 
<dd>This defines how long a eurephia administration utility may have an open session before it is considered inactive. When exceeding this limit, the administrator user will be out automatically. The unit for this setting is minutes and the default value is 10.</dd> 
<dt><b>eurephiadm_xslt_path</b></dt> 
<dd>The <b>eurephiadm</b> utility uses XSLT templates for generating the output to the screen. This variable gives you the possibility to have your own set of templates in a different directory instead of using the system wide XSLT templates installed by default. This variable is not set by default.</dd>
</dl> <h2>OPENVPN RELATED VARIABLES</h2>
<dl> 
<dt><b>openvpn_devtype</b></dt> 
<dd>The <b>eurephia-auth</b> plug-in will try to auto-detect the device type, which must be either tun or tap. If this auto-detection fails, this configuration variable needs to be set to <b>tun</b> or <b>tap</b>. This value must correspond to the OpenVPN configuration.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-eurephiadm-config/">eurephiadm-config</a></b>(7), <b><a href="/docs/linux/man/7-eurephia_init/">eurephia_init</a></b>(7), <br/> Administrators Tutorial and Manual</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2008-2012 David Sommerseth &lt;dazo@users.sourceforge.net&gt;</p>
