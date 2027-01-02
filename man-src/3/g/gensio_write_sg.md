---
title: "gensio_write_sg(3)"
name: "gensio_write_sg"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gensio_write_sg/"
description: "gensio_write – Write data to a gensio"
---

<p>gensio_write – Write data to a gensio</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;gensio/gensio.h&gt;</code></pre><dl> 
<dt><b>int gensio_write(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>const void *buf, gensiods buflen,</b> <br/> <b>const char *const *auxdata);</b></dd>
</dl><p>struct gensio_sg {</p><pre><code>const void *buf;
gensiods buflen;
};</code></pre><dl> 
<dt><b>int gensio_write_sg(struct gensio *io, gensiods *count,</b></dt> 
<dd><b>const struct gensio_sg *sg, gensiods sglen,</b> <br/> <b>const char *const *auxdata);</b></dd>
</dl><h2>DESCRIPTION</h2>
<p>Write data to the given gensio. The data is in <i>buf</i> and the length of the data is in <i>buflen.</i> Note that <b>gensio_write</b> may not write all of the data given, depending on the gensio type and the internal buffer space. It will return the number of bytes actually written in <b>count</b> which may be NULL if you don't care. (Hint: you should almost always care.)</p>
<p>If <b>gensio_write</b> is unable to write the full amount of data, you should generally buffer the unwritten data and call <b>gensio_set_write_callback_enable(3)</b> to know when you can write the rest of the data. Many applications always buffer the data and enable the write callback to do the write and then disable the write callback when all data is written, for consistency.</p>
<p><b>gensio_write</b> will never block, if it cannot write all the data it will write what it can and return.</p>
<p><b>auxdata</b> is used to pass in gensio specific auxiliary data, such as the stream number for SCTP or whether the data is out of band data for SCTP or TCP.</p>
<p><b>gensio_write_sg</b> is like <b>gensio_write,</b> but it takes a scatter-gather structure to allow you to combine multiple chunks of data without copying. Note that if you get a partial write, you must figure out where the write ended in your scatter-gather list and start the next write from there.</p> <h2>RETURN VALUES</h2>
<p>Zero is returned on success, or a gensio error on failure.</p> <h2>SEE ALSO</h2>
<p>gensio_err(3), gensio(5)</p>
