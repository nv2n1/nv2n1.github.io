---
title: "mfontset_lookup(3)"
name: "mfontset_lookup"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mfontset_lookup/"
description: "mfontset_lookup –"
---

<p>mfontset_lookup –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist * mfontset_lookup (MFontset * fontset, MSymbol script, MSymbol language, MSymbol charset)</code></pre><h2>DESCRIPTION</h2>
<p>Lookup a fontset. The <b>mfontset_lookup()</b> function lookups <b>fontset</b> and returns a plist that describes the contents of <b>fontset</b> corresponding to the specified script, language, and charset.</p>
<p>If <b>script</b> is Mt, keys of the returned plist are script name symbols for which some fonts are specified and values are NULL.</p>
<p>If <b>script</b> is a script name symbol, the returned plist is decided by <b>language</b>.</p>

<dl> 
<dt>•</dt> 
<dd>If <b>language</b> is Mt, keys of the plist are language name symbols for which some fonts are specified and values are NULL. A key may be Mt which means some fallback fonts are specified for the script.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If <b>language</b> is a language name symbol, the plist is a FONT-GROUP for the specified script and language. FONT-GROUP is a plist whose keys are FLT (FontLayoutTable) name symbols (Mt if no FLT is associated with the font) and values are pointers to <b>MFont</b>.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If <b>language</b> is Mnil, the plist is fallback FONT-GROUP for the script.</dd>
</dl>
<p>If <b>script</b> is Mnil, the returned plist is decided as below.</p>

<dl> 
<dt>•</dt> 
<dd>If <b>charset</b> is Mt, keys of the returned plist are charset name symbols for which some fonts are specified and values are NULL.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If <b>charset</b> is a charset name symbol, the plist is a FONT-GROUP for the charset.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>If <b>charset</b> is Mnil, the plist is a fallback FONT-GROUP.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>It returns a plist describing the contents of a fontset. The plist should be freed by <b>m17n_object_unref()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
