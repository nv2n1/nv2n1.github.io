---
title: "mfontset_modify_entry(3)"
name: "mfontset_modify_entry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfontset_modify_entry/"
description: "mfontset_modify_entry –"
---

<p>mfontset_modify_entry –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int mfontset_modify_entry (MFontset * fontset, MSymbol script, MSymbol language, MSymbol charset, MFont * spec, MSymbol layouter_name, int how)</code></pre><h2>DESCRIPTION</h2>
<p>Modify the contents of a fontset. The <b>mfontset_modify_entry()</b> function associates, in fontset <b>fontset</b>, a copy of <b>font</b> with the <b>script</b> / <b>language</b> pair or with <b>charset</b>.</p>
<p>Each font in a fontset is associated with a particular script/language pair, with a particular charset, or with the symbol Mnil<b>. The fonts that are associated with the same item make a group.</b></p>
<p>If <b>script</b> is not Mnil, it must be a symbol identifying a script. In this case, <b>language</b> is either a symbol identifying a language or Mnil, and <b>font</b> is associated with the <b>script</b> / <b>language</b> pair.</p>
<p>If <b>charset</b> is not Mnil, it must be a symbol representing a charset object. In this case, <b>font</b> is associated with that charset.</p>
<p>If both <b>script</b> and <b>charset</b> are not Mnil, two copies of <b>font</b> are created. Then one is associated with the <b>script</b> / <b>language</b> pair and the other with that charset.</p>
<p>If both <b>script</b> and <b>charset</b> are Mnil, <b>font</b> is associated with Mnil. This kind of fonts are called <i>fallback</i> <i>fonts</i>.</p>
<p>The argument <b>how</b> specifies the priority of <b>font</b>. If <b>how</b> is positive, <b>font</b> has the highest priority in the group of fonts that are associated with the same item. If <b>how</b> is negative, <b>font</b> has the lowest priority. If <b>how</b> is zero, <b>font</b> becomes the only available font for the associated item; all the other fonts are removed from the group.</p>
<p>If <b>layouter_name</b> is not Mnil, it must be a symbol representing a <b>mdbFLT</b> (font layout table). In that case, if <b>font</b> is selected for drawing an M-text, that font layout table is used to generate a glyph code sequence from a character sequence.</p> <h2>RETURN VALUE</h2>
<p>If the operation was successful, <b>mfontset_modify_entry()</b> returns 0. Otherwise it returns -1 and assigns an error code to the external variable <b>merror_code</b>.
</p> <h2>ERRORS</h2>
<p>MERROR_SYMBOL</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
