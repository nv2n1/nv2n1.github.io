---
title: "xmstringtabletoxmstring(3)"
name: "xmstringtabletoxmstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringtabletoxmstring/"
description: "XmStringTableToXmString – A convenience function that converts a compound string table to a single compound string \"XmStringTableToXmString\""
---

<p><b>XmStringTableToXmString</b> – A convenience function that converts a compound string table to a single compound string &quot;XmStringTableToXmString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
XmString XmStringTableToXmString(
XmStringTable table,
Cardinal count,
XmString break_component);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringTableToXmString</b> takes as input <i>table</i> of compound strings and a specified string component (such as a tab) and returns a single compound string consisting of each of the elements of <i>table</i> concatenated together with a single copy of <i>break_component</i> inserted between each element.</p>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies an <b>XmStringTable</b> containing the compound strings to be converted.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of compound strings in <i>table</i>.</dd> 
<dt><i>break_component</i></dt> 
<dd>Specifies the <b>XmStringComponent</b> that will be inserted in the result to separate the individual elements of <i>table</i>. The most useful types will be <b>XmSTRING_COMPONENT_SEPARATOR</b> and <b>XmSTRING_COMPONENT_TAB</b>. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a complete list of possible component types. Note, however, that the <b>XmSTRING_COMPONENT_UNKNOWN</b> component is not a possible type.</dd>
</dl> <h2>RETURN</h2>
<p>Returns a new <b>XmString</b>. The function will allocate space to hold the returned compound string. When the application no longer needs the returned compound string, the application should call <b>XmStringFree</b>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstring/">XmString</a></b>(3), <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3), and <b><a href="/docs/linux/man/3-xmstringfree/">XmStringFree</a></b>(3).</p>
