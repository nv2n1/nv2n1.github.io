---
title: "shorewall-init(8)"
name: "shorewall-init"
section: "8"
letter: "s"
url: "/docs/linux/man/8-shorewall-init/"
description: "shorewall-init – Companion package"
---

<p>shorewall-init – Companion package</p> <h2>SYNOPSIS</h2>
<pre><code>shorewall-init [start|stop]</code></pre><h2>DESCRIPTION</h2>
<p>Shorewall-init is an optional package (added in Shorewall 4.4.10) that can be installed along with Shorewall, Shorewall6, Shorewall-lite and/or Shorewall6-lite. It provides two key features:</p>

<p>1.It can close (stop) the firewall during boot prior to starting the network. This can prevent unwanted connections from being accepted after the network comes up but before the firewall is started.</p>

<p>2.It can interface with your distribution's ifup/ifdown scripts and/or NetworkManager to allow firewall actions when an interface starts or stops.</p>
<p>These two capabilities can be enabled separately.</p>
<p>After you install the shorewall-init package, you can activate it by modifying the Shorewall-init configuration file:</p>

<p>•On Debian-based system, the file is /etc/default/shorewall-init.</p>

<p>•On other systems, the file is /etc/sysconfig/shorewall-init.</p>
<p>To activate the safe boot feature, edit the configuration file and set PRODUCTS to a space-separated list of Shorewall products that you want to be closed before networking starts.</p>
<p>Example:</p>
<p>PRODUCTS=&quot;shorewall shorewall6&quot;</p>
<p>You also must insure that the compiled scripts for the listed products are compiled using Shorewall 4.4.10 or later.</p>
<p>Shorewall</p>
<p><b>shorewall compile</b></p>
<p>Shorewall6</p>
<p><b>shorewall6 compile</b></p>
<p>Shorewall-lite</p>
<p>On the administrative system, enter the command <b>shorewall export firewall</b> from the firewall's configuration directory.</p>
<p>Shorewall6-lite</p>
<p>On the administrative system, enter the command <b>shorewall6 export firewall</b> from the firewall's configuration directory.</p>
<p>The second feature (ifup/ifdown and NetworkManager integration) should only be activated on systems that do not use a link status monitor line swping or LSM.</p>

<p>•Edit the configuration file and set IFUPDOWN=1</p>
<p>For NetworkManager integration, you will want to disable firewall startup at boot and delay it to when your interface comes up. For this to work correctly, you must set the required or the optional option on at least one interface then:</p>

<p>•On Debian-based systems, edit /etc/default/<i>product</i> for each <i>product</i> listed in the PRODUCTS setting and set <b>startup=0</b>.</p>

<p>•On other systems, use the distribution's service control tool (insserv, chkconfig, etc.) to disable startup of the products listed in the PRODUCTS setting.</p>
<p>On a laptop with both Ethernet and wireless interfaces, you will want to make both interfaces optional and set the REQUIRE_INTERFACE option to Yes in <b>shorewall.conf</b>[1](5) or <b>shorewall6.conf</b>[1] (5). This causes the firewall to remain stopped until at least one of the interfaces comes up.</p> <h2>FILES</h2>
<p>/etc/default/shorewall-init (Debian-based systems) or /etc/sysconfig/shorewall-init (other distributions)</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-shorewall/">shorewall</a>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>shorewall.conf</dd>
</dl>
<p>https://shorewall.org/manpages/shorewall.conf.html</p>
