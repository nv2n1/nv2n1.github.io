---
title: "gensio_acc_is_reliable(3)"
name: "gensio_acc_is_reliable"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_is_reliable/"
description: "gensio_acc_get_type, gensio_acc_is_reliable, gensio_acc_is_packet, gensio_acc_is_message, gensio_acc_is_mux – Return general information about a gensio accepter"
---

<p>gensio_acc_get_type, gensio_acc_is_reliable, gensio_acc_is_packet, gensio_acc_is_message, gensio_acc_is_mux – Return general information about a gensio accepter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>const char *gensio_acc_get_type(struct gensio *io,</b></dt> 
<dd><b>unsigned int depth);</b></dd> 
<dt><b>bool gensio_acc_is_reliable(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_acc_is_packet(struct gensio *io);</b></dt> 
 
<dt><b>bool gensio_acc_is_mux(struct gensio *io);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_acc_get_type</b> return the type string for the gensio accepter (if <i>depth</i> is 0) or one of its children <i>(depth &gt; 0).</i> Returns NULL if the depth is greater than the number of children.</p>
<p><b>gensio_acc_is_reliable</b> return true if the genios produce by this accepter are reliable. See gensio_is_reliable(3) for details.</p>
<p><b>gensio_acc_is_packet</b> returns if the genios produce by this accepter are packet-oriented. See gensio_is_packet(3) for details.</p>
<p><b>gensio_acc_is_message</b> returns if the genios produce by this accepter are message-oriented. See gensio_is_message(3) for details.</p>
<p><b>gensio_acc_is_mux</b> returns if the genios produced by this accepter are capable of multiplexing. See gensio_is_mux(3) for details.</p>
 <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_get_type(3), gensio_is_reliable(3), gensio_is_packet(3), gensio_is_message(3)</p>
