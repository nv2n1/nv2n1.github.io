---
title: "libvdeplug_tap(1)"
name: "libvdeplug_tap"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_tap/"
description: "libvdeplug_tap – vdeplug module: tap interface"
---

<p>libvdeplug_tap – vdeplug module: tap interface</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_tap.so</code></pre><h2>DESCRIPTION</h2>
<p>This is the standard vdeplug module to connect a TAP interface. This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>. <b>tunctl</b> or <b>vde_tunctl</b> can be used to preconfigure a TAP device for use by a particular user.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><br/>
<b>tap://</b><i>name_of_tap_interface</i></p>
 <h2>EXAMPLES</h2>
<p><b>tap://mytap</b> <br/> This vde_plug_url refers the tap interface named <b>mytap</b>.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1), <b>tunctl</b>(1), <b>vde_tunctl</b>(1),</p>
