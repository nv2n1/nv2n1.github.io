---
title: "m17nLocale(3)"
name: "m17nlocale"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nlocale/"
description: "m17nLocale_-_Lo – – Locale objects and API for them."
---

<p>m17nLocale_-_Lo – - Locale objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct MLocale MLocale
struct MLocale.</code></pre><h3>Functions</h3><p>MPlist * mlanguage_list (void) List 3-letter language codes. MSymbol mlanguage_code (MSymbol language, int len) Get a language code. MPlist * mlanguage_name_list (MSymbol language, MSymbol target, MSymbol script, MSymbol territory) Return the language names written in the specified language. MText * mlanguage_text (MSymbol language) Return the language name written in that language. MPlist * mscript_list (void) List script names. MPlist * mscript_language_list (MSymbol script) List languages that use a specified script. MLocale * mlocale_set (int category, const char *name) Set the current locale. MSymbol mlocale_get_prop (MLocale *locale, MSymbol key) Get the value of a locale property. int mtext_ftime (MText *mt, const char *format, const struct tm *tm, MLocale *locale) Format date and time. MText * mtext_getenv (const char *name) Get an environment variable. int mtext_putenv (MText *mt) Change or add an environment variable. int mtext_coll (MText *mt1, MText *mt2) Compare two M-texts using the current locale.</p><h3>Variables</h3><p>MSymbol Miso639_1 MSymbol Miso639_2 MSymbol Mterritory MSymbol Mmodifier MSymbol Mcodeset</p><h2>Detailed Description</h2>
<p>Locale objects and API for them.</p>
<p>The m17n library represents locale related information as objects of type <b>MLocale</b>.</p>
 <h2>Typedef Documentation</h2> <h3>typedef struct <b>MLocale</b> <b>MLocale</b></h3>
<p>struct<b> MLocale</b>. The structure MLocale<b> is used to hold information about name, language, territory, modifier, codeset, and the corresponding coding system of locales.</b></p>
<p>The contents of this structure are implementation dependent. Its internal structure is concealed from application programs. <br/>
</p>
<p><b>SEE ALSO</b></p>

<p><b>mlocale_get_prop()</b></p> <h2>Variable Documentation</h2> <h3>MSymbol Miso639_1</h3> <h3>MSymbol Miso639_2</h3> <h3>MSymbol Mterritory</h3>
<p>The symbol whose name is 'territory'.</p> <h3>MSymbol Mmodifier</h3>
<p>The symbol whose name is 'modifier'.</p> <h3>MSymbol Mcodeset</h3>
<p>The symbol whose name is 'codeset'.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
