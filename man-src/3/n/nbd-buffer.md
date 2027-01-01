---
title: "NBD.Buffer(3)"
name: "nbd-buffer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nbd-buffer/"
description: "NBD.Buffer – Persistent buffer used in AIO calls."
---

<p>NBD.Buffer – Persistent buffer used in AIO calls.</p> <h2>Module</h2>
<p>Module NBD.Buffer</p> <h2>Documentation</h2>
<p>Module <b>Buffer</b> <br/> : <b>sig end</b></p>

<p>Persistent buffer used in AIO calls.</p>

<p><i>type t</i> = <b>(char, Stdlib.Bigarray.int8_unsigned_elt, Stdlib.Bigarray.c_layout)</b> <b>Stdlib.Bigarray.Array1.t</b></p>

<p>A buffer that persists across calls, used in <b>NBD.aio_pread</b> , <b>NBD.aio_pwrite</b> and similar.</p>
<p>In libnbd ≤ 1.18 this was a specially implemented type. This was inefficient as zero copy was not possible.</p>
<p>In libnbd ≥ 1.20 this is just an alias for a <b>Bigarray</b> , so you can use functions from <b>Bigarray.Array1</b> directly if you prefer. This also allows zero copy.</p>
<p>This type is compatible with the <b>bigstring</b> and <b>bigstringaf</b> libraries.</p>

<p><i>val alloc</i> : <b>int -&gt; t</b></p>
<p>Allocate an uninitialized buffer. The parameter is the size in bytes.</p>
<p>In libnbd ≥ 1.20 this is an alias for <b>Bigarray.Array1.create</b> .</p>

<p><i>val to_bytes</i> : <b>t -&gt; bytes</b></p>
<p>Copy buffer to an OCaml <b>bytes</b> object.</p>
<p>In libnbd ≥ 1.20 you can read from the bigarray directly to avoid copying if you want.</p>

<p><i>val to_string</i> : <b>t -&gt; string</b></p>
<p>Same as <b>NBD.Buffer.to_bytes</b> but returns a <b>string</b> instead.</p>

<p><i>val of_bytes</i> : <b>bytes -&gt; t</b></p>
<p>Copy an OCaml <b>bytes</b> object to a newly allocated buffer.</p>
<p>In libnbd ≥ 1.20 you can write to the bigarray directly to avoid copying if you want.</p>

<p><i>val of_string</i> : <b>string -&gt; t</b></p>
<p>Same as <b>NBD.Buffer.of_bytes</b> but takes a <b>string</b> instead.</p>

<p><i>val size</i> : <b>t -&gt; int</b></p>
<p>Return the size of the buffer.</p>
<p>In libnbd ≥ 1.20 this is an alias for <b>Bigarray.Array1.dim</b> .</p>

<p><i>val is_zero</i> : <b>?sub:int * int -&gt; t -&gt; bool</b></p>
<p>Return true if and only if the buffer contains only zero bytes.</p>
<p>The optional <b>?sub = (offset, len)</b> can be used to check part of a buffer.</p>
