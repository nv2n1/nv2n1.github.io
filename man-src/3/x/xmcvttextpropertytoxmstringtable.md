---
title: "xmcvttextpropertytoxmstringtable(3)"
name: "xmcvttextpropertytoxmstringtable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvttextpropertytoxmstringtable/"
description: "XmCvtTextPropertyToXmStringTable – A function that converts from a TextProperty Structure to a StringTable \"XmCvtTextPropertyToXmStringTable\""
---

<p><b>XmCvtTextPropertyToXmStringTable</b> – A function that converts from a TextProperty Structure to a StringTable &quot;XmCvtTextPropertyToXmStringTable&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmCvtTextPropertyToXmStringTable (display, text_prop, string_table_return, count_return)
        Display *display;
        XTextProperty   *text_prop;
        XmStringTable   *string_table_return;
        int     *count_return;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtTextPropertyToXmStringTable</b> converts the specified <b>XTextProperty</b> structure into an <b>XmStringTable</b>, as follows:</p>
<dl> 
<dt> •</dt> 
<dd>If the encoding member of <i>text_prop</i> is the Atom <b>STRING</b>, each returned <b>XmString</b> has a tag of &quot;ISO8859-1&quot; and a text type of <b>XmCHARSET_TEXT</b>.</dd> 
<dt> •</dt> 
<dd>If the encoding member of <i>text_prop</i> is the encoding of the current locale, and if that encoding is not <b>STRING</b>, each returned <b>XmString</b> has a tag of <b>_MOTIF_DEFAULT_LOCALE</b> and a text type of <b>XmMULTIBYTE_TEXT</b>.</dd> 
<dt> •</dt> 
<dd>If the encoding member of <i>text_prop</i> is other than <b>STRING</b> or the encoding of the current locale, the contents of the returned compound strings are implementation dependent.</dd>
</dl>
<p>If conversion depends on the locale and the current locale is not supported, the function returns <b>XLocaleNotSupported</b>. If conversion to the encoding of the current locale is required and if the locale is supported but no converter is available for the encoding specified in <i>text_prop</i>, the function returns <b>XConverterNotFound</b>. For supported locales, existence of a converter from <b>COMPOUND_TEXT</b>, <b>STRING</b>, <b>UTF8_STRING</b>, or the encoding of the current locale is guaranteed if <b>XSupportsLocale</b> returns True for the current locale (but the actual text may contain unconvertible characters). Conversion of other encodings to the encoding of the current locale is implementation dependent. In all of these error cases, the function does not set any return values.</p>
<p>If an element of the value member of <i>text_prop</i> is not convertible to <b>XmString</b>, the corresponding entry in the returned <b>XmStringTable</b> will be NULL, and <b>XmCvtTextPropertyToXmStringTable</b> returns Success.</p>
<p>To free the storage for the <b>XmStringTable</b> and its <i>count_return</i> compound strings returned by this function, first free each <b>XmString</b> in the table using <b>XmStringFree</b>, and then free the <b>XmStringTable</b> itself using <b>XtFree</b>.</p>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies a pointer to the <b>XTextProperty</b>. The format member of <i>text_prop</i> must be 8.</dd> 
<dt><i>string_table_return</i></dt> 
<dd>Specifies the <b>XmStringTable</b> array into which the converted compound strings are placed.</dd> 
<dt><i>count_return</i></dt> 
<dd>Specifies the number of <b>XmString</b>s returned by this function.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon success, this function returns the set of <b>XmString</b>s in <i>string_table_return</i>, and it returns the number of <b>XmString</b>s in <i>count_return</i>, and returns Success. Otherwise, it returns the following:</p>
<dl> 
<dt><b>XLocaleNotSupported</b></dt> 
<dd>Returned if conversion depends on the locale and the current locale is not supported.</dd> 
<dt><b>XConverterNotFound</b></dt> 
<dd>Returned if conversion to the encoding of the current locale is required and if the locale is supported but no converter is available for the encoding specified in <i>text_prop</i>.</dd>
</dl> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmcvtxmstringtabletotextproperty/">XmCvtXmStringTableToTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xmtext/">XmText</a></b>(3), and <b><a href="/docs/linux/man/3-xmtextgetstring/">XmTextGetString</a></b>(3).</p>
