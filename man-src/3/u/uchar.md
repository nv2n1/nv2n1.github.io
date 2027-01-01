---
title: "Uchar(3)"
name: "uchar"
section: "3"
letter: "u"
url: "/docs/linux/man/3-uchar/"
description: "Uchar – Unicode characters."
---

<p>Uchar – Unicode characters.</p> <h2>Module</h2>
<p>Module Uchar</p> <h2>Documentation</h2>
<p>Module <b>Uchar</b> <br/> : <b>sig end</b></p>

<p>Unicode characters.</p>

<p><b>Since</b> 4.03</p>

<p><i>type t</i></p>

<p>The type for Unicode characters.</p>
<p>A value of this type represents a Unicode scalar value which is an integer in the ranges <b>0x0000</b> ... <b>0xD7FF</b> or <b>0xE000</b> ... <b>0x10FFFF</b> .</p>

<p><i>val min</i> : <b>t</b></p>

<p><b>min</b> is U+0000.</p>

<p><i>val max</i> : <b>t</b></p>

<p><b>max</b> is U+10FFFF.</p>

<p><i>val bom</i> : <b>t</b></p>

<p><b>bom</b> is U+FEFF, the byte order mark (BOM) character.</p>

<p><b>Since</b> 4.06</p>

<p><i>val rep</i> : <b>t</b></p>

<p><b>rep</b> is U+FFFD, the replacement character.</p>

<p><b>Since</b> 4.06</p>

<p><i>val succ</i> : <b>t -&gt; t</b></p>

<p><b>succ u</b> is the scalar value after <b>u</b> in the set of Unicode scalar values.</p>

<p><b>Raises Invalid_argument</b> if <b>u</b> is <b>Uchar.max</b> .</p>

<p><i>val pred</i> : <b>t -&gt; t</b></p>

<p><b>pred u</b> is the scalar value before <b>u</b> in the set of Unicode scalar values.</p>

<p><b>Raises Invalid_argument</b> if <b>u</b> is <b>Uchar.min</b> .</p>

<p><i>val is_valid</i> : <b>int -&gt; bool</b></p>

<p><b>is_valid n</b> is <b>true</b> if and only if <b>n</b> is a Unicode scalar value (i.e. in the ranges <b>0x0000</b> ... <b>0xD7FF</b> or <b>0xE000</b> ... <b>0x10FFFF</b> ).</p>

<p><i>val of_int</i> : <b>int -&gt; t</b></p>

<p><b>of_int i</b> is <b>i</b> as a Unicode character.</p>

<p><b>Raises Invalid_argument</b> if <b>i</b> does not satisfy <b>Uchar.is_valid</b> .</p>

<p><i>val to_int</i> : <b>t -&gt; int</b></p>

<p><b>to_int u</b> is <b>u</b> as an integer.</p>

<p><i>val is_char</i> : <b>t -&gt; bool</b></p>

<p><b>is_char u</b> is <b>true</b> if and only if <b>u</b> is a latin1 OCaml character.</p>

<p><i>val of_char</i> : <b>char -&gt; t</b></p>

<p><b>of_char c</b> is <b>c</b> as a Unicode character.</p>

<p><i>val to_char</i> : <b>t -&gt; char</b></p>

<p><b>to_char u</b> is <b>u</b> as an OCaml latin1 character.</p>

<p><b>Raises Invalid_argument</b> if <b>u</b> does not satisfy <b>Uchar.is_char</b> .</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>

<p><b>equal u u'</b> is <b>u = u'</b> .</p>

<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>

<p><b>compare u u'</b> is <b>Stdlib.compare u u'</b> .</p>

<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>

<p><b>seeded_hash seed u</b> A seeded hash function with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as an argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.3</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as an argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Before5.3</b> The hashing algorithm was different. Use <b>Hashtbl.rebuild</b> for stored tables which used this hashing function</p>

 <h3>UTF codecs tools</h3>
<p><i>type utf_decode</i></p>

<p>The type for UTF decode results. Values of this type represent the result of a Unicode Transformation Format decoding attempt.</p>

<p><i>val utf_decode_is_valid</i> : <b>utf_decode -&gt; bool</b></p>

<p><b>utf_decode_is_valid d</b> is <b>true</b> if and only if <b>d</b> holds a valid decode.</p>

<p><i>val utf_decode_uchar</i> : <b>utf_decode -&gt; t</b></p>

<p><b>utf_decode_uchar d</b> is the Unicode character decoded by <b>d</b> if <b>utf_decode_is_valid d</b> is <b>true</b> and <b>Uchar.rep</b> otherwise.</p>

<p><i>val utf_decode_length</i> : <b>utf_decode -&gt; int</b></p>

<p><b>utf_decode_length d</b> is the number of elements from the source that were consumed by the decode <b>d</b> . This is always strictly positive and smaller or equal to <b>4</b> . The kind of source elements depends on the actual decoder; for the decoders of the standard library this function always returns a length in bytes.</p>

<p><i>val utf_decode</i> : <b>int -&gt; t -&gt; utf_decode</b></p>

<p><b>utf_decode n u</b> is a valid UTF decode for <b>u</b> that consumed <b>n</b> elements from the source for decoding. <b>n</b> must be positive and smaller or equal to <b>4</b> (this is not checked by the module).</p>

<p><i>val utf_decode_invalid</i> : <b>int -&gt; utf_decode</b></p>

<p><b>utf_decode_invalid n</b> is an invalid UTF decode that consumed <b>n</b> elements from the source to error. <b>n</b> must be positive and smaller or equal to <b>4</b> (this is not checked by the module). The resulting decode has <b>Uchar.rep</b> as the decoded Unicode character.</p>

<p><i>val utf_8_decode_length_of_byte</i> : <b>char -&gt; int</b></p>

<p><b>utf_8_decode_length_of_byte byte</b> is the number of bytes, from 1 to <b>Uchar.max_utf_8_decode_length</b> , that a valid UTF-8 decode starting with byte <b>byte</b> would consume or <b>0</b> if <b>byte</b> cannot start a valid decode.</p>

<p><b>Since</b> 5.4</p>

<p><i>val max_utf_8_decode_length</i> : <b>int</b></p>

<p><b>max_utf_8_decode_length</b> is <b>4</b> , the maximal number of bytes a valid or invalid UTF-8 decode can consume.</p>

<p><b>Since</b> 5.4</p>

<p><i>val utf_8_byte_length</i> : <b>t -&gt; int</b></p>

<p><b>utf_8_byte_length u</b> is the number of bytes needed to encode <b>u</b> in UTF-8.</p>

<p><i>val utf_16_byte_length</i> : <b>t -&gt; int</b></p>

<p><b>utf_16_byte_length u</b> is the number of bytes needed to encode <b>u</b> in UTF-16.</p>
