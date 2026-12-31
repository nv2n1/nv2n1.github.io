---
title: "xmparsemappingsetvalues(3)"
name: "xmparsemappingsetvalues"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsemappingsetvalues/"
description: "XmParseMappingSetValues – A compound string function to set attributes of a parse mapping \"XmParseMappingSetValues\" \"compound string functions\" \"XmParseMappingSetValues\""
---

<p><b>XmParseMappingSetValues</b> – A compound string function to set attributes of a parse mapping &quot;XmParseMappingSetValues&quot; &quot;compound string functions&quot; &quot;XmParseMappingSetValues&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
void XmParseMappingSetValues(
XmParseMapping parse_mapping,
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseMappingSetValues</b> specifies attributes of an <b>XmParseMapping</b> object, using a resource-style argument list.</p>
<dl> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of <b>XmParseMapping</b> and its associated resources, see <b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3).</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingcreate/">XmParseMappingCreate</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingfree/">XmParseMappingFree</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappinggetvalues/">XmParseMappingGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
