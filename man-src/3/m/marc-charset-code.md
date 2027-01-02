---
title: "MARC::Charset::Code(3)"
name: "marc-charset-code"
section: "3"
letter: "m"
url: "/docs/linux/man/3-marc-charset-code/"
description: "MARC::Charset::Code – represents a MARC-8/UTF-8 mapping"
---

<p>MARC::Charset::Code – represents a MARC-8/UTF-8 mapping</p>  <h2>DESCRIPTION</h2>
<p>Each mapping from a MARC-8 value to a UTF-8 value is represented by a MARC::Charset::Code object in a MARC::Charset::Table.</p> <h2>METHODS</h2> <h3><b>new()</b></h3>
<p>The constructor.</p> <h3><b>name()</b></h3>
<p>A descriptive name for the code point.</p> <h3><b>marc()</b></h3>
<p>A string representing the MARC-8 bytes codes.</p> <h3><b>ucs()</b></h3>
<p>A string representing the UCS code point in hex.</p> <h3><b>charset_code()</b></h3>
<p>The MARC-8 character set code.</p> <h3><b>is_combining()</b></h3>
<p>Returns true/false to tell if the character is a combining character.</p> <h3><b>marc_left_half()</b></h3>
<p>If the character is the right half of a &quot;double diacritic&quot;, returns a hex string representing the MARC-8 value of the left half.</p> <h3><b>marc_right_half()</b></h3>
<p>If the character is the left half of a &quot;double diacritic&quot;, returns a hex string representing the MARC-8 value of the right half.</p> <h3><b>to_string()</b></h3>
<p>A stringified version of the object suitable for pretty printing.</p> <h3><b>char_value()</b></h3>
<p>Returns the unicode character. Essentially just a helper around <b>ucs()</b>.</p> <h3><b>g0_marc_value()</b></h3>
<p>The string representing the MARC-8 encoding for lookup.</p> <h3><b>marc_value()</b></h3>
<p>The string representing the MARC-8 encodingA for output.</p> <h3><b>charset_name()</b></h3>
<p>Returns the name of the character set, instead of the code.</p> <h3><b>to_string()</b></h3>
<p>Returns a stringified version of the object.</p> <h3><b>marc8_hash_code()</b></h3>
<p>Returns a hash code for this Code object for looking up the object using MARC8. First portion is the character set code and the second is the MARC-8 value.</p> <h3><b>utf8_hash_code()</b></h3>
<p>Returns a hash code for uniquely identifying a Code by it's UCS value.</p> <h3>default_charset_group</h3>
<p>Returns 'G0' or 'G1' indicating where the character is typicalling used in the MARC-8 environment.</p> <h3>get_marc8_escape</h3>
<p>Returns an escape sequence to move to the Code from another marc-8 character set.</p> <h3>charset_value</h3>
<p>Returns the charset value, not the hex sequence.</p>
