---
title: "libvdeplug_ptp(1)"
name: "libvdeplug_ptp"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_ptp/"
description: "libvdeplug_ptp – vdeplug module for point to point connections"
---

<p>libvdeplug_ptp – vdeplug module for point to point connections</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_ptp.so</code></pre><h2>DESCRIPTION</h2>
<p>This module interconnects two vde supporting tools by a point to point communication line. This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><br/>
<b>ptp://</b><i>path_of_the_socket</i></p>
 <h2>EXAMPLES</h2>
<p><b>ptp:///tmp/sock</b> <br/> The same vde_plug_url can be used at both ends of the connection. The first program creates the socket <b>/tmp/sock</b>. The second program connects to <b>/tmp/sock</b>, when it discovers that the socket already exists.</p> <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
