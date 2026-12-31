---
title: "zeppelin(8)"
name: "zeppelin"
section: "8"
letter: "z"
url: "/docs/linux/man/8-zeppelin/"
description: "zeppelin – ATM LAN Emulation client demon (LED) Zeppelin"
---

<p>zeppelin – ATM LAN Emulation client demon (LED) Zeppelin</p> <h2>SYNOPSIS</h2>
<pre><code>zeppelin [-b ] [-c LECS_address | -s LES_address] [-e esi] [-n VLAN_name] [-m mesg_mask] [-l listen_address | selector] [-i interface_number] [-I physical_interface_number] [-t 1516|1580|4544|9234|18190] [-1 ] [-2 ] [-p ] [-F logfile] [-f Fore_specific_name]</code></pre><h2>DESCRIPTION</h2>
<p>A LAN Emulation Client is an entity in an ATM endstation that performs data forwarding, address resolution and other control functions. It uses the LUNI interface when communicating with other components in emulated LANs. It provides upper protocol layers a MAC like interface similar to IEEE 802.3/Ethernet or IEEE 802.5/Token Ring LAN.</p>
<p>LAN Emulation client code is divided into two parts: user space application LAN Emulation Demon called (LED) <b><a href="/docs/linux/man/8-zeppelin/">zeppelin</a>(8)</b>, and the kernel component. <b>Zeppelin</b> is responsible for control operations needed in LAN Emulation clienthood. It forms the necessary VCCs and receives all the LE control frames and acts accordingly. It also controls the operation of the LEC kernel component.</p>
<p>Linux LEC supports only Ethernet type of emulated LAN.</p>
<p><b>SIGHUP</b> causes restart of the LEC. All resources are released and <b>zeppelin</b> is started.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b></dt> 
<dd>Run in background (i.e. in a forked child process) after initializing kernel interface.</dd> 
<dt><b>-c </b><i>LECS_address</i><b></b></dt> 
<dd>ATM address of <b><a href="/docs/linux/man/8-lecs/">lecs</a>(8)</b> (Lan Emulation Configuration Server), if not set, Well-Known server address is used.</dd> 
<dt><b>-s </b><i>LES_address</i><b></b></dt> 
<dd>ATM address of <b><a href="/docs/linux/man/8-les/">les</a>(8)</b> (Lan Emulation Server), can be used in bypassing configuration phase in joining emulated Lan i.e <b>lecs</b> address is not used.</dd> 
<dt><b>-e </b><i>esi</i><b></b></dt> 
<dd>Mac address to use when communicating in Emulated LAN. E.g. 00:20:22:23:04:05 .</dd> 
<dt><b>-n </b><i>VLAN_name</i><b></b></dt> 
<dd>Name of the virtual LAN to which joining is requested. This is used in LE_CONFIGURE_REQUEST to LECS or LE_JOIN_RESPONSE to LES, if configuration phase is bypassed.</dd> 
<dt><b>-m </b><i>mesg_mask</i><b></b></dt> 
<dd>Sometimes one wants to know more what is happening in LE daemon e.g. when nothing works. This is a hexadecimal long value setting global message mask. 0 = No messages, ffff = All messages.</dd> 
<dt><b>-l </b><i>listen_address | selector</i><b></b></dt> 
<dd>Local ATM address that zeppelin uses as local binding point in signalling. Use this if you are running more than one client or a set of LE servers. The local ATM address can be specified by either giving the full ATM address or the desired selector byte.</dd> 
<dt><b>-i </b><i>interface_number</i><b></b></dt> 
<dd>Linux LEC supports up to 40+8 network interfaces. The interface_number tells zeppelin to which of these to attach. Ethernet type network interfaces are numbered from &quot;lec0&quot; to &quot;lec39&quot; and Token Ring interfaces are from &quot;lec40&quot; to &quot;lec47&quot;. These parameters are tweakable during the kernel compile, see &lt;linux/atmlec.h&gt;.</dd> 
<dt><b>-I </b><i>physical_interface_number</i><b></b></dt> 
<dd>The physical interface this LANE client should bind to. If your host has multiple ATM network cards, you can use this option to choose which card this zeppelin will use.</dd> 
<dt><b>-t </b><i>MTU</i><b></b></dt> 
<dd>The MTU of ELAN to join. You need to also use <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</b> to set the MTU of the LANE interface.</dd> 
<dt><b>-1</b></dt> 
<dd>Run as LANEv1 client. This is the default.</dd> 
<dt><b>-2</b></dt> 
<dd>Run as LANEv2 client. This is required by MPOA.</dd> 
<dt><b>-p</b></dt> 
<dd>Enable proxy. When started with this option, it is possible to bridge packets between ATM and Ethernet. That is, you can use LANE interfaces with normal bridging. See the Bridging mini-Howto for more info.</dd> 
<dt><b>-F </b><i>logfile</i><b></b></dt> 
<dd>Instead of writing debug messages to <b>stderr</b>, write the messages to the file <b>logfile</b>. Use <b>syslog</b> as the file name to use the <b><a href="/docs/linux/man/3-syslog/">syslog</a>(3)</b> facility.</dd> 
<dt><b>-f </b><i>Fore specific name</i><b></b></dt> 
<dd>The LANE servers on Fore ATM switches can display a special name if a client can supply one. This name shows with command ´conf lane les show advanced´.</dd>
</dl> <h2>TOKEN RING CONSIDERATIONS</h2>
<p>A number of lec interfaces is reserved for Token Ring ELANs when the kernel is compiled with Token Ring (CONFIG_TR) support. See the discussion about interface_number command line option above. The Linux Token Ring LANE client does not support bridging between legacy Token Ring and ATM parts of the ELAN, so using the -p option is not recommended. Token Ring support has received less testing than its Ethernet counterpart.</p> <h2>FILES</h2>
<dl> 
<dt><i>/var/run/lec[interface number].pid</i></dt> 
<dd>The file containing the process id of zeppelin.</dd>
</dl> <h2>BUGS</h2>
<p>John Bonham died 1980 and Led Zeppelin broke.</p>
<p>Please report any other bugs to Heikki Vatiainen &lt;hessu@cs.tut.fi&gt;</p> <h2>AUTHORS</h2>
<p>Marko Kiiskila, TUT &lt;carnil@cs.tut.fi&gt; and Heikki Vatiainen, TUT &lt;hessu@cs.tut.fi&gt;</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-lecs/">lecs</a>(8), <a href="/docs/linux/man/8-mpcd/">mpcd</a>(8), <a href="/docs/linux/man/8-atmsigd/">atmsigd</a>(8), <a href="/docs/linux/man/8-les/">les</a>(8), <a href="/docs/linux/man/7-qos/">qos</a>(7)</p>
