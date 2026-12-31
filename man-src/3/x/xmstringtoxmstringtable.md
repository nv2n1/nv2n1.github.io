---
title: "xmstringtoxmstringtable(3)"
name: "xmstringtoxmstringtable"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xmstringtoxmstringtable/"
description: "XmStringToXmStringTable – A convenience function that converts a single compound string to a table of compound strings \"XmStringTableToXmString\""
---

<p><b>XmStringToXmStringTable</b> – A convenience function that converts a single compound string to a table of compound strings &quot;XmStringTableToXmString&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;Xm/Xm.h&gt;
Cardinal XmStringToXmStringTable(
XmString string,
XmString break_component,
XmStringTable *table);</code></pre><h2>DESCRIPTION</h2>
<p><b>XmStringToXmStringTable</b> takes as input a single compound string and a specified string component (such as a tab) and returns a table of compound strings consisting of portions of <i>string</i> delimited by components matching <i>break_component</i>. The components marking breaks will not appear in the resulting table.</p>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies the <b>XmString</b> to be converted.</dd> 
<dt><i>break_component</i></dt> 
<dd>Specifies the <b>XmStringComponent</b> that will be used to indicate where to split <i>string</i> to form the individual elements of <i>table</i>. The most useful types will be <b>XmSTRING_COMPONENT_SEPARATOR</b> and <b>XmSTRING_COMPONENT_TAB</b>. Refer to the <b><a href="/docs/linux/man/3-xmstringcomponenttype/">XmStringComponentType</a></b>(3) reference page for a complete list of possible component types. Note, however, that the <b>XmSTRING_COMPONENT_UNKNOWN</b> component is not a possible type.</dd> 
<dt><i>table</i></dt> 
<dd>Returns the equivalent <b>XmStringTable</b>. The function will allocate space to hold the returned <b>XmStringTable</b>. When the application no longer needs the returned <b>XmStringTable</b>, the application should call <b>XmStringFree</b> once for each compound string in the table, and then calling <b>XtFree</b> to deallocate the <b>XmStringTable</b> itself.</dd>
</dl> <h2>RETURN</h2>
<p>Returns the number of compound strings in <i>table</i>.</p> <h2>RELATED</h2>
<p><b><a href="/docs/linux/man/3-xmstringtable/">XmStringTable</a></b>(3).</p>
