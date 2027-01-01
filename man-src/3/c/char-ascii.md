---
title: "Char.Ascii(3)"
name: "char-ascii"
section: "3"
letter: "c"
url: "/docs/linux/man/3-char-ascii/"
description: "Char.Ascii – ASCII character set support."
---

<p>Char.Ascii – ASCII character set support.</p> <h2>Module</h2>
<p>Module Char.Ascii</p> <h2>Documentation</h2>
<p>Module <b>Ascii</b> <br/> : <b>sig end</b></p>

<p>ASCII character set support.</p>
<p>These functions give meaning to the integers [ <b>0x00</b> ; <b>0x7F</b> ] of the ASCII character set.</p>
<p>Since the UTF-8 encoding of Unicode has the same encoding and character semantics (U+0000 to U+001F) for these bytes, the functions can be safely used on elements of UTF-8 encoded <b>string</b> and <b>bytes</b> values. However the functions only deal with ASCII related matters. For example the notion of Unicode whitespace is much larger than the ASCII whitespace determined by <b>Char.Ascii.is_white</b> .</p>

<p><b>Since</b> 5.4</p>

 <h3>Characters</h3>
<p><i>val min</i> : <b>char</b></p>

<p><b>min</b> is <b>'\x00'</b> .</p>

<p><i>val max</i> : <b>char</b></p>

<p><b>max</b> is <b>'\x7F'</b> .</p>

 <h3>Predicates</h3>
<p><i>val is_valid</i> : <b>char -&gt; bool</b></p>

<p><b>is_valid c</b> is <b>true</b> if and only if <b>c</b> is an ASCII character, that is a byte in the range [ <b>Char.Ascii.min</b> ; <b>Char.Ascii.max</b> ].</p>

<p><i>val is_upper</i> : <b>char -&gt; bool</b></p>

<p><b>is_upper c</b> is <b>true</b> if and only if <b>c</b> is an ASCII uppercase letter <b>'A'</b> to <b>'Z'</b> , that is a byte in the range [ <b>0x41</b> ; <b>0x5A</b> ].</p>

<p><i>val is_lower</i> : <b>char -&gt; bool</b></p>

<p><b>is_lower c</b> is <b>true</b> if and only if <b>c</b> is an ASCII lowercase letter <b>'a'</b> to <b>'z'</b> , that is a byte in the range [ <b>0x61</b> ; <b>0x7A</b> ].</p>

<p><i>val is_letter</i> : <b>char -&gt; bool</b></p>

<p><b>is_letter c</b> is <b>Char.Ascii.is_lower</b> <b>c ||</b> <b>Char.Ascii.is_upper</b> <b>c</b> .</p>

<p><i>val is_alphanum</i> : <b>char -&gt; bool</b></p>

<p><b>is_alphanum c</b> is <b>Char.Ascii.is_letter</b> <b>c ||</b> <b>Char.Ascii.is_digit</b> <b>c</b> .</p>

<p><i>val is_white</i> : <b>char -&gt; bool</b></p>

<p><b>is_white c</b> is <b>true</b> if and only if <b>c</b> is an ASCII white space character, that is one of tab <b>'\t'</b> ( <b>0x09</b> ), newline <b>'\n'</b> ( <b>0x0A</b> ), vertical tab ( <b>0x0B</b> ), form feed ( <b>0x0C</b> ), carriage return <b>'\r'</b> ( <b>0x0D</b> ) or space <b>' '</b> ( <b>0x20</b> ),</p>

<p><i>val is_blank</i> : <b>char -&gt; bool</b></p>

<p><b>is_blank c</b> is <b>true</b> if and only if <b>c</b> is an ASCII blank character, that is either space <b>' '</b> ( <b>0x20</b> ) or tab <b>'\t'</b> ( <b>0x09</b> ).</p>

<p><i>val is_graphic</i> : <b>char -&gt; bool</b></p>

<p><b>is_graphic c</b> is <b>true</b> if and only if <b>c</b> is an ASCII graphic character, that is a byte in the range [ <b>0x21</b> ; <b>0x7E</b> ].</p>

<p><i>val is_print</i> : <b>char -&gt; bool</b></p>

<p><b>is_print c</b> is <b>Char.Ascii.is_graphic</b> <b>c || c = ' '</b> .</p>

<p><i>val is_control</i> : <b>char -&gt; bool</b></p>

<p><b>is_control c</b> is <b>true</b> if and only if <b>c</b> is an ASCII control character, that is a byte in the range [ <b>0x00</b> ; <b>0x1F</b> ] or <b>0x7F</b> .</p>

 <h3>Decimal digits</h3>
<p><i>val is_digit</i> : <b>char -&gt; bool</b></p>

<p><b>is_digit c</b> is <b>true</b> if and only if <b>c</b> is an ASCII decimal digit <b>'0'</b> to <b>'9'</b> , that is a byte in the range [ <b>0x30</b> ; <b>0x39</b> ].</p>

<p><i>val digit_to_int</i> : <b>char -&gt; int</b></p>

<p><b>digit_to_int c</b> is the numerical value of a digit that satisfies <b>Char.Ascii.is_digit</b> . Raises <b>Invalid_argument</b> if <b>Char.Ascii.is_digit</b> <b>c</b> is <b>false</b> .</p>

<p><i>val digit_of_int</i> : <b>int -&gt; char</b></p>

<p><b>digit_of_int n</b> is an ASCII decimal digit for the decimal value <b>abs (n mod 10)</b> .</p>

 <h3>Hexadecimal digits</h3>
<p><i>val is_hex_digit</i> : <b>char -&gt; bool</b></p>

<p><b>is_hex_digit c</b> is <b>true</b> if and only if <b>c</b> is an ASCII hexadecimal digit <b>'0'</b> to <b>'9'</b> , <b>'a'</b> to <b>'f'</b> or <b>'A'</b> to <b>'F'</b> , that is a byte in one of the ranges [ <b>0x30</b> ; <b>0x39</b> ], [ <b>0x41</b> ; <b>0x46</b> ], [ <b>0x61</b> ; <b>0x66</b> ].</p>

<p><i>val hex_digit_to_int</i> : <b>char -&gt; int</b></p>

<p><b>hex_digit_to_int c</b> is the numerical value of a digit that satisfies <b>Char.Ascii.is_hex_digit</b> . Raises <b>Invalid_argument</b> if <b>Char.Ascii.is_hex_digit</b> <b>c</b> is <b>false</b> .</p>

<p><i>val lower_hex_digit_of_int</i> : <b>int -&gt; char</b></p>

<p><b>lower_hex_digit_of_int n</b> is a lowercase ASCII hexadecimal digit for the hexadecimal value <b>abs (n mod 16)</b> .</p>

<p><i>val upper_hex_digit_of_int</i> : <b>int -&gt; char</b></p>

<p><b>upper_hex_digit_of_int n</b> is an uppercase ASCII hexadecimal digit for the hexadecimal value <b>abs (n mod 16)</b> .</p>

 <h3>Casing transforms</h3>
<p><i>val uppercase</i> : <b>char -&gt; char</b></p>

<p><b>uppercase c</b> is <b>c</b> with ASCII characters <b>'a'</b> to <b>'z'</b> respectively mapped to uppercase characters <b>'A'</b> to <b>'Z'</b> . Other characters are left untouched.</p>

<p><i>val lowercase</i> : <b>char -&gt; char</b></p>

<p><b>lowercase c</b> is <b>c</b> with ASCII characters <b>'A'</b> to <b>'Z'</b> respectively mapped to lowercase characters <b>'a'</b> to <b>'z'</b> . Other characters are left untouched.</p>
