---
title: "xutf8textpropertytotextlist(3)"
name: "xutf8textpropertytotextlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xutf8textpropertytotextlist/"
description: "XmbTextListToTextProperty, XwcTextListToTextProperty, Xutf8TextListToTextProperty, XmbTextPropertyToTextList, XwcTextPropertyToTextList, Xutf8TextPropertyToTextList, XwcFreeStringList, XDefaultString – convert text lists and text property structures"
---

<p>XmbTextListToTextProperty, XwcTextListToTextProperty, Xutf8TextListToTextProperty, XmbTextPropertyToTextList, XwcTextPropertyToTextList, Xutf8TextPropertyToTextList, XwcFreeStringList, XDefaultString – convert text lists and text property structures</p> <h2>SYNTAX</h2>
<p>int XmbTextListToTextProperty(Display *<i>display</i>, char **<i>list</i>, int <i>count</i>, XICCEncodingStyle <i>style</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>int XwcTextListToTextProperty(Display *<i>display</i>, wchar_t **<i>list</i>, int <i>count</i>, XICCEncodingStyle <i>style</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>int Xutf8TextListToTextProperty(Display *<i>display</i>, char **<i>list</i>, int <i>count</i>, XICCEncodingStyle <i>style</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>int XmbTextPropertyToTextList(Display *<i>display</i>, _Xconst XTextProperty *<i>text_prop</i>, char ***<i>list_return</i>, int *<i>count_return</i>);</p>
<p>int XwcTextPropertyToTextList(Display *<i>display</i>, _Xconst XTextProperty *<i>text_prop</i>, wchar_t ***<i>list_return</i>, int *<i>count_return</i>);</p>
<p>int Xutf8TextPropertyToTextList(Display *<i>display</i>, _Xconst XTextProperty *<i>text_prop</i>, char ***<i>list_return</i>, int *<i>count_return</i>);</p>
<p>void XwcFreeStringList(wchar_t **<i>list</i>);</p>
<p>char *XDefaultString(void)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies a list of null-terminated character strings.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of strings specified.</dd> 
<dt><i>style</i></dt> 
<dd>Specifies the manner in which the property is encoded.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>list_return</i></dt> 
<dd>Returns a list of null-terminated character strings.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of strings.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the list of strings to be freed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XmbTextListToTextProperty</b>, <b>XwcTextListToTextProperty</b> and <b>Xutf8TextListToTextProperty</b> functions set the specified <b>XTextProperty</b> value to a set of null-separated elements representing the concatenation of the specified list of null-terminated text strings. The input text strings must be given in the current locale encoding (for <b>XmbTextListToTextProperty</b> and <b>XwcTextListToTextProperty</b>), or in UTF-8 encoding (for <b>Xutf8TextListToTextProperty</b>).</p>
<p>The functions set the encoding field of text_prop_return to an <b>Atom</b> for the specified display naming the encoding determined by the specified style and convert the specified text list to this encoding for storage in the text_prop_return value field. If the style <b>XStringStyle</b> or <b>XCompoundTextStyle</b> is specified, this encoding is “STRING” or “COMPOUND_TEXT”, respectively. If the style <b>XUTF8StringStyle</b> is specified, this encoding is “UTF8_STRING”. (This is an extension introduced by The XFree86 Project, Inc., in their 4.0.2 release. Its presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.) If the style <b>XTextStyle</b> is specified, this encoding is the encoding of the current locale. If the style <b>XStdICCTextStyle</b> is specified, this encoding is “STRING” if the text is fully convertible to STRING, else “COMPOUND_TEXT”. A final terminating null byte is stored at the end of the value field of text_prop_return but is not included in the nitems member.</p>
<p>If insufficient memory is available for the new value string, the functions return <b>XNoMemory</b>. If the current locale is not supported, the functions return <b>XLocaleNotSupported</b>. In both of these error cases, the functions do not set text_prop_return.</p>
<p>To determine if the functions are guaranteed not to return <b>XLocaleNotSupported</b>, use <b>XSupportsLocale</b>.</p>
<p>If the supplied text is not fully convertible to the specified encoding, the functions return the number of unconvertible characters. Each unconvertible character is converted to an implementation-defined and encoding-specific default string. Otherwise, the functions return <b>Success</b>. Note that full convertibility to all styles except <b>XStringStyle</b> is guaranteed.</p>
<p>To free the storage for the value field, use <b>XFree</b>.</p>
<p>The <b>XmbTextPropertyToTextList</b>, <b>XwcTextPropertyToTextList</b> and <b>Xutf8TextPropertyToTextList</b> functions return a list of text strings representing the null-separated elements of the specified <b>XTextProperty</b> structure. The returned strings are encoded using the current locale encoding (for <b>XmbTextPropertyToTextList</b> and <b>XwcTextPropertyToTextList</b>) or in UTF-8 (for <b>Xutf8TextPropertyToTextList</b>). The data in text_prop must be format 8.</p>
<p>Multiple elements of the property (for example, the strings in a disjoint text selection) are separated by a null byte. The contents of the property are not required to be null-terminated; any terminating null should not be included in text_prop.nitems.</p>
<p>If insufficient memory is available for the list and its elements, <b>XmbTextPropertyToTextList</b>, <b>XwcTextPropertyToTextList</b> and <b>Xutf8TextPropertyToTextList</b> return <b>XNoMemory</b>. If the current locale is not supported, the functions return <b>XLocaleNotSupported</b>. Otherwise, if the encoding field of text_prop is not convertible to the encoding of the current locale, the functions return <b>XConverterNotFound</b>. For supported locales, existence of a converter from COMPOUND_TEXT, STRING, UTF8_STRING or the encoding of the current locale is guaranteed if <b>XSupportsLocale</b> returns <b>True</b> for the current locale (but the actual text may contain unconvertible characters). Conversion of other encodings is implementation-dependent. In all of these error cases, the functions do not set any return values.</p>
<p>Otherwise, <b>XmbTextPropertyToTextList</b>, <b>XwcTextPropertyToTextList</b> and <b>Xutf8TextPropertyToTextList</b> return the list of null-terminated text strings to list_return and the number of text strings to count_return.</p>
<p>If the value field of text_prop is not fully convertible to the encoding of the current locale, the functions return the number of unconvertible characters. Each unconvertible character is converted to a string in the current locale that is specific to the current locale. To obtain the value of this string, use <b>XDefaultString</b>. Otherwise, <b>XmbTextPropertyToTextList</b>, <b>XwcTextPropertyToTextList</b> and <b>Xutf8TextPropertyToTextList</b> return <b>Success</b>.</p>
<p>To free the storage for the list and its contents returned by <b>XmbTextPropertyToTextList</b> or <b>Xutf8TextPropertyToTextList</b>, use <b>XFreeStringList</b>. To free the storage for the list and its contents returned by <b>XwcTextPropertyToTextList</b>, use <b>XwcFreeStringList</b>.</p>
<p>The <b>XwcFreeStringList</b> function frees memory allocated by <b>XwcTextPropertyToTextList</b>.</p>
<p>The <b>XDefaultString</b> function returns the default string used by Xlib for text conversion (for example, in <b>XmbTextPropertyToTextList</b>). The default string is the string in the current locale that is output when an unconvertible character is found during text conversion. If the string returned by <b>XDefaultString</b> is the empty string (&quot;&quot;), no character is output in the converted text. <b>XDefaultString</b> does not return NULL.</p>
<p>The string returned by <b>XDefaultString</b> is independent of the default string for text drawing; see <b>XCreateFontSet</b> to obtain the default string for an <b>XFontSet</b>.</p>
<p>The behavior when an invalid codepoint is supplied to any Xlib function is undefined.</p>
<p>The returned string is null-terminated. It is owned by Xlib and should not be modified or freed by the client. It may be freed after the current locale is changed. Until freed, it will not be modified by Xlib.</p>
<p>The functions <b>Xutf8TextListToTextProperty</b> and <b>Xutf8TextPropertyToTextList</b> are extensions introduced by The XFree86 Project, Inc., in their 4.0.2 release. Their presence is indicated by the macro <b>X_HAVE_UTF8_STRING</b>.</p> <h2>STRUCTURES</h2>
<p>The <b>XTextProperty</b> structure contains:</p>

<pre>typedef struct {
        unsigned char *value;   /* property data */
        Atom encoding;  /* type of property */
        int format;     /* 8, 16, or 32 */
        unsigned long nitems;   /* number of items in value */
} XTextProperty;
</pre>
<p>The <b>XICCEncodingStyle</b> structure contains:</p>

<table> <tr> <td>#define</td> <td>XNoMemory</td> <td>-1</td> </tr> <tr> <td>#define</td> <td>XLocaleNotSupported</td> <td>-2</td> </tr> <tr> <td>#define</td> <td>XConverterNotFound</td> <td>-3</td> </tr>
</table>
<pre>typedef enum {
        XStringStyle,           /* STRING */
        XCompoundTextStyle,     /* COMPOUND_TEXT */
        XTextStyle,             /* text in owner's encoding (current locale) */
        XStdICCTextStyle,       /* STRING, else COMPOUND_TEXT */
        XUTF8StringStyle        /* UTF8_STRING */
} XICCEncodingStyle;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xstringlisttotextproperty/">XStringListToTextProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
