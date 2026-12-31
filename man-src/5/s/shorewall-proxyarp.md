---
title: "shorewall-proxyarp(5)"
name: "shorewall-proxyarp"
section: "5"
letter: "s"
url: "/docs/linux/man/5-shorewall-proxyarp/"
description: "proxyarp – Shorewall Proxy ARP file"
---

<p>proxyarp – Shorewall Proxy ARP file</p> <h2>SYNOPSIS</h2>
<pre><code>/etc/shorewall/proxyarp</code></pre><h2>DESCRIPTION</h2>
<p>IPv4 only.</p>
<p>This file is used to define Proxy ARP. There is one entry in this file for each IP address to be proxied.</p>
<p>The columns in the file are as follows.</p>
<p><b>ADDRESS</b> - <i>address</i></p>
<p>IP Address.</p>
<p><b>INTERFACE</b> - <i>interface</i> (Optional as of Shorewall 4.4.16)</p>
<p>Local interface where system with the ip address in ADDRESS is connected. This column is only required when HAVEROUTE is set to <b>No</b> (<b>no</b>) or is left empty.</p>
<p><b>EXTERNAL</b> - <i>interface</i></p>
<p>External Interface to be used to access this system from the Internet.</p>
<p><b>HAVEROUTE</b> - [<b>-</b>|<b>Yes</b>|<b>No</b>]</p>
<p>If there is already a route from the firewall to the host whose address is given, enter <b>Yes</b> or <b>yes</b> in this column. Otherwise, enter <b>no</b> or <b>No</b> or leave the column empty and Shorewall will add the route for you. If Shorewall adds the route, its persistence depends on the value of the<b>PERSISTENT</b> column contains <b>Yes</b>; otherwise, <b>shorewall stop</b> or <b>shorewall clear</b> will delete the route.</p>
<p><b>PERSISTENT</b> - [<b>-</b>|<b>Yes</b>|<b>No</b>]</p>
<p>If HAVEROUTE is <b>No</b> or <b>no</b>, then the value of this column determines if the route added by Shorewall persists after a <b>shorewall stop</b> or a <b>shorewall clear</b>. If this column contains <b>Yes</b> or <b>yes</b> then the route persists; If the column is empty or contains <b>No</b> or <b>no</b> then the route is deleted by <b>shorewall stop</b> or <b>shorewall clear</b>.</p> <h2>EXAMPLE</h2>
<p>Example 1:</p>
<p>Host with IP 155.186.235.6 is connected to interface eth1 and we want hosts attached via eth0 to be able to access it using that address.</p> <pre>       #ADDRESS        INTERFACE       EXTERNAL
       155.186.235.6   eth1            eth0</pre> <h2>FILES</h2>
<p>/etc/shorewall/proxyarp</p> <h2>SEE ALSO</h2>
<p><b>https://shorewall.org/ProxyARP.htm</b>[1]</p>
<p><b>https://shorewall.org/configuration_file_basics.htm#Pairs</b>[2]</p>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>https://shorewall.org/ProxyARP.htm</dd>
</dl>
<p>https://shorewall.org/ProxyARP.htm</p>
<dl> 
<dt> 2.</dt> 
<dd>https://shorewall.org/configuration_file_basics.htm#Pairs</dd>
</dl>
<p>https://shorewall.org/configuration_file_basics.htm#Pairs</p>
