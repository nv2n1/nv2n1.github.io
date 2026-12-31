---
title: "pppconfig(8)"
name: "pppconfig"
section: "8"
letter: "p"
url: "/docs/linux/man/8-pppconfig/"
description: "pppconfig – configure pppd to connect to the Internet"
---

<p>pppconfig – configure pppd to connect to the Internet</p> <h2>SYNOPSIS</h2>
<pre><code>pppconfig [--version] | [--help] | [[--dialog] | [--whiptail] | [--gdialog] [--noname] | [providername]]</code></pre><h2>DESCRIPTION</h2>
<p><b>pppconfig</b> is a <b>dialog</b> based interactive, menu driven utility to help automate setting up a dial out ppp connection. It provides extensive explanations at each step. pppconfig supports PAP, CHAP, and chat methods of authentication. It uses the standard ppp configuration files and sets ppp up so that the standard pon and poff commands can be used to control ppp. Some features supported by pppconfig are: <br/> - Multiple ISP's with separate nameservers. <br/> - Modem detection. <br/> - Dynamic DNS. <br/> - Dial on demand. <br/> - Allow non-root users to run ppp. <br/> - Uses the gdialog GUI dialog replacement if possible.</p>

<p>Before running pppconfig you should know what sort of authentication your isp requires, the username and password that they want you to use, and the phone number. If they require you to use chat authentication, you will also need to know the login and password prompts and any other prompts and responses required for login. If you can't get this information from your isp you could try dialing in with minicom and working through the procedure until you get the garbage that indicates that ppp has started on the other end.</p>
<p><b>pppconfig</b> allows you to configure connections to multiple providers. For example, you might call your isp 'provider', your employer 'theoffice' and your university 'theschool'. Then you can connect to your isp with 'pon', your office with 'pon theoffice', and your university with 'pon theschool'.</p>
<p>It can determine which serial port your modem is on, but the serial port must already be configured. This is normally done when installing Linux.</p>
<p>It can help you set your nameservers, or, if your ISP uses 'dynamic DNS', it can set up ppp to use that.</p>
<p>It can configure ppp for demand dialing, so that your ppp connection will come up automatically. It will not, however, start pppd for you. You must still start pppd yourself ('pon' will do it). Pppd will then wait in the background for you to attempt to access the Net and bring up the link.</p>
<p>If you select &quot;Static&quot; in the &quot;Configure Nameservers&quot; screen pppconfig will create a file in the /etc/ppp/resolv directory named after the provider you are configuring and containing &quot;nameserver&quot; lines for each of the IP numbers you gave. This file will be substituted for /etc/resolv.conf when the connection comes up. The provider name is passed in the ipparam variable so that 0dns-up knows which file to use. The original resolv.conf will be put back when the connection goes down. You can edit this file if you wish and add such things as &quot;search&quot; or &quot;domain&quot; directives or additional nameservers. Be sure and read the resolv.conf man page first, though. The &quot;search&quot; and &quot;domain&quot; directives probably do not do what you think they do.</p>
<p>If you select &quot;dynamic&quot; in the &quot;Configure Nameservers&quot; screen pppconfig will configure pppd for 'dynamic DNS' and create a file in the /etc/ppp/resolv directory named after the provider you are configuring but containing nothing. When the connection comes up the nameservers supplied by your ISP will be added and the file substituted for /etc/resolv.conf. You can edit this file if you wish and add such things as &quot;search&quot; or &quot;domain&quot; directives or additional nameservers.</p>
<p>If you select &quot;None&quot; in the &quot;Configure Nameservers&quot; screen pppconfig will create no file in /etc/ppp/resolv and will leave /etc/resolv.conf alone. ipparam is not set to the provider name and so is free for the administrator to use.</p>
 <h2>FILES</h2>
<p><b>/etc/ppp/peers/provider</b> is the standard pppd options file for the default service provider.</p>
<p><b>/etc/ppp/peers/&lt;name&gt;</b> is the pppd options file for the provider that you have named &lt;name&gt;.</p>
<p><b>/etc/ppp/peers/provider.bak</b> is a backup copy of /etc/ppp/peers/provider.</p>
<p><b>/etc/chatscripts/provider</b> is the standard chat script for the default service provider.</p>
<p><b>/etc/chatscripts/&lt;name&gt;</b> is the chat script for the provider that you have named &lt;name&gt;.</p>
<p><b>/etc/chatscripts/provider.bak</b> is a backup copy of /etc/chatscripts/provider.</p>
<p><b>/etc/ppp/resolv</b> is a directory where resolv.conf files for each provider are stored.</p>
<p><b>/etc/ppp/ip-up.d/0dns-up</b> is a script that arranges for the correct resolv.conf file to be copied into place when a connection comes up.</p>
<p><b>/etc/ppp/ip-down.d/0dns-down</b> is a script that arranges for the original resolv.conf file to be copied into place when a connection goes down.</p>
<p><b>/etc/init.d/dns-clean</b> is a script that runs 0dns-down at bootup to clean up any mess left by a crash.</p>
<p><b>/var/run/pppconfig</b> is a directory where temporary files created by 0dns-up are stored.</p>
<p><b>/var/run/pppconfig/resolv.conf.bak.&lt;provider&gt;</b> is a backup copy of the original resolv.conf file. 0dns-down restores /etc/resolv.conf from it.</p>
<p><b>/var/run/pppconfig/0dns.&lt;provider&gt;</b> is a backup copy of the resolv.conf file for &lt;provider&gt;. 0dns-down uses it to determine if /etc/resolv.conf has been overwritten by another process.</p>
<p><b>/etc/ppp/pap-secrets</b> and <b>/etc/ppp/chap-secrets</b> are described in the pppd documentation. pppconfig may add lines to these files and will change lines that it previously added.</p> <h2>NOTES</h2>
<p><b>pppconfig</b> requires pppd 2.3.7 or higher.</p> <h2>TO DO</h2>
<p>Add full support for MSCHAP.</p> <h2>BUGS</h2>
<p>Don't tell pppconfig to find your modem while pppd is running.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-chat/">chat</a>(8), gpppon(1), <a href="/docs/linux/man/1-plog/">plog</a>(1), <a href="/docs/linux/man/1-poff/">poff</a>(1), <a href="/docs/linux/man/1-pon/">pon</a>(1), <a href="/docs/linux/man/8-pppd/">pppd</a>(8),</b> and <b><a href="/docs/linux/man/1-whiptail/">whiptail</a>(1).</b></p> <h2>AUTHOR</h2>
<p><b>pppconfig</b> was written by John Hasler &lt;jhasler@debian.org&gt;.</p> <h2>COPYRIGHT</h2>
<p><b>This man page may be treated as if it were</b> <b>in the public domain. I waive all rights.</b></p>
