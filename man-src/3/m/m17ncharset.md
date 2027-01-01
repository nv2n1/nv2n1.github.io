---
title: "m17nCharset(3)"
name: "m17ncharset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17ncharset/"
description: "m17nCharset_-_Cha – – Charset objects and API for them."
---

<p>m17nCharset_-_Cha – - Charset objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define MCHAR_INVALID_CODE
Invalid code-point.</code></pre><h3>Functions</h3><p>MSymbol mchar_define_charset (const char *name, MPlist *plist) MSymbol mchar_resolve_charset (MSymbol symbol) Resolve charset name. int mchar_list_charset (MSymbol **symbols) List symbols representing charsets. int mchar_decode (MSymbol charset_name, unsigned code) Decode a code-point. unsigned mchar_encode (MSymbol charset_name, int c) Encode a character code. int mchar_map_charset (MSymbol charset_name, void(*func)(int from, int to, void *arg), void *func_arg) Call a function for all the characters in a specified charset.</p><h3>Variables</h3><p>MSymbol Mcharset</p><h3>Variables: Symbols representing a charset.</h3><p>Each of the following symbols represents a predefined charset.</p><p>MSymbol Mcharset_ascii Symbol representing the charset ASCII. MSymbol Mcharset_iso_8859_1 Symbol representing the charset ISO/IEC 8859/1. MSymbol Mcharset_unicode Symbol representing the charset Unicode. MSymbol Mcharset_m17n Symbol representing the largest charset. MSymbol Mcharset_binary Symbol representing the charset for ill-decoded characters.</p><h3>Variables: Parameter keys for mchar_define_charset().</h3><p>These are the predefined symbols to use as parameter keys for the function mchar_define_charset() (which see).</p><p>MSymbol Mmethod MSymbol Mdimension MSymbol Mmin_range MSymbol Mmax_range MSymbol Mmin_code MSymbol Mmax_code MSymbol Mascii_compatible MSymbol Mfinal_byte MSymbol Mrevision MSymbol Mmin_char MSymbol Mmapfile MSymbol Mparents MSymbol Msubset_offset MSymbol Mdefine_coding MSymbol Maliases</p><h3>Variables: Symbols representing charset methods.</h3><p>These are the predefined symbols that can be a value of the Mmethod parameter of a charset used in an argument to the mchar_define_charset() function.</p><p>A method specifies how code-points and character codes are converted. See the documentation of the mchar_define_charset() function for the details.</p><p>MSymbol Moffset MSymbol Mmap Symbol for the map type method of charset. MSymbol Munify Symbol for the unify type method of charset. MSymbol Msubset MSymbol Msuperset Symbol for the superset type method of charset.</p><h2>Detailed Description</h2>
<p>Charset objects and API for them.</p>
<p>The symbol Mcharset<b>.</b></p>
<p>The m17n library uses <i>charset</i> objects to represent a coded character sets (CCS). The m17n library supports many predefined coded character sets. r, application programs can add other charsets. A character can belong to multiple charsets.</p>
<p>The m17n library distinguishes the following three concepts:</p>

<dl> 
<dt>•</dt> 
<dd>A <i>code-point</i> is a number assigned by the CCS to each character. Code-points may or may not be continuous. The type unsigned<i> is used to represent a code-point. An invalid code-point is represented by the macro MCHAR_INVALID_CODE</i>.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>A <i>character</i> <i>index</i> is the canonical index of a character in a CCS. The character that has the character index N occupies the Nth position when all the characters in the current CCS are sorted by their code-points. Character indices in a CCS are continuous and start with 0.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>A <i>character</i> <i>code</i> is the internal representation in the m17n library of a character. A character code is a signed integer of 21 bits or longer.</dd>
</dl>
<p>Each charset object defines how characters are converted between code-points and character codes. To <i>encode</i> means converting code-points to character codes and to <i>decode</i> means converting character codes to code-points. <br/>
</p>
<p>Any decoded M-text has a text property whose key is the predefined symbol Mcharset<i>. The name of Mcharset</i> is 'charset'<i>.</i></p>
 <h2>Macro Definition Documentation</h2> <h3>#define MCHAR_INVALID_CODE</h3>
<p>Invalid code-point. The macro <b>MCHAR_INVALID_CODE</b> gives the invalid code-point.</p>
 <h2>Variable Documentation</h2> <h3>MSymbol Mcharset_ascii</h3>
<p>Symbol representing the charset ASCII. The symbol <b>Mcharset_ascii</b> has name 'ascii'<b> and represents the charset ISO 646, USA Version X3.4-1968 (ISO-IR-6).</b></p>
 <h3>MSymbol Mcharset_iso_8859_1</h3>
<p>Symbol representing the charset ISO/IEC 8859/1. The symbol <b>Mcharset_iso_8859_1</b> has name 'iso-8859-1'<b> and represents the charset ISO/IEC 8859-1:1998.</b></p>
 <h3>MSymbol Mcharset_unicode</h3>
<p>Symbol representing the charset Unicode. The symbol <b>Mcharset_unicode</b> has name 'unicode'<b> and represents the charset Unicode.</b></p>
 <h3>MSymbol Mcharset_m17n</h3>
<p>Symbol representing the largest charset. The symbol <b>Mcharset_m17n</b> has name 'm17n'<b> and represents the charset that contains all characters supported by the m17n library.</b></p>
 <h3>MSymbol Mcharset_binary</h3>
<p>Symbol representing the charset for ill-decoded characters. The symbol <b>Mcharset_binary</b> has name 'binary'<b> and represents the fake charset which the decoding functions put to an M-text as a text property when they encounter an invalid byte (sequence).</b> <br/>
</p>
<p>See <b>Code Conversion</b> for more details.</p>
 <h3>MSymbol Mmethod</h3> <h3>MSymbol Mdimension</h3> <h3>MSymbol Mmin_range</h3> <h3>MSymbol Mmax_range</h3> <h3>MSymbol Mmin_code</h3> <h3>MSymbol Mmax_code</h3> <h3>MSymbol Mascii_compatible</h3> <h3>MSymbol Mfinal_byte</h3> <h3>MSymbol Mrevision</h3> <h3>MSymbol Mmin_char</h3> <h3>MSymbol Mmapfile</h3> <h3>MSymbol Mparents</h3> <h3>MSymbol Msubset_offset</h3> <h3>MSymbol Mdefine_coding</h3> <h3>MSymbol Maliases</h3> <h3>MSymbol Moffset</h3>
<pre>@brief Symbol for the offset type method of charset.
The symbol #Moffset has the name &lt;tt&gt;&quot;offset&quot;&lt;/tt&gt; and, when used
as a value of @b Mmethod parameter of a charset, it means that the
conversion of code-points and character codes of the charset is
done by this calculation:
</pre>

<pre>CHARACTER-CODE = CODE-POINT - MIN-CODE + MIN-CHAR
</pre>

<pre>where, MIN-CODE is a value of @b Mmin_code parameter of the charset,
and MIN-CHAR is a value of @b Mmin_char parameter.   
</pre> <h3>MSymbol Mmap</h3>
<p>Symbol for the map type method of charset. The symbol <b>Mmap</b> has the name 'map'<b> and, when used as a value of </b><b>Mmethod</b><b> parameter of a charset, it means that the conversion of code-points and character codes of the charset is done by map looking up. The map must be given by </b><b>Mmapfile</b><b> parameter.</b></p>
 <h3>MSymbol Munify</h3>
<p>Symbol for the unify type method of charset. The symbol <b>Munify</b> has the name 'unify'<b> and, when used as a value of </b><b>Mmethod</b><b> parameter of a charset, it means that the conversion of code-points and character codes of the charset is done by map looking up and offsetting. The map must be given by </b><b>Mmapfile</b><b> parameter. For this kind of charset, a unique continuous character code space for all characters is assigned.</b></p>
<p>If the map has an entry for a code-point, the conversion is done by looking up the map. Otherwise, the conversion is done by this calculation:</p>

<pre>CHARACTER-CODE = CODE-POINT - MIN-CODE + LOWEST-CHAR-CODE</pre>

<pre>where, MIN-CODE is a value of @b Mmin_code parameter of the charset,
and LOWEST-CHAR-CODE is the lowest character code of the assigned
code space.   
</pre> <h3>MSymbol Msubset</h3>
<pre>@brief Symbol for the subset type method of charset.
The symbol #Msubset has the name &lt;tt&gt;&quot;subset&quot;&lt;/tt&gt; and, when used
as a value of @b Mmethod parameter of a charset, it means that the
charset is a subset of a parent charset.  The parent charset must
be given by @b Mparents parameter.  The conversion of code-points
and character codes of the charset is done conceptually by this
calculation:
</pre>

<pre>CHARACTER-CODE = PARENT-CODE (CODE-POINT) + SUBSET-OFFSET
</pre>

<pre>where, PARENT-CODE is a pseudo function that returns a character
code of CODE-POINT in the parent charset, and SUBSET-OFFSET is a
value given by @b Msubset_offset parameter.   
</pre> <h3>MSymbol Msuperset</h3>
<p>Symbol for the superset type method of charset. The symbol <b>Msuperset</b> has the name 'superset'<b> and, when used as a value of </b><b>Mmethod</b><b> parameter of a charset, it means that the charset is a superset of parent charsets. The parent charsets must be given by </b><b>Mparents</b><b> parameter.</b></p>
 <h3>MSymbol Mcharset</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
