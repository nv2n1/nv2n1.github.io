---
title: "libvdeplug_null(1)"
name: "libvdeplug_null"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_null/"
description: "libvdeplug_null – network terminator plug"
---

<p>libvdeplug_null – network terminator plug</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_null.so</code></pre><h2>DESCRIPTION</h2>
<p>This is a libvdeplug module implementing a networking sink/terminator.</p>
<p>This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><b>null://</b>
</p>
<p>This plug does not generate any networking traffic and all the packets sent to this plug get dropped.</p>
 <h2>EXAMPLES</h2>
<p>This command creates a switch (without the null plug the command vde_plug adds the stream stdin/stdout as a node of the switch). <b>vde_plug null:// switch://tmp/myswitch</b></p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
