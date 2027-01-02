---
title: "gensio_is_authenticated(3)"
name: "gensio_is_authenticated"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_is_authenticated/"
description: "gensio_get_type, gensio_get_child, gensio_is_client, gensio_is_reliable, gensio_is_packet, gensio_is_authenticated, gensio_is_encrypted, gensio_is_message, gensio_is_mux – Return general information about a gensio"
---

<p>gensio_get_type, gensio_get_child, gensio_is_client, gensio_is_reliable, gensio_is_packet, gensio_is_authenticated, gensio_is_encrypted, gensio_is_message, gensio_is_mux – Return general information about a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>const char *gensio_get_type(struct gensio *io,</b></dt> 
<dd><b>unsigned int depth);</b></dd> 
<dt><b>struct gensio *gensio_get_child(struct gensio *io,</b></dt> 
<dd><b>unsigned int depth);</b></dd> 
<dt><b>bool gensio_is_client(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_reliable(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_packet(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_authenticated(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_encrypted(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_message(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_is_mux(struct gensio *io);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_get_type</b> return the type string for the gensio (if <i>depth</i> is 0) or one of its children <i>(depth &gt; 0).</i> Returns NULL if the depth is greater than the number of children.</p>
<p><b>gensio_get_child</b> returns the given child of the gensio, returns NULL if the <i>depth</i> is greater than the number of children.</p>
<p><b>gensio_is_client</b> returns true if the gensio a client or false if it is a server.</p>
<p><b>gensio_is_reliable</b> return true if the genio is reliable (won't loose data). Serial devices are not considered reliable, nor is UDP. Pretty much everything else is, because they won't drop data and are flow-controlled.</p>
<p><b>gensio_is_packet</b> returns if the genio is packet-oriented. In a packet-oriented genio, if one side writes a chunk of data, when the other side does a read it will get the same chunk of data as a single unit assuming it's buffer sizes are set properly.</p>
<p><b>gensio_is_authenticated</b> return true if the remote end authenticated, false if not. In the SSL case, this means that the remote certificate was received and verified (client and server, see gensio(5) SSL section for details). For certauth server, this means that the authentication successfully authenticated the certauth client by either certificate or password.</p>
<p><b>gensio_is_encrypted</b> returns true if the connection is encrypted, false if not.</p>
<p><b>gensio_is_message</b> returns if the genio is message-oriented. In a message-oriented genio, a write can explicitly mark message boundaries, these are delivered to the reader with those boundaries set. See gensio(5) for details on how this works.</p>
<p><b>gensio_is_mux</b> return true if the genio is capable of multiplexing, meaning that it accepts an gensio_alloc_channel() call.</p>
<p>Note that for the &quot;gensio_is_xxx&quot; type of requests, the properly is usually inherited from the child. So if you run a telnet gensio on top of an SSL gensio, the telnet gensio will return true for <b>gensio_is_encrypted</b> because SSL is encrypted.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_os_funcs(3)</p>
