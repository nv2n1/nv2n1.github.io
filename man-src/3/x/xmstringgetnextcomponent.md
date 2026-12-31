---
title: "xmstringgetnextcomponent(3)"
name: "xmstringgetnextcomponent"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringgetnextcomponent/"
description: "XmStringGetNextComponent – A compound string function that returns the type and value of the next component in a compound string \"XmStringGetNextComponent\" \"compound string functions\" \"XmStringGetNextComponent\""
---

<p><b>XmStringGetNextComponent</b> – A compound string function that returns the type and value of the next component in a compound string &quot;XmStringGetNextComponent&quot; &quot;compound string functions&quot; &quot;XmStringGetNextComponent&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmStringComponentType XmStringGetNextComponent(
XmStringContext context,
char **text,
XmStringTag *tag,
XmStringDirection *direction,
XmStringComponentType *unknown_tag,
unsigned short *unknown_length,
unsigned char **unknown_value);</code></pre><h2>DESCRIPTION</h2>
<p>This function is obsolete and exists for compatibility with previous releases. It is replaced by <b>XmStringGetNextTriple</b>. <b>XmStringGetNextComponent</b> returns the type and value of the next component in the compound string identified by <i>context</i>. Components are returned one at a time. On return, only some output parameters will be valid; which ones can be determined by examining the returned component type. The following table describes the valid returns for each component type.</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Valid Fields</b></td> <td><b>Component Type</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><i>tag</i></td> <td><b>XmSTRING_COMPONENT_LOCALE, XmSTRING_COMPONENT_TAG</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><i>text</i></td> <td><b>XmSTRING_COMPONENT_LOCALE_TEXT, XmSTRING_COMPONENT_TEXT, XmSTRING_COMPONENT_WIDECHAR_TEXT</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><i>direction</i></td> <td><b>XmSTRING_COMPONENT_DIRECTION</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><i>unknown_tag, unknown_length, unknown_value</i></td> <td><b>XmSTRING_COMPONENT_LAYOUT_POP, XmSTRING_COMPONENT_LAYOUT_PUSH, XmSTRING_COMPONENT_TAB, XmSTRING_COMPONENT_RENDITION_BEGIN, XmSTRING_COMPONENT_RENDITION_END</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr> <tr> <td style="border-right-style: solid;"><i>no valid field</i></td> <td><b>XmSTRING_COMPONENT_SEPARATOR, XmSTRING_COMPONENT_END, XmSTRING_COMPONENT_UNKNOWN</b></td> </tr> <tr> <td style="border-right-style: solid;"></td> <td></td> </tr>
</table>
<p>Note that several components produce a return value of <b>XmSTRING_COMPONENT_UNKNOWN</b>. The data returned by these components is returned in the <i>unknown_tag</i>, <i>unknown_length</i>, and <i>unknown_value</i> fields. This apparent inconsistency is designed to accommodate older applications that may not be equipped to handle the newer component types of Motif version 2.0 and beyond. Consequently, the use of this procedure is not recommended. Instead, use the <b>XmStringGetNextTriple</b> procedure, which provides all the functionality of <b>XmStringGetNextComponent</b>, and is fully compatible with the newer component types.</p>
<p>If the function return value is <b>XmSTRING_COMPONENT_LOCALE_TEXT</b> or <b>XmSTRING_COMPONENT_TEXT</b>, the the function allocates space to hold the returned <i>text</i>. If the function return value is <b>XmSTRING_COMPONENT_FONTLIST_ELEMENT_TAG</b>, or <b>XmSTRING_COMPONENT_TAG</b>, then the function allocates space to hold the returned <i>tag</i>. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XtFree</b>.</p>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the string context structure that was allocated by the <b>XmStringInitContext</b> function.</dd> 
<dt><i>text</i></dt> 
<dd>Specifies a pointer to a NULL terminated string.</dd> 
<dt><i>tag</i></dt> 
<dd>Specifies a pointer to the tag component associated with the text. The value <b>XmFONTLIST_DEFAULT_TAG</b> identifies a locale text segment.</dd> 
<dt><i>direction</i></dt> 
<dd>Specifies a pointer to the direction of the text.</dd> 
<dt><i>unknown_tag</i></dt> 
<dd>Specifies a pointer to the tag of an unknown component.</dd> 
<dt><i>unknown_length</i></dt> 
<dd>Specifies a pointer to the length of an unknown component.</dd> 
<dt><i>unknown_value</i></dt> 
<dd>Specifies a pointer to the value of an unknown component.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the type of component found. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a list of component types.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcreate/">XmStringCreate</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringinitcontext/">XmStringInitContext</a></b>(3).</p>
