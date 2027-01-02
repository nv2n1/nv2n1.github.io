---
title: "termkey_strpkey(3)"
name: "termkey_strpkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_strpkey/"
description: "termkey_strpkey – parse a string representing a key event"
---

<p>termkey_strpkey – parse a string representing a key event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
char *termkey_strpkey(TermKey *tk, const char *str,
            TermKeyKey *key, TermKeyFormat format);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_strpkey</b>(3) parses a string buffer containing a human-readable representation of a key event. It fills the <i>key</i> structure from the results of this parsing, similar to the <b><a href="/docs/linux/man/3-strptime/">strptime</a></b>(3) standard library function.</p>
<p>The <i>format</i> argument specifies the format expected in the string, as a bitmask of the following constants:</p>
<dl> 
<dt><b>TERMKEY_FORMAT_LONGMOD</b></dt> 
<dd>Expect full modifier names e.g. &quot;Shift-&quot; instead of abbreviating to &quot;S-&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_CARETCTRL</b></dt> 
<dd>If the only modifier is <b>TERMKEY_MOD_CTRL</b> on a plain letter, accept it as &quot;^X&quot; rather than &quot;Ctrl-X&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_ALTISMETA</b></dt> 
<dd>Expect the name &quot;Meta&quot; or the letter &quot;M&quot; instead of &quot;Alt&quot; or &quot;A&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_SPACEMOD</b></dt> 
<dd>Expect spaces instead of hyphens to separate the modifier name(s) from the base key name.</dd> 
<dt><b>TERMKEY_FORMAT_LOWERMOD</b></dt> 
<dd>Expect lowercase for the modifier name.</dd> 
<dt><b>TERMKEY_FORMAT_LOWERSPACE</b></dt> 
<dd>Expect lowercase with spaces in for the key name instead of camelCase (for example &quot;page down&quot; instead of &quot;PageDown&quot;).</dd> 
<dt><b>TERMKEY_FORMAT_MOUSE_POS</b></dt> 
<dd>Expect a mouse event to be followed by its position rendered as &quot;@ (col,line)&quot;.</dd>
</dl>
<p>Before returning, this function canonicalises the <i>key</i> structure according to the rules given for <b>termkey_canonicalise</b>(3).</p>
<p>The <b>TERMKEY_FORMAT_WRAPBRACKET</b> option is currently not supported by <b>termkey_strpkey</b>(). When returning a <b>TERMKEY_TYPE_UNICODE</b> key structure, this function will fill in the <i>utf8</i> member.</p> <h2>RETURN VALUE</h2>
<p>After a successful parse, <b>termkey_strpkey</b>() returns a pointer to the first character of the input it did not consume. If the input string contains more characters then this will point at the first character beyond. If the entire input string was consumed, then this will point at a null byte. If <b>termkey_strpkey</b>() fails to parse, it returns <b>NULL</b>. After a failed parse, the <i>key</i> structure may contain partial or invalid results. The structure will only be valid if the function returns a non-<b>NULL</b> result.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey_strfkey</b>(3), <b>termkey_keycmp</b>(3), <b>termkey</b>(7)</p>
