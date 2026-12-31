---
title: "xmcvtxmstringtabletotextproperty(3)"
name: "xmcvtxmstringtabletotextproperty"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmcvtxmstringtabletotextproperty/"
description: "XmCvtXmStringTableToTextProperty – A function that converts from XmStringTable to an XTextProperty Structure \"XmCvtXmStringTableToTextProperty\""
---

<p><b>XmCvtXmStringTableToTextProperty</b> – A function that converts from XmStringTable to an XTextProperty Structure &quot;XmCvtXmStringTableToTextProperty&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
int XmCvtXmStringTableToTextProperty (display, string_table, count, style, text_prop_return)
        Display *display;
        XmStringTable   string_table;
        int     count;
        XmICCEncodingStyle      style;
        XTextProperty   *text_prop_return;
(void)</code></pre><h2>DESCRIPTION</h2>
<p><b>XmCvtXmStringTableToTextProperty</b> converts the <b>XmString</b>s in the specified <b>XmStringTable</b> into an <b>XTextProperty</b> structure.</p>
<p>The function sets the encoding member of <i>text_prop_return</i> to an <b>Atom</b> for the specified display naming the encoding determined by the specified style, and it converts the first <i>count</i> compound strings in the specified <b>XmStringTable</b> to this encoding for storage in the <i>text_prop_return</i> value member. Following are the possible encoding styles:</p>
<dl> 
<dt><b>XmSTYLE_COMPOUND_STRING</b></dt> 
<dd>The encoding is <b>_MOTIF_COMPOUND_STRING</b>. The function converts each specified <b>XmString</b> to a compound string in Byte Stream format.</dd> 
<dt><b>XmSTYLE_COMPOUND_TEXT</b></dt> 
<dd>The encoding is <b>COMPOUND_TEXT</b>. The function converts each specified <b>XmString</b> to compound text.</dd> 
<dt><b>XmSTYLE_LOCALE</b></dt> 
<dd>The encoding is the encoding of the current locale. The function converts each specified <b>XmString</b> to the encoding of the current locale.</dd> 
<dt><b>XmSTYLE_STRING</b></dt> 
<dd>The encoding is <b>STRING</b> (plain C strings encoded in ISO8859-1), and the function converts each specified <b>XmString</b> to <b>STRING</b>.</dd> 
<dt><b>XmSTYLE_TEXT</b></dt> 
<dd>If all specified <b>XmString</b>s are fully convertible to the encoding of the current locale, the encoding is the encoding of the current locale, and the function converts each specified <b>XmString</b> to the encoding of the current locale. Otherwise, the encoding is <b>COMPOUND_TEXT</b>, and the function converts each specified compound string to compound text.</dd> 
<dt><b>XmSTYLE_STANDARD_ICC_TEXT</b></dt> 
<dd>If all specified <b>XmString</b>s are fully convertible to <b>STRING</b>, the encoding is <b>STRING</b>, and the function converts each specified <b>XmString</b> to <b>STRING</b>. Otherwise, the encoding is <b>COMPOUND_TEXT</b>, and the function converts each specified <b>XmString</b> to compound text.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>string_table</i></dt> 
<dd>Specifies a set of <b>XmString</b>s.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of <b>XmString</b>s to be converted in <i>string_table</i>.</dd> 
<dt><i>style</i></dt> 
<dd>Specifies the manner in which the property is encoded.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd>
</dl>
<p>To free the storage for the value member of the <b>XTextProperty</b>, use <b>XtFree</b>.</p> <h2>RETURN VALUES</h2>
<p>If conversion depends on the locale and the current locale is not supported, the function returns <b>XLocaleNotSupported</b>. In both of these cases, the function does not set <i>text_prop_return</i>.</p>
<p>To determine whether the function is guaranteed not to return <b>XLocaleNotSupported</b>, use <b>XSupportsLocale</b>.</p> <h2>RELATED INFORMATION</h2>
<p><b><a href="/docs/linux/man/3-xmcvtxmstringtobytestream/">XmCvtXmStringToByteStream</a></b>(3), <b><a href="/docs/linux/man/3-xmcvttextpropertytoxmstringtable/">XmCvtTextPropertyToXmStringTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringtable/">XmStringTable</a></b>(3).</p>
