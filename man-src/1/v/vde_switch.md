---
title: "vde_switch(1)"
name: "vde_switch"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_switch/"
description: "vde_switch – Virtual Distributed Ethernet switch"
---

<p>vde_switch – Virtual Distributed Ethernet switch</p> <h2>SYNOPSIS</h2>
<pre><code>vde_switch [ -hub ] [ -sock commdirpath ] [ -mod octal-mode ] [ -group NAME ] [ -tap interface ] [ -daemon ]</code></pre><h2>DESCRIPTION</h2>
<p>A <b>vde_switch</b> is a virtual switch for the vde architecture. <br/> A vde network can include several vde_switches running on different (real) computers. vde_switches can be connected by vde cables (see <b>vde_plug (1)</b> ). <br/> Supported architecture for VDE end nodes include: real linux boxes (through the tuntap interface), bochs, qemu and MPS virtual machines. <br/> VDE is useful to create networks of heterogeneous virtual machines as well as as a general tunneling tool -- all the ethernet based protocols work by this kind of tunnel -- and also as a tool for mobility. In fact VDE creates an overlay network where users can keep their IP addresses despite of the change of IP addresses on the interfaces.</p>
<p>vde_switch needs root privileges to open a tap interface, can be run by users when no -tap option is specified.</p>
<p>vde-2 has several features: VLAN, Fast Spanning Tree Protocol, command line management (on console for foreground switches, on a terminal for daemonized switches). If a vde_switch run in foreground mode simply type return to have the prompt. For daemons there is the -M option to specify the management socket. Unixterm is the tool to start a terminal for the management. Type &quot;help&quot; at the prompt for a list of possible options.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-hub</b></dt> 
<dd>turn off the switch engine. It operates as a hub.</dd> 
<dt><b>-sock <i>commdirpath</i></b></dt> 
<dd>specify the directory when comm socket are created. The default value is &quot;/tmp/vde.ctl&quot;</dd> 
<dt><b>-mod <i>octalmode</i></b></dt> 
<dd>specify the octal permissions for the comm sockets.</dd> 
<dt><b>-group <i>NAME</i></b></dt> 
<dd>specify the group owner for the comm socket. The default value is the current user's primary group</dd> 
<dt><b>-tap <i>interface</i></b></dt> 
<dd>connect the specified tuntap interface to this vde_switch (needs root privileges) It is possible to specify several tap interfaces, comma separated.</dd> 
<dt><b>-daemon</b></dt> 
<dd>Run as a daemon. Use syslog for logging.</dd> 
<dt><b>-f rcfile</b></dt> 
<dd>rc file to set the initial switch configuration. This rc file has the same syntax of the command line interface.</dd> 
<dt><b>-h</b></dt> 
<dd>help. Please use it for a more complete list of options. vde_switch is a modular program, options vary depending of the compiled-in modules.</dd>
</dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1), <b>vde_plug2tap</b>(1), <b>vdeq</b>(1), <b>dpipe</b>(1), <b>unixterm</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt; <br/> VDE started as an enhancement of uml_switch by Jeff Dike and others. VDE-2 has been almost completely rewritten but maybe some statements come from the historical source. So, some copyright and thanks also for Dike&amp;Co.</p>
