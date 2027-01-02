---
title: "libvdeplug_multi(1)"
name: "libvdeplug_multi"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_multi/"
description: "libvdeplug_multi – multiplexing vdeplug module: multilink"
---

<p>libvdeplug_multi – multiplexing vdeplug module: multilink</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_multi.so</code></pre><h2>DESCRIPTION</h2>
<p>This is a libvdeplug multiplex module implementing a multilink.</p>
<p>The common usage of this module is to support (usually temporary) multiple links between virtual machines or switches. This module can be used to implement hand-offs betweek links: a new link can be set-up and then the old one is closed. When both links are active, packets can be duplicated.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><b>multi://[<i>path</i>]</b>
<br/>
<b>multi://[<i>path</i>]<b>[</b>[<i>OPTION</i>][<b>/</b><i>OPTION</i>][<b>/</b><i>OPTION</i>]...<b>]</b></b>
</p>
<p>If <i>path</i> is omitted the path of the multi is /tmp/vdenode_$USERNAME (e.g. /tmp/vdenode_john if the username is john).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>mode=</b><i>MODE</i></dt> 
<dd>define the permissions for the multilink (see chmod). MODE is an octal number. The standard permission mask is: 0600 (only processes owning to the same user can join the network).</dd> 
<dt><b>dirmode=</b><i>DIRMODE</i></dt> 
<dd>define the permissions for the multilink control directory(see chmod). MODE is an octal number. If omitted, is computed from mode.</dd> 
<dt><b>grp=</b><i>GROUP</i></dt> 
<dd>define the group ownership of the multilink.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>multi:///tmp/multi</b> <br/> Other virtual machines, namespaces or vde_plug can join this multilink using <b>vde:///tmp/hub</b> or simply <b>/tmp/hub</b> <br/> Given two virtual machines using <b>multi:///tmp/vm1</b> and <b>multi:///tmp/vm2</b> respectively, it is possible to connect them using <b>vde_plug /tmp/vm1 /tmp/vm2</b>. If the second virtual machine is running on a remote hosts; <b>ip1.vm2.domain.org</b> and <b>ip2.vm2.domain.org</b> are two ip addresses permitting to reach that remote host using different paths, the command <b>vde_plug /tmp/vm1 = ssh ip1.vm2.domain.org vde_plug /tmp/vm2</b> connects the two vms. In a second time is possible to run <b>vde_plug /tmp/vm1 = ssh ip2.vm2.domain.org vde_plug /tmp/vm2</b> to create another channel on the other path. When both connections are in place packets can arrive duplicated (the upper protocols can manage the problem). Then the process connecting the remotevm using <b>ip1.vm2.domain.org</b> can be killed, completing in this way the (hiccup-less) handoff. <br/> <b>multi:///tmp/multi[mode=0666]</b> <br/> It is the same multilink, but everybody is allowed to connect their processes.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
