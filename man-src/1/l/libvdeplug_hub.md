---
title: "libvdeplug_hub(1)"
name: "libvdeplug_hub"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_hub/"
description: "libvdeplug_hub – multiplexing vdeplug module: hub"
---

<p>libvdeplug_hub – multiplexing vdeplug module: hub</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_hub.so</code></pre><h2>DESCRIPTION</h2>
<p>This is a libvdeplug multiplex module implementing a virtual networking hub.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><b>hub://[<i>path</i>]</b>
<br/>
<b>hub://[<i>path</i>]<b>[</b>[<i>OPTION</i>][<b>/</b><i>OPTION</i>][<b>/</b><i>OPTION</i>]...<b>]</b></b>
</p>
<p>If <i>path</i> is omitted the path of the hub is /tmp/vdenode_$USERNAME (e.g. /tmp/vdenode_john if the username is john).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>mode=</b><i>MODE</i></dt> 
<dd>define the permissions for the hub (see chmod). MODE is an octal number. The standard permission mask is: 0600 (only processes owning to the same user can join the network).</dd> 
<dt><b>dirmode=</b><i>DIRMODE</i></dt> 
<dd>define the permissions for the hub control directory(see chmod). MODE is an octal number. If omitted, is computed from mode.</dd> 
<dt><b>grp=</b><i>GROUP</i></dt> 
<dd>define the group ownership of the hub.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>hub:///tmp/hub</b> <br/> Other virtual machines, namespaces or vde_plug can join this hub using <b>vde:///tmp/hub</b> or simply <b>/tmp/hub</b> <br/> <b>hub:///tmp/hub[mode=0666]</b> <br/> It is the same hub, but everybody is allowed to connect their processes.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
