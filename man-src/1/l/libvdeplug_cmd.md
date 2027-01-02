---
title: "libvdeplug_cmd(1)"
name: "libvdeplug_cmd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-libvdeplug_cmd/"
description: "libvdeplug_cmd – vdeplug module: stream a VDE network through a command"
---

<p>libvdeplug_cmd – vdeplug module: stream a VDE network through a command</p> <h2>SYNOPSIS</h2>
<pre><code>libvdeplug_cmd.so</code></pre><h2>DESCRIPTION</h2>
<p>This is the standard vdeplug module to stream a VDE network using a command. This module of libvdeplug4 can be used in any program supporting vde like <b>vde_plug</b>, <b>kvm</b>, <b>qemu</b>, <b>user-mode-linux</b> and <b>virtualbox</b>.</p>
<p>The vde_plug_url syntax of this module is the following:</p>
<p><br/>
<b>cmd://</b><i>command</i></p>
 <h2>EXAMPLES</h2>
<p>Appropriate shell quoting is needed.</p>
<p><b>cmd://&quot;ssh remote.host.org vde_plug vxvde://&quot;</b> <br/> <b>kvm .... -net vde,sock=cmd://&quot;ssh remote.host.org vde_plug vxvde://&quot; ...</b></p>
<p>In these cases ssh should have been configured to require no foreground authentication (see how to set up public key authentication: <a href="/docs/linux/man/1-ssh/">ssh</a>(1) and <a href="/docs/linux/man/1-ssh-keygen/">ssh-keygen</a>(1)).</p>
 <h2>NOTICE</h2>
<p>Virtual Distributed Ethernet is not related in any way with www.vde.com (&quot;Verband der Elektrotechnik, Elektronik und Informationstechnik&quot; i.e. the German &quot;Association for Electrical, Electronic &amp; Information Technologies&quot;).</p> <h2>SEE ALSO</h2>
<p><b>vde_plug</b>(1),</p>
