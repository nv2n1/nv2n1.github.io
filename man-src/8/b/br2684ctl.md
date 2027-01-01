---
title: "br2684ctl(8)"
name: "br2684ctl"
section: "8"
letter: "b"
url: "/docs/linux/man/8-br2684ctl/"
description: "br2684ctl – RFC1483/2684 Bridge Daemon"
---

<p>br2684ctl – RFC1483/2684 Bridge Daemon</p> <h2>SYNOPSIS</h2>
<pre><code>br2684ctl [ -b ] [[ -c n ] [ -e 0|1 ] [ -p 0|1 ] [ -s sndbuf ] [ -a [itf].vpi.vci ]] ...</code></pre><h2>PARAMETERS</h2>
<dl> 
<dt><b>-a </b><i>[itf].vpi.vci</i></dt> 
<dd>ATM PVC number, VPI and VCI. (Required)</dd> 
<dt><b>-b</b></dt> 
<dd>Puts the process in the background.</dd> 
<dt><b>-c </b><i>n</i></dt> 
<dd>br2684 interface number such as 0, 1, ... (Required)</dd> 
<dt><b>-e </b><i>0|1</i></dt> 
<dd>Encapsulation method: 0=LLC, 1=VC mux (the default is 0 or LLC)</dd> 
<dt><b>-p </b><i>0|1</i></dt> 
<dd>Payload method: 0=Routed, 1=Bridged (the default is 1 or Bridged)</dd> 
<dt><b>-s </b><i>sndbuf</i></dt> 
<dd>Send buffer size. Default is 8192.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>br2684ctl handles RFC1483/2684 bridged PDUs. This is most often used in ADSL scenarios where <i>usually</i> the subscribers' ethernet traffic is encapsulated in ATM AAL5 (by bridging ADSL modems) according to RFC2684. The subscriber-side ADSL modem can be external with an ethernet connector or an internal ADSL card in a PC. RFC1483 has been obsoleted by RFC2684.</p>
<p>For example it is possible to set up your Linux box to handle several ATM PVC's with bridged-1483 (sometimes referred as SNAP) encapsulation. The Linux network stack might provide DHCP, IP masquerading, IP firewall services or bridge the Ethernet frames just like it had several ethernet interfaces. In fact it can have several (logical) ethernet interfaces, where ATM is just used as a carrier.</p> <h2>USAGE</h2>
<p>br2684ctl creates a new network interface named nas[n] which is bound to an specific ATM PVC. It requires two mandatory arguments: -c, the interface number, and -a, the ATM PVC. It should be noted that the order of the command arguments matter; -c should be followed by -a. You can create as many interfaces as necessary in one go, just make a long command line ;)</p>
<p>For example, following command will create a nas0 interface which uses the ATM PVC with VPI=0 and VCI=401. You need to configure the PVC connection 0.401 on the ATM switch manually.</p>
<p>% br2684ctl -c 0 -a 0.401</p>
<p>The command will only create a new interface nas0. Next step is to assign an IP address and netmask to the interface nas0 using the ifconfig command. Using ifconfig, you can also assign a Ethernet MAC address to the interface nas0, if necessary.</p>
<p>% ifconfig nas0 192.168.2.1 netmask 255.255.255.0</p>
<p>Messages are logged to the LOCAL2 syslog facility.</p> <h2>FILES</h2>
<p>/var/run/br2684ctl-&lt;iface&gt;.pid</p> <h2>NOTES</h2>
<p>This man page is based on a tutorial by by Joonbum Byun &lt;jbyun@megaxess.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-qos/">qos</a></b>(7)</p>
