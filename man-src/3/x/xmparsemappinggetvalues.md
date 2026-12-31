---
title: "xmparsemappinggetvalues(3)"
name: "xmparsemappinggetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsemappinggetvalues/"
description: "XmParseMappingGetValues – A compound string function to retrieve attributes of a parse mapping \"XmParseMappingGetValues\" \"compound string functions\" \"XmParseMappingGetValues\""
---

<p><b>XmParseMappingGetValues</b> – A compound string function to retrieve attributes of a parse mapping &quot;XmParseMappingGetValues&quot; &quot;compound string functions&quot; &quot;XmParseMappingGetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmParseMappingGetValues(
XmParseMapping parse_mapping,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseMappingGetValues</b> retrieves attributes of an <b>XmParseMapping</b> object, using a resource-style argument list. If the <b>XmNsubstitute</b> resource is in the <i>arglist</i>, the function will allocate space to hold the returned <b>XmString</b> value. The application is responsible for managing this allocated space. The application can recover the allocated space by calling <b>XmStringFree</b>.</p>
<dl> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of <b>XmParseMapping</b> and its associated resources, see <b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingcreate/">XmParseMappingCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingfree/">XmParseMappingFree</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingsetvalues/">XmParseMappingSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
