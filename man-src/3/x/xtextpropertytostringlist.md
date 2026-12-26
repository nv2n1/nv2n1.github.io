---
title: "xtextpropertytostringlist(3)"
name: "xtextpropertytostringlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtextpropertytostringlist/"
description: "XStringListToTextProperty, XTextPropertyToStringList, XFreeStringList, XTextProperty – convert string lists and text property structure"
---

<p>XStringListToTextProperty, XTextPropertyToStringList, XFreeStringList, XTextProperty – convert string lists and text property structure</p> <h2>SYNTAX</h2>
<p>Status XStringListToTextProperty(char **<i>list</i>, int <i>count</i>, XTextProperty *<i>text_prop_return</i>);</p>
<p>Status XTextPropertyToStringList(XTextProperty *<i>text_prop</i>, char ***<i>list_return</i>, int *<i>count_return</i>);</p>
<p>void XFreeStringList(char **<i>list</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>count</i></dt> 
<dd>Specifies the number of strings.</dd> 
<dt><i>count_return</i></dt> 
<dd>Returns the number of strings.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the list of strings to be freed.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies a list of null-terminated character strings.</dd> 
<dt><i>list_return</i></dt> 
<dd>Returns a list of null-terminated character strings.</dd> 
<dt><i>text_prop</i></dt> 
<dd>Specifies the <b>XTextProperty</b> structure to be used.</dd> 
<dt><i>text_prop_return</i></dt> 
<dd>Returns the <b>XTextProperty</b> structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XStringListToTextProperty</b> function sets the specified <b>XTextProperty</b> to be of type STRING (format 8) with a value representing the concatenation of the specified list of null-separated character strings. An extra null byte (which is not included in the nitems member) is stored at the end of the value field of text_prop_return. The strings are assumed (without verification) to be in the STRING encoding. If insufficient memory is available for the new value string, <b>XStringListToTextProperty</b> does not set any fields in the <b>XTextProperty</b> structure and returns a zero status. Otherwise, it returns a nonzero status. To free the storage for the value field, use <b>XFree</b>.</p>
<p>The <b>XTextPropertyToStringList</b> function returns a list of strings representing the null-separated elements of the specified <b>XTextProperty</b> structure. The data in text_prop must be of type STRING and format 8. Multiple elements of the property (for example, the strings in a disjoint text selection) are separated by NULL (encoding 0). The contents of the property are not null-terminated. If insufficient memory is available for the list and its elements, <b>XTextPropertyToStringList</b> sets no return values and returns a zero status. Otherwise, it returns a nonzero status. To free the storage for the list and its contents, use <b>XFreeStringList</b>.</p>
<p>The <b>XFreeStringList</b> function releases memory allocated by <b>XmbTextPropertyToTextList</b>, <b>Xutf8TextPropertyToTextList</b> and <b>XTextPropertyToStringList</b> and the missing charset list allocated by <b>XCreateFontSet</b>.</p> <h2>STRUCTURES</h2>
<p>The <b>XTextProperty</b> structure contains:</p>

<pre>typedef struct {
        unsigned char *value;   /* property data */
        Atom encoding;  /* type of property */
        int format;     /* 8, 16, or 32 */
        unsigned long nitems;   /* number of items in value */
} XTextProperty;
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xallocclasshint/">XAllocClassHint</a></b>(3), <b><a href="/docs/linux/man/3-xallociconsize/">XAllocIconSize</a></b>(3), <b><a href="/docs/linux/man/3-xallocsizehints/">XAllocSizeHints</a></b>(3), <b><a href="/docs/linux/man/3-xallocwmhints/">XAllocWMHints</a></b>(3), <b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xsetcommand/">XSetCommand</a></b>(3), <b><a href="/docs/linux/man/3-xsettransientforhint/">XSetTransientForHint</a></b>(3), <b><a href="/docs/linux/man/3-xsettextproperty/">XSetTextProperty</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmclientmachine/">XSetWMClientMachine</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmcolormapwindows/">XSetWMColormapWindows</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmiconname/">XSetWMIconName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmname/">XSetWMName</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3), <b><a href="/docs/linux/man/3-xsetwmprotocols/">XSetWMProtocols</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
