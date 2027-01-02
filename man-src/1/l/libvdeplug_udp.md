---
title: "libvdeplug_udp(1)"
name: "libvdeplug_udp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_udp/"
description: "libvdeplug_udp – vdeplug module for point to point connections using UDP"
---

<p>libvdeplug_udp – vdeplug module for point to point connections using UDP</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_udp.so</code></pre><h2>DESCRIPTION</h2>
<p><b>libvdeplug_udp</b> creates a point to point connection between two vde supporting tools using UDP. This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The network connection created by this module is not encrypted so the data transferred can be intercepted by network analyzer programs.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><br/>
<b>udp://</b>&quot;[<i>src_address</i><b>:</b>]<i>src_port</i><b>-&gt;</b><i>dest_address</i><b>:</b><i>dest_port</i>&quot;</p>
 <h2>EXAMPLES</h2>
<p><b>udp://&quot;2000-&gt;host_b.domain_b.org:3000&quot;</b> <br/> <b>udp://&quot;3000-&gt;host_a.domain_a.org:2000&quot;</b> <br/> These are the vde_plug_urls to use at host_a.domain_a.org and host_b.domain_b.org respectively to create a connection between port 2000 at host_a and port 3000 at port_b.</p>
 <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_switch</b>(1), <b>vde_plug</b>(1),</p>
