---
title: "xmparsemappingcreate(3)"
name: "xmparsemappingcreate"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmparsemappingcreate/"
description: "XmParseMappingCreate – A compound string function to create a parse mapping \"XmParseMappingCreate\" \"compound string functions\" \"XmParseMappingCreate\""
---

<p><b>XmParseMappingCreate</b> – A compound string function to create a parse mapping &quot;XmParseMappingCreate&quot; &quot;compound string functions&quot; &quot;XmParseMappingCreate&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmParseMapping XmParseMappingCreate(
ArgList arglist,
Cardinal argcount);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmParseMappingCreate</b> creates a parse mapping for use in a parse table. This function allows the application to specify values for components of the parse mapping using a resource-style argument list.</p>
<dl> 
<dt><i>arglist</i></dt> 
<dd>Specifies the argument list</dd> 
<dt><i>argcount</i></dt> 
<dd>Specifies the number of attribute/value pairs in the argument list (<i>arglist</i>)</dd>
</dl>
<p>For a complete definition of <b>XmParseMapping</b> and its associated resources, see <b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3).</p> <h2>RETURN</h2>
<p>Returns the <b>XmParseMapping</b> object. The function allocates space to hold the returned <b>XmParseMapping</b> object. The application is responsible for managing the allocated space. The application can recover the allocated space by calling <b>XmParseMappingFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmparsemapping/">XmParseMapping</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingfree/">XmParseMappingFree</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappinggetvalues/">XmParseMappingGetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsemappingsetvalues/">XmParseMappingSetValues</a></b>(3), <b><a href="/docs/linux/man/3-xmparsetable/">XmParseTable</a></b>(3), and <b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3).</p>
