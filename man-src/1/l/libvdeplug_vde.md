---
title: "libvdeplug_vde(1)"
name: "libvdeplug_vde"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_vde/"
description: "libvdeplug_vde – vdeplug module for vde_switch based networks"
---

<p>libvdeplug_vde – vdeplug module for vde_switch based networks</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_vde.so</code></pre><h2>DESCRIPTION</h2>
<p>This is the standard vdeplug module for vde_switch based networks. This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>. The vde_plug_url syntax of the module is the following:</p>
<p><br/>
<b>vde://</b><i>path_of_the_switch</i>[<b>[</b><i>port#_or_portgroup</i><b>]</b>]</p>
<p>This is the default module for libvdeplug, any string not containing '://' (like a path) is processes by libvdeplug_vde. (e.g. /tmp/vde.ctl is equivalent to vde:///tmp/vde.ctl).</p>
 <h2>EXAMPLES</h2>
<p><b>vde:///tmp/myswitch</b> <br/> This vde_plug_url refers to the vde_switch identified by the directory <b>/tmp/vde_switch</b>. Please note that there are three slashes '///' as 'vde://' is the prefix and the third slash is the first character of the absolute path. <br/> <b>vde://thisswitch[3]</b> <br/> this means the port #3 of the switch whose identifier is <b>thisswitch</b> in the current directory <br/> <b>vde:///var/run/vde.ctl[privatelan]</b> <br/> this is used to create a connetion to the pertgroup <b>privatelan</b> of the switch <b>/var/run/vde.ctl</b>.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1),</p>
