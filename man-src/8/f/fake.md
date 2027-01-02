---
title: "fake(8)"
name: "fake"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fake/"
description: "fake – IP address takeover tool"
---

<p>fake – IP address takeover tool</p> <h2>SYNOPSIS</h2>
<pre><code>fake [remove] IP_ADDRESS</code></pre><h2>DESCRIPTION</h2>
<p>The <b>fake</b> utility enables the switching in of a backup server by bringing up an additional interface and using ARP spoofing to take over <i>IP_ADDRESS</i>.</p>
<p>Variants of the script have been used extensively at Zip World (http://www.zipworld.com.au/) for backing up mail, web and proxy servers. Although this system has been shown to work you are well advised to test the system thoroughly before putting it into production.</p>
<p>Please read the documents in <i>/usr/share/doc/fake/</i> for an explanation of how <b>fake</b> works and for a discussion of issues surrounding its use.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>remove</b></dt> 
<dd>Stop the takeover of an IP address. Without this option, fake starts the takeover of an IP address.</dd>
</dl> <h2>GLOBAL CONFIGURATION FILE</h2>
<p>The global configuration file is in <i>/etc/fake/.fakerc</i>. The settings there are overridden by those in <i>${HOME}/.fakerc</i>. Here is a sample configuration file.</p>
<pre>############################################################
# Set up basic environment for fake
# Variables are set as bash variables
# i.e. &lt;VARIABLE&gt;=&lt;value&gt;
#
# Must set:
#  ARP_DELAY: Delay in seconds between gratuitous ARP
#  PID_DIR: Directory where PID files are kept
#  INSTANCE_CONFIG_DIR: Directory where specific
#   configuration files for an IP address takeover are kept
#  CLEAR_ROUTERS_FILE: New line delimited list of routers to rsh
#    to and execute &quot;clear arp-cache&quot;
#  FAKE_RSH: Programme to use to &quot;rsh&quot; to another machine
#    to obtain macaddress by running ifconfig
#
# PATH can be set here to ensure that send_arp is in the
#  path
############################################################
FAKE_HOME=&quot;/etc/fake&quot;
#PATH=/sbin:/usr/sbin:/bin:/usr/bin
ARP_DELAY=1
CLEAR_ROUTERS_FILE=&quot;$FAKE_HOME/clear_routers&quot;
PID_DIR=&quot;/var/run&quot;
INSTANCE_CONFIG_DIR=&quot;$FAKE_HOME/instance_config&quot;
#Only needed if you wish to send gratuitous ARP
#advertising the &quot;real&quot; mac address when turning fake off
#FAKE_RSH=ssh
</pre> <h2>INSTANCE CONFIGURATION</h2>
<p>To configure an instance of <b>fake</b>, create <i>/etc/fake/instance_config/&lt;IP-address-to-take-over&gt;.cfg</i> with the following format:</p>
<pre>SPOOF_IP=&lt;IP-address-to-take-over&gt;
</pre>
<p>The SPOOF_IP variable must contain the same IP address as appears in the name of the file. This is checked at run time.</p>
<pre>IFCONFIG=TRUE|FALSE
SPOOF_NETMASK=&lt;netmask-of-network-that-IP-address-to-take-over-is-on&gt;
TARGET_INTERFACE=&lt;interface-to-bring-up&gt;
</pre>
<p>If the IFCONFIG variable is set to <b>TRUE</b>, the address specified by SPOOF_IP will be brought up on the interface specified by TARGET_INTERFACE; SPOOF_NETMASK and TARGET_INTERFACE must also be defined.</p>
<p>For obvious reasons it is very important that the TARGET_INTERFACEs of running instances of <b>fake</b> all be different from one another.</p>
<p>Optionally if you wish to <b>rsh</b> to the main server and advertise the &quot;real&quot; MAC address when turning <b>fake</b> off then set the following;</p>
<pre>FOREIGN_INTERFACE=&lt;interface-on-foreign-host-with-MAC-address-to-use&gt;
FOREIGN_ARP=&lt;number-of-ARPs-to-send-with-real-MAC-address&gt;
</pre><p>To use this last feature in an automated fashion you will need to be able to $FAKE_RSH to $SPOOF_IP from the host that <b>fake</b> runs on without manual authentication. With <b>rsh</b> this is typically achived using <i>.rhosts</i>; with <b>ssh</b> an RSH key with an empty passphrase can be employed.</p><p>Here is an example of <i>/etc/fake/instance_config/203.12.97.7.cfg</i>:</p>
<pre>SPOOF_IP=203.12.97.7
IFCONFIG=TRUE
SPOOF_NETMASK=255.255.255.0
TARGET_INTERFACE=eth0:2
FOREIGN_INTERFACE=eth0
FOREIGN_ARP=5
</pre> <h2>ACTIVATION</h2>
<p>To activate <b>fake</b>, run:</p>
<pre>fake &lt;IP-address-to-take-over&gt; &amp;
</pre>
<p>Logs will be made to the local0.notice syslog facility.</p>
<p>On startup you should see messages in the syslog; running <b>ifconfig</b> should show the new interface; running <b>route</b> should show a route for the spoofed IP address on the new interface (which is needed so the machine that <b>fake</b> is running on can communicate correctly to this IP address); and running <b>tcpdump -i &lt;interface&gt; arp</b> should show the gratuitous ARP packets.</p> <h2>DEACTIVATION</h2>
<p>To deactivate, run:</p>
<pre>fake remove &lt;IP-address-to-take-over&gt;
</pre>
<p>As of version 1.1.2 the <b>fake</b> process can be sent a SIGTERM or SIGHUP to effect the removal.</p>
<p>On removal you should see a message in the syslog; <b>ifconfig</b> should show that the new interface has been removed; <b>route</b> should show that the new route has been removed; and <b>tcpdump</b> should show that the gratuitous ARP has stopped.</p>
<p><b>Note:</b> Activating <b>fake</b> multiple times with the same arguments has the same effect as activating it once. Similarly, deactivating fake multiple times with the same arguments has the same effect as deactivating it once.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/fake/.fakerc</i></dt> 
 
<dt><i>/etc/fake/clear_routers</i></dt> 
 
<dt><i>/etc/fake/instance_config/&lt;IP-address&gt;.cfg</i></dt> 
 
<dt><i>/var/run/fake.&lt;IP-address&gt;.pid</i></dt> 

</dl> <h2>AUTHOR</h2>
<p>Horms &lt;horms@verge.net.au&gt;</p>
