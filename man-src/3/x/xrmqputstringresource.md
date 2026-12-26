---
title: "xrmqputstringresource(3)"
name: "xrmqputstringresource"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmqputstringresource/"
description: "XrmPutResource, XrmQPutResource, XrmPutStringResource, XrmQPutStringResource, XrmPutLineResource – store database resources"
---

<p>XrmPutResource, XrmQPutResource, XrmPutStringResource, XrmQPutStringResource, XrmPutLineResource – store database resources</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Xresource.h&gt;</p>
<p>void XrmPutResource(XrmDatabase *<i>database</i>, char *<i>specifier</i>, char *<i>type</i>, XrmValue *<i>value</i>);</p>
<p>void XrmQPutResource(XrmDatabase *<i>database</i>, XrmBindingList <i>bindings</i>, XrmQuarkList <i>quarks</i>, XrmRepresentation <i>type</i>, XrmValue *<i>value</i>);</p>
<p>void XrmPutStringResource(XrmDatabase *<i>database</i>, _Xconst char *<i>specifier</i>, _Xconst char *<i>value</i>);</p>
<p>void XrmQPutStringResource(XrmDatabase *<i>database</i>, XrmBindingList <i>bindings</i>, XrmQuarkList <i>quarks</i>, _Xconst char *<i>value</i>);</p>
<p>void XrmPutLineResource(XrmDatabase *<i>database</i>, _Xconst char *<i>line</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>bindings</i></dt> 
<dd>Specifies a list of bindings.</dd> 
<dt><i>database</i></dt> 
<dd>Specifies the resource database.</dd> 
<dt><i>line</i></dt> 
<dd>Specifies the resource name and value pair as a single string.</dd> 
<dt><i>quarks</i></dt> 
<dd>Specifies the complete or partial name or the class list of the resource.</dd> 
<dt><i>specifier</i></dt> 
<dd>Specifies a complete or partial specification of the resource.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies the type of the resource.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the value of the resource, which is specified as a string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If database contains NULL, <b>XrmPutResource</b> creates a new database and returns a pointer to it. <b>XrmPutResource</b> is a convenience function that calls <b>XrmStringToBindingQuarkList</b> followed by:</p>

<pre>XrmQPutResource(database, bindings, quarks, XrmStringToQuark(type), value)
</pre>
<p>If the specifier and type are not in the Host Portable Character Encoding, the result is implementation-dependent. The value is stored in the database without modification.</p>
<p>If database contains NULL, <b>XrmQPutResource</b> creates a new database and returns a pointer to it. If a resource entry with the identical bindings and quarks already exists in the database, the previous type and value are replaced by the new specified type and value. The value is stored in the database without modification.</p>
<p>If database contains NULL, <b>XrmPutStringResource</b> creates a new database and returns a pointer to it. <b>XrmPutStringResource</b> adds a resource with the specified value to the specified database. <b>XrmPutStringResource</b> is a convenience function that first calls <b>XrmStringToBindingQuarkList</b> on the specifier and then calls <b>XrmQPutResource</b>, using a “String” representation type. If the specifier is not in the Host Portable Character Encoding, the result is implementation-dependent. The value is stored in the database without modification.</p>
<p>If database contains NULL, <b>XrmQPutStringResource</b> creates a new database and returns a pointer to it. <b>XrmQPutStringResource</b> is a convenience routine that constructs an <b>XrmValue</b> for the value string (by calling <b>strlen</b> to compute the size) and then calls <b>XrmQPutResource</b>, using a “String” representation type. The value is stored in the database without modification.</p>
<p>If database contains NULL, <b>XrmPutLineResource</b> creates a new database and returns a pointer to it. <b>XrmPutLineResource</b> adds a single resource entry to the specified database. The line should be in valid ResourceLine format (see section 15.1) terminated by a newline or null character; the database that results from using a string with incorrect syntax is implementation-dependent. The string is parsed in the locale of the database. If the <b>ResourceName</b> is not in the Host Portable Character Encoding, the result is implementation-dependent. Note that comment lines are not stored.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrmgetresource/">XrmGetResource</a></b>(3), <b><a href="/docs/linux/man/3-xrminitialize/">XrmInitialize</a></b>(3), <b><a href="/docs/linux/man/3-xrmmergedatabases/">XrmMergeDatabases</a></b>(3), <b><a href="/docs/linux/man/3-xrmuniquequark/">XrmUniqueQuark</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
