---
title: "xrmenumeratedatabase(3)"
name: "xrmenumeratedatabase"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmenumeratedatabase/"
description: "XrmEnumerateDatabase – enumerate resource database entries"
---

<p>XrmEnumerateDatabase – enumerate resource database entries</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Xresource.h&gt;</p>
<table> <tr> <td>#define</td> <td>XrmEnumAllLevels</td> <td>0</td> </tr> <tr> <td>#define</td> <td>XrmEnumOneLevel</td> <td>1</td> </tr>
</table>
<p>Bool XrmEnumerateDatabase(XrmDatabase <i>database</i>, XrmNameList <i>name_prefix</i>, XrmClassList <i>class_prefix</i>, int <i>mode</i>, Bool (*<i>proc</i>)(), XPointer <i>arg</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>database</i></dt> 
<dd>Specifies the resource database.</dd> 
<dt><i>name_prefix</i></dt> 
<dd>Specifies the resource name prefix.</dd> 
<dt><i>class_prefix</i></dt> 
<dd>Specifies the resource class prefix.</dd> 
<dt><i>mode</i></dt> 
<dd>Specifies the number of levels to enumerate.</dd> 
<dt><i>proc</i></dt> 
<dd>Specifies the procedure that is to be called for each matching entry.</dd> 
<dt><i>arg</i></dt> 
<dd>Specifies the user-supplied argument that will be passed to the procedure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XrmEnumerateDatabase</b> function calls the specified procedure for each resource in the database that would match some completion of the given name/class resource prefix. The order in which resources are found is implementation-dependent. If mode is <b>XrmEnumOneLevel</b>, a resource must match the given name/class prefix with just a single name and class appended. If mode is <b>XrmEnumAllLevels</b>, the resource must match the given name/class prefix with one or more names and classes appended. If the procedure returns <b>True</b>, the enumeration terminates and the function returns <b>True</b>. If the procedure always returns <b>False</b>, all matching resources are enumerated and the function returns <b>False</b>.</p>
<p>The procedure is called with the following arguments:</p>

<pre>(*<i>proc</i>)(<i>database</i>, <i>bindings</i>, <i>quarks</i>, <i>type</i>, <i>value</i>, <i>arg</i>)
        XrmDatabase *<i>database</i>;
        XrmBindingList <i>bindings</i>;
        XrmQuarkList <i>quarks</i>;
        XrmRepresentation *<i>type</i>;
        XrmValue *<i>value</i>;
        XPointer <i>arg</i>;
</pre>
<p>The bindings and quarks lists are terminated by <b>NULLQUARK</b>. Note that pointers to the database and type are passed, but these values should not be modified.</p>
<p>The procedure must not modify the database. If Xlib has been initialized for threads, the procedure is called with the database locked and the result of a call by the procedure to any Xlib function using the same database is not defined.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrmgetresource/">XrmGetResource</a></b>(3), <b><a href="/docs/linux/man/3-xrminitialize/">XrmInitialize</a></b>(3), <b><a href="/docs/linux/man/3-xrmputresource/">XrmPutResource</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
