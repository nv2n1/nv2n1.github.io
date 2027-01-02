---
title: "vde_autolink(1)"
name: "vde_autolink"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vde_autolink/"
description: "vde_autolink – automatically create and maintain vde connections"
---

<p>vde_autolink – automatically create and maintain vde connections</p> <h2>DESCRIPTION</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display this help</dd> 
<dt><b>-f</b>, <b>--rcfile</b></dt> 
<dd>Configuration file (overrides /etc/vde_autolink.rc and ~/.vde_autolinkrc)</dd> 
<dt><b>-d</b>, <b>--daemon</b></dt> 
<dd>Daemonize vde_autolink once run</dd> 
<dt><b>-p</b>, <b>--pidfile</b> PIDFILE</dt> 
<dd>Write pid of daemon to PIDFILE</dd> 
<dt><b>-M</b>, <b>--mgmt</b> SOCK</dt> 
<dd>Path of the management UNIX socket</dd> 
<dt><b>--mgmtmode</b> MODE</dt> 
<dd>Management UNIX socket access mode (octal)</dd> 
<dt><b>-s</b>, <b>--sock</b></dt> 
<dd>[*] Attach to this vde_switch socket</dd> 
<dt><b>-S</b>, <b>--switchmgmt</b></dt> 
<dd>[*] Attach to this vde_switch management socket</dd>
<dd>[*] == Required option! <b>-h</b>, <b>--help</b> Display this help <b>-f</b>, <b>--rcfile</b> Configuration file (overrides /etc/vde_autolink.rc and ~/.vde_autolinkrc) <b>-d</b>, <b>--daemon</b> Daemonize vde_autolink once run <b>-p</b>, <b>--pidfile</b> PIDFILE Write pid of daemon to PIDFILE <b>-M</b>, <b>--mgmt</b> SOCK Path of the management UNIX socket</dd></dl>
<dl> 
<dt><b>--mgmtmode</b> MODE</dt> 
<dd>Management UNIX socket access mode (octal)</dd> 
<dt><b>-s</b>, <b>--sock</b></dt> 
<dd>[*] Attach to this vde_switch socket</dd> 
<dt><b>-S</b>, <b>--switchmgmt</b></dt> 
<dd>[*] Attach to this vde_switch management socket</dd>
<dd>[*] == Required option!</dd></dl> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1),</p> <h2>AUTHORS</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;.</p>
<p>vde_autolink is a VDE component by Luca Bigliardi</p>
