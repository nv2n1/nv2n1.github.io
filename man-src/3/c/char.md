---
title: "Char(3)"
name: "char"
section: "3"
letter: "c"
url: "/docs/linux/man/3-char/"
description: "Char – Character operations."
---

<p>Char – Character operations.</p> <h2>Module</h2>
<p>Module Char</p> <h2>Documentation</h2>
<p>Module <b>Char</b> <br/> : <b>sig end</b></p>

<p>Character operations.</p>
<p>Characters are the elements of <b>string</b> and <b>bytes</b> values. Characters represent bytes, that is an integer in the range [ <b>0x00</b> ; <b>0xFF</b> ].</p>
<p>Some of the functions of this module interpret the characters in the range [ <b>0x00</b> ; <b>0x7F</b> ] as the characters of the ASCII character set.</p>

 <h3>Characters</h3>
<p><i>type t</i> = <b>char</b></p>

<p>An alias for the type of characters.</p>

<p><i>val code</i> : <b>char -&gt; int</b></p>
<p>Return the integer code of the argument.</p>

<p><i>val chr</i> : <b>int -&gt; char</b></p>
<p>Return the character with the given integer code.</p>

<p><b>Raises Invalid_argument</b> if the argument is outside the range [ <b>0x00</b> ; <b>0xFF</b> ].</p>

<p><i>val escaped</i> : <b>char -&gt; string</b></p>
<p>Return a string representing the given character, with special characters escaped following the lexical conventions of OCaml. All characters outside the ASCII printable range [ <b>0x20</b> ; <b>0x7E</b> ] are escaped, as well as backslash, double-quote, and single-quote.</p>

 <h3>Predicates and comparisons</h3>
<p>See also the <b>Char.Ascii</b> module.</p>
<p><i>val compare</i> : <b>t -&gt; t -&gt; int</b></p>
<p>The comparison function for characters, with the same specification as <b>compare</b> . Along with the type <b>t</b> , this function <b>compare</b> allows the module <b>Char</b> to be passed as argument to the functors <b>Set.Make</b> and <b>Map.Make</b> .</p>

<p><i>val equal</i> : <b>t -&gt; t -&gt; bool</b></p>
<p>The equal function for chars.</p>

<p><b>Since</b> 4.03</p>

 <h3>ASCII characters</h3>
<p><i>module Ascii :</i> <b>sig end</b></p>

<p>ASCII character set support.</p>
<p>These functions give meaning to the integers [ <b>0x00</b> ; <b>0x7F</b> ] of the ASCII character set.</p>
<p>Since the UTF-8 encoding of Unicode has the same encoding and character semantics (U+0000 to U+001F) for these bytes, the functions can be safely used on elements of UTF-8 encoded <b>string</b> and <b>bytes</b> values. However the functions only deal with ASCII related matters. For example the notion of Unicode whitespace is much larger than the ASCII whitespace determined by <b>Char.Ascii.is_white</b> .</p>

<p><b>Since</b> 5.4</p>

<p><i>val lowercase_ascii</i> : <b>char -&gt; char</b></p>
<p>Use the equivalent <b>Char.Ascii.lowercase</b> instead.</p>

<p><b>Since</b> 4.03</p>

<p><i>val uppercase_ascii</i> : <b>char -&gt; char</b></p>
<p>Use the equivalent <b>Char.Ascii.uppercase</b> instead.</p>

<p><b>Since</b> 4.03</p>

 <h3>Hashing</h3>
<p><i>val seeded_hash</i> : <b>int -&gt; t -&gt; int</b></p>
<p>A seeded hash function for characters, with the same output value as <b>Hashtbl.seeded_hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.MakeSeeded</b> .</p>

<p><b>Since</b> 5.1</p>

<p><i>val hash</i> : <b>t -&gt; int</b></p>
<p>An unseeded hash function for characters, with the same output value as <b>Hashtbl.hash</b> . This function allows this module to be passed as argument to the functor <b>Hashtbl.Make</b> .</p>

<p><b>Since</b> 5.1</p>
