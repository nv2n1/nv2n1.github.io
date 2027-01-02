---
title: "vdetaplib(1)"
name: "vdetaplib"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vdetaplib/"
description: "vdetaplib – Virtual Distributed Ethernet tap emulation library"
---

<p>vdetaplib – Virtual Distributed Ethernet tap emulation library</p> <h2>SYNOPSIS</h2>
<pre><code>No synopsis</code></pre><h2>DESCRIPTION</h2>
<p><b>vdetaplib</b> is a library that emulates tap (tuntap level2 interface, see in kernel sources Documentation/networking/tun.c) and connects tap virtual interfaces to vde networks.</p>
<p>To use it, the libvdetab.so library must be preloaded (sh, ksh or bash syntax):</p>
<p><br/>
<b>export LD_PRELOAD=/usr/lib/aarch64-linux-gnu/vde2/libvdetap.so</b></p><p>(csh, tchs syntax):</p><p><br/>
<b>setenv LD_PRELOAD /usr/lib/aarch64-linux-gnu/vde2/libvdetap.so</b></p>
<p>If you want to divert all tap requests to a single vde_switch set the variable VDEALLTAP to the vde socket. <br/> (sh, ksh or bash syntax):</p>
<p><br/>
<b>export VDEALLTAP=/tmp/vde.ctl</b></p><p>(csh, tchs syntax):</p><p><br/>
<b>setenv VDEALLTAP /tmp/vde.ctl</b></p>
<p>It is possible to set each single interface to different vde_switches by setting the environment variable with the same name of the interface. <br/> (sh, ksh or bash syntax):</p>
<p><br/>
<b>export tap0=/tmp/vde.ctl</b>
<br/>
<b>export tap1=/tmp/myvde.ctl</b>
<br/>
<b>export ppc=/tmp/ppc.ctl</b></p><p>(csh, tchs syntax):</p><p><br/>
<b>setenv tap0 /tmp/vde.ctl</b>
<br/>
<b>setenv tap1 /tmp/myvde.ctl</b>
<br/>
<b>setenv ppc /tmp/ppc.ctl</b></p>
<p>It is also possible to specify <b>port</b>, <b>group</b> or <b>mode</b> for a given interface setting environment variables as in the following example. <br/> (sh, ksh or bash syntax):</p>
<p><br/>
<b>export tap0_port=5</b>
<br/>
<b>export tap0_group=vde-net</b>
<br/>
<b>export tap0_mode=0660</b></p><p>(csh, tchs, syntax):</p><p><br/>
<b>setenv tap0_port 5</b>
<br/>
<b>setenv tap0_group vde-net</b>
<br/>
<b>setenv tap0_mode 0660</b></p>
<p>The variable to set the specific interface is checked first then VDEALLTAP. VDEALLTAP thus works as a default choice for the vde switch to be used. If VDEALLTAP is not set and there is no specific environment variable (and for tun -- IFF_TUN interfaces) the kernel provided interface is used. In this latter case access to /dev/net/tun is required, generally root access.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vdeq</b>(1).</p> <h2>AUTHOR</h2>
<p>VDE is a project by Renzo Davoli &lt;renzo@cs.unibo.it&gt;</p>
