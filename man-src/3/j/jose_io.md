---
title: "jose_io(3)"
name: "jose_io"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_io/"
description: "jose_io – IO Chaining."
---

<p>jose_io – IO Chaining.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct jose_io_t The interface for chained IO.</p><h3>Typedefs</h3><pre><code>typedef jose_io_t jose_io_auto_t
Defines a jose_io_t which calls jose_io_decref() at end of scope.</code></pre><h3>Functions</h3><p>jose_io_t * jose_io_incref (jose_io_t *io) Increases the reference count of an IO object. void jose_io_decref (jose_io_t *io) Decreases the reference count of an IO object. jose_io_t * jose_io_malloc (jose_cfg_t *cfg, void **buf, size_t *len) Creates a new IO object which collects data into a dynamic buffer. void * jose_io_malloc_steal (void **buf) Steals the buffer created by the jose_io_malloc() IO object. jose_io_t * jose_io_buffer (jose_cfg_t *cfg, void *buf, size_t *len) Creates a new IO object which collects data into a static buffer. jose_io_t * jose_io_file (jose_cfg_t *cfg, FILE *file) Creates a new IO object which writes data into a FILE. jose_io_t * jose_io_multiplex (jose_cfg_t *cfg, jose_io_t **nexts, bool all) Creates a new IO object which multiplexes data into multiple IO objects.</p><h2>Detailed Description</h2>
<p>IO Chaining.</p>

 <h2>Typedef Documentation</h2> <h3>typedef <b>jose_io_t</b> <b>jose_io_auto_t</b></h3>
<p>Defines a <b>jose_io_t</b> which calls <b>jose_io_decref()</b> at end of scope. For example:</p>

<pre>void foo() {
    uint8_t *buf = NULL;
    size_t len = 0;
    jose_io_auto_t *io = jose_io_malloc(NULL, &amp;buf, &amp;len);
    // jose_io_decref() implicitly called
}</pre> <h2>Function Documentation</h2> <h3><b>jose_io_t</b>* jose_io_incref (<b>jose_io_t</b> * io)</h3>
<p>Increases the reference count of an IO object. This function always succeeds.</p>
<p><b>Parameters:</b></p>
<p><i>io</i> The <b>jose_io_t</b> entity you are using.</p>
<p><b>Returns:</b></p>
<p>The value of io<b> (for convenience).</b></p> <h3>void jose_io_decref (<b>jose_io_t</b> * io)</h3>
<p>Decreases the reference count of an IO object. When the reference count reaches zero, io-&gt;free() is called.</p>
<p><b>Parameters:</b></p>
<p><i>io</i> The <b>jose_io_t</b> entity you are using.</p> <h3><b>jose_io_t</b>* jose_io_malloc (jose_cfg_t * cfg, void ** buf, size_t * len)</h3>
<p>Creates a new IO object which collects data into a dynamic buffer. The dynamic buffer is allocated into the buf<b> pointer you provided and the length of the buffer is stored in len</b>. The pointer referenced by buf<b> must remain valid for the entire duration of the returned IO object.</b></p>
<p>The default behavior is for the IO object to zero and free the buffer when it is freed. This means that, by default, you own the buffer pointer but the buffer itself is owned by the IO object. You can, however, steal the buffer by setting the buffer pointer to NULL.</p>
<p><b>See also:</b></p>
<p><b>jose_io_malloc_steal()</b></p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>buf</i> A buffer pointer pointer.
<br/>
<i>len</i> A pointer to the length of the buffer.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3>void* jose_io_malloc_steal (void ** buf)</h3>
<p>Steals the buffer created by the <b>jose_io_malloc()</b> IO object. This convenience function simply returns the value of *buf<b> and then sets *buf</b> to NULL.</p>
<p><b>See also:</b></p>
<p><b>jose_io_malloc()</b></p>
<p><b>Parameters:</b></p>
<p><i>buf</i> A pointer to the buffer pointer.</p>
<p><b>Returns:</b></p>
<p>The value of *buf<b> before it is set to NULL.</b></p> <h3><b>jose_io_t</b>* jose_io_buffer (jose_cfg_t * cfg, void * buf, size_t * len)</h3>
<p>Creates a new IO object which collects data into a static buffer. The size of buf<b> MUST be specified in the variable pointed to by len</b>. This will be the maximum data written. However, after the function returns, the variable pointed to by len<b> will contain the current length of data in the buffer.</b></p>
<p>Unlike <b>jose_io_malloc()</b>, you own the buffer and it is not zeroed or freed when the IO object is freed.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>buf</i> A buffer pointer.
<br/>
<i>len</i> A pointer to the length of the buffer.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3><b>jose_io_t</b>* jose_io_file (jose_cfg_t * cfg, FILE * file)</h3>
<p>Creates a new IO object which writes data into a FILE. This function DOES NOT take ownership of the FILE. You are still responsible for calling fclose() at the appropriate time.</p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>file</i> The output file which MUST be opened for writing or appending.</p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h3><b>jose_io_t</b>* jose_io_multiplex (jose_cfg_t * cfg, <b>jose_io_t</b> ** nexts, bool all)</h3>
<p>Creates a new IO object which multiplexes data into multiple IO objects. If all<b> is true, the success of all nexts</b> is required. Otherwise, all but one of the nexts<b> can fail before the error is propagated upward.</b></p>
<p><b>Parameters:</b></p>
<p><i>cfg</i> The configuration context (optional).
<br/>
<i>nexts</i> A NULL-terminated array of IO object pointers.
<br/>
<i>all</i> Whether or not the success of all nexts<i> is required.</i></p>
<p><b>Returns:</b></p>
<p>The new IO object or NULL on error.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
