---
title: "termkey_strfkey(3)"
name: "termkey_strfkey"
section: "3"
letter: "t"
url: "/docs/linux/man/3-termkey_strfkey/"
description: "termkey_strfkey – format a string representing a key event"
---

<p>termkey_strfkey – format a string representing a key event</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;termkey.h&gt;
size_t termkey_strfkey(TermKey *tk, char *buffer, size_t len,
            TermKeyKey *key, TermKeyFormat format);</code></pre><p>Link with -ltermkey.</p><h2>DESCRIPTION</h2>
<p><b>termkey_strfkey</b>() formats a string buffer to contain a human-readable representation of a key event. It fills the <i>buffer</i> in a way analogous to the <b><a href="/docs/linux/man/3-snprintf/">snprintf</a></b>(3) or <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) standard library functions. This function used to be called <b>termkey_snprint_key</b>() but was renamed after version 0.6.</p>
<p>The <i>format</i> argument specifies the format of the output, as a bitmask of the following constants:</p>
<dl> 
<dt><b>TERMKEY_FORMAT_LONGMOD</b></dt> 
<dd>Print full modifier names e.g. &quot;Shift-&quot; instead of abbreviating to &quot;S-&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_CARETCTRL</b></dt> 
<dd>If the only modifier is <b>TERMKEY_MOD_CTRL</b> on a plain letter, render it as &quot;^X&quot; rather than &quot;Ctrl-X&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_ALTISMETA</b></dt> 
<dd>Use the name &quot;Meta&quot; or the letter &quot;M&quot; instead of &quot;Alt&quot; or &quot;A&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_WRAPBRACKET</b></dt> 
<dd>If the key event is a special key instead of unmodified Unicode, wrap it in &quot;&lt;brackets&gt;&quot;.</dd> 
<dt><b>TERMKEY_FORMAT_SPACEMOD</b></dt> 
<dd>Use spaces instead of hyphens to separate the modifier name(s) from the base key name.</dd> 
<dt><b>TERMKEY_FORMAT_LOWERMOD</b></dt> 
<dd>Use lowercase for the modifier name.</dd> 
<dt><b>TERMKEY_FORMAT_LOWERSPACE</b></dt> 
<dd>Use lowercase with spaces in for the key name instead of camelCase (for example &quot;page down&quot; instead of &quot;PageDown&quot;).</dd> 
<dt><b>TERMKEY_FORMAT_MOUSE_POS</b></dt> 
<dd>If the event is a mouse event, include the position rendered as &quot;@ (col,line)&quot;.</dd>
</dl>
<p>The following shortcuts are provided for common combinations of format bits:</p>
<dl> 
<dt><b>TERMKEY_FORMAT_VIM</b></dt> 
<dd>Shortcut to set <b>ALTISMETA</b> and <b>WRAPBRACKET</b>, to give an output close to the format the <i>vim</i> editor uses.</dd> 
<dt><b>TERMKEY_FORMAT_URWID</b></dt> 
<dd>Shortcut to set <b>ALTISMETA</b>, <b>LONGMOD</b>, <b>LOWERMOD</b>, <b>SPACEMOD</b> and <b>LOWERSPACE</b>, to give an output close to the format the <i>urwid</i> python library uses.</dd>
</dl>
<p>When formatting a <b>TERMKEY_TYPE_UNICODE</b> key structure, this function uses the <i>utf8</i> member. If this member contains an empty string (i.e. its first character is 0) then this member will be prefilled by the function from the <i>code.number</i> member. This can be convenient when the key structure is being constructed programmatically by user code.</p> <h2>RETURN VALUE</h2>
<p><b>termkey_strfkey</b>() returns the number of characters written to <i>buffer</i>.</p> <h2>SEE ALSO</h2>
<p><b>termkey_new</b>(3), <b>termkey_getkey</b>(3), <b>termkey_waitkey</b>(3), <b>termkey_get_keyname</b>(3), <b>termkey_strpkey</b>(3), <b>termkey</b>(7)</p>
