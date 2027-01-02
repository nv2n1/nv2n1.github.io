---
title: "ipwatchd.conf(5)"
name: "ipwatchd-conf"
section: "5"
letter: "i"
url: "/docs/linux/man/5-ipwatchd-conf/"
description: "ipwatchd.conf – Configuration file of IPwatchD daemon"
---

<p>ipwatchd.conf – Configuration file of IPwatchD daemon</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/ipwatchd.conf</code></pre><h2>DESCRIPTION</h2>
<p>IPwatchD daemon reads configuration from file specified with -c on command line. The file contains keyword-argument pairs, one per line. Lines beginning with # sign and empty lines are ignored.</p>
<p>Possible keywords and their meanings are as follows:</p>
<dl> 
<dt><b>iface_configuration</b></dt> 
<dd>Specifies configuration mode for network interfaces. In <b>automatic</b> configuration mode IPwatchD detects all network interfaces automatically and sets passive protection mode for them. In <b>manual</b> mode it is up to administrator to specify list of interfaces and protection modes. Accepted values are automatic or manual. Default is automatic.</dd> 
<dt><b>iface</b></dt> 
<dd>Specifies network interface and its protection mode. Value is accepted only in manual configuration mode. In <b>active</b> protection mode IPwatchD protects your host before IP takeover by answering Gratuitous ARP requests received from conflicting system. In <b>passive</b> protection mode it just records information about IP conflict through standard syslog interface. Specified interface must exist and protection mode must be passive or active.</dd> 
<dt><b>defend_interval</b></dt> 
<dd>Specifies minimum interval between defensive ARPs in seconds. Accepted value is number from 0 to 600. Default value is 0.</dd> 
<dt><b>user_script</b></dt> 
<dd>Specifies absolute path to user-defined script called by IPwatchD when IP conflict occurs. When there is no script specified IPwatchD just generates syslog event for every IP conflict. Specified file must exist. There is no default value.</dd> 
<dt><b>syslog_facility</b></dt> 
<dd>Specifies facility for logging. Accepted values are auth, authpriv, cron, daemon, kern, lpr, mail, news, syslog, user, uucp, local0, local1, local2, local3, local4, local5, local6 and local7. Default value is daemon.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>Automatic configuration mode:</b></p> <p>iface_configuration automatic <br/> defend_interval 10 <br/> user_script /usr/sbin/ipwatchd-script <br/> syslog_facility daemon</p> <p><b>Manual configuration mode:</b></p> <p>iface_configuration manual <br/> iface eth0 active <br/> iface eth0:0 passive <br/> defend_interval 10 <br/> user_script /usr/sbin/ipwatchd-script <br/> syslog_facility daemon</p> <h2>AUTHOR</h2>
<p>This manual page was written by Jaroslav Imrich &lt;jariq@jariq.sk&gt;</p> <h2>SEE ALSO</h2>
<p><b>ipwatchd</b>(8), <b>ipwatchd-script</b>(1)</p>
