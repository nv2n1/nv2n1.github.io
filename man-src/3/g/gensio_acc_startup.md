---
title: "gensio_acc_startup(3)"
name: "gensio_acc_startup"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_acc_startup/"
description: "gensio_acc_startup – Start a gensio accepter"
---

<p>gensio_acc_startup – Start a gensio accepter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_acc_startup(struct gensio_accepter *acc);</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gensio_acc_startup</b> starts the gensio accepter. A gensio accepter is started not running, you must call this to start it up.</p>
<p>Unlike <b>gensio_open</b> this also enables events from the gensio accepter.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5), gensio_open(3)</p>
