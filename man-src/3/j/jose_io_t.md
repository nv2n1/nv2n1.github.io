---
title: "jose_io_t(3)"
name: "jose_io_t"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jose_io_t/"
description: "jose_io_t – The interface for chained IO."
---

<p>jose_io_t – The interface for chained IO.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Fields</h3><p>bool(* feed )(jose_io_t *io, const void *in, size_t len) Pushes data into the IO chain. bool(* done )(jose_io_t *io) Completes the IO chain.</p><h2>Detailed Description</h2>
<p>The interface for chained IO.</p>

<p><b>See also:</b></p>
<p><b>jose_io_malloc()</b></p><p><b>jose_io_buffer()</b></p>
<p><b>jose_io_file()</b></p>
<p><b>jose_io_multiplex()</b></p>
<p><b>jose_b64_enc_io()</b></p>
<p><b>jose_b64_dec_io()</b></p>
<p><b>jose_jws_sig_io()</b></p>
<p><b>jose_jws_ver_io()</b></p>
<p><b>jose_jwe_dec_io()</b></p>
<p><b>jose_jwe_dec_cek_io()</b></p>
<p><b>jose_jwe_enc_io()</b></p>
<p><b>jose_jwe_enc_cek_io()</b></p> <h2>Field Documentation</h2> <h3>bool(* jose_io_t::feed) (<b>jose_io_t</b> *io, const void *in, size_t len)</h3>
<p>Pushes data into the IO chain.</p>
<p><b>Parameters:</b></p>
<p><i>io</i> The <b>jose_io_t</b> entity you are using.
<br/>
<i>in</i> The input buffer.
<br/>
<i>len</i> The length of the data in the input buffer.</p>
<p><b>Returns:</b></p>
<p>Returns true if all data was consumed, otherwise false.</p> <h3>bool(* jose_io_t::done) (<b>jose_io_t</b> *io)</h3>
<p>Completes the IO chain. Any data stored in internal buffers will be flushed.</p>
<p><b>Parameters:</b></p>
<p><i>io</i> The <b>jose_io_t</b> entity you are using.</p>
<p><b>Returns:</b></p>
<p>Returns true if flushing was successful, otherwise false.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for José from the source code.</p>
