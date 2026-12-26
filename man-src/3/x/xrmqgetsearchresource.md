---
title: "xrmqgetsearchresource(3)"
name: "xrmqgetsearchresource"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrmqgetsearchresource/"
description: "XrmGetResource, XrmQGetResource, XrmQGetSearchList, XrmQGetSearchResource – retrieve database resources and search lists"
---

<p>XrmGetResource, XrmQGetResource, XrmQGetSearchList, XrmQGetSearchResource – retrieve database resources and search lists</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Xresource.h&gt;</p>
<p>Bool XrmGetResource(XrmDatabase <i>database</i>, char *<i>str_name</i>, char *<i>str_class</i>, char **<i>str_type_return</i>, XrmValue *<i>value_return</i>);</p>
<p>Bool XrmQGetResource(XrmDatabase <i>database</i>, XrmNameList <i>quark_name</i>, XrmClassList <i>quark_class</i>, XrmRepresentation *<i>quark_type_return</i>, XrmValue *<i>value_return</i>);</p>
<p>typedef XrmHashTable *XrmSearchList;</p>
<p>Bool XrmQGetSearchList(XrmDatabase <i>database</i>, XrmNameList <i>names</i>, XrmClassList <i>classes</i>, XrmSearchList <i>list_return</i>, int <i>list_length</i>);</p>
<p>Bool XrmQGetSearchResource(XrmSearchList <i>list</i>, XrmName <i>name</i>, XrmClass <i>class</i>, XrmRepresentation *<i>type_return</i>, XrmValue *<i>value_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>class</i></dt> 
<dd>Specifies the resource class.</dd> 
<dt><i>classes</i></dt> 
<dd>Specifies a list of resource classes.</dd> 
<dt><i>database</i></dt> 
<dd>Specifies the database that is to be used.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the search list returned by <b>XrmQGetSearchList</b>.</dd> 
<dt><i>list_length</i></dt> 
<dd>Specifies the number of entries (not the byte size) allocated for list_return.</dd> 
<dt><i>list_return</i></dt> 
<dd>Returns a search list for further use.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the resource name.</dd> 
<dt><i>names</i></dt> 
<dd>Specifies a list of resource names.</dd> 
<dt><i>quark_class</i></dt> 
<dd>Specifies the fully qualified class of the value being retrieved (as a quark).</dd> 
<dt><i>quark_name</i></dt> 
<dd>Specifies the fully qualified name of the value being retrieved (as a quark).</dd> 
<dt><i>quark_type_return</i></dt> 
<dd>Returns the representation type of the destination (as a quark).</dd> 
<dt><i>str_class</i></dt> 
<dd>Specifies the fully qualified class of the value being retrieved (as a string).</dd> 
<dt><i>str_name</i></dt> 
<dd>Specifies the fully qualified name of the value being retrieved (as a string).</dd> 
<dt><i>str_type_return</i></dt> 
<dd>Returns the representation type of the destination (as a string).</dd> 
<dt><i>type_return</i></dt> 
<dd>Returns data representation type.</dd> 
<dt><i>value_return</i></dt> 
<dd>Returns the value in the database.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XrmGetResource</b> and <b>XrmQGetResource</b> functions retrieve a resource from the specified database. Both take a fully qualified name/class pair, a destination resource representation, and the address of a value (size/address pair). The value and returned type point into database memory; therefore, you must not modify the data.</p>
<p>The database only frees or overwrites entries on <b>XrmPutResource</b>, <b>XrmQPutResource</b>, or <b>XrmMergeDatabases</b>. A client that is not storing new values into the database or is not merging the database should be safe using the address passed back at any time until it exits. If a resource was found, both <b>XrmGetResource</b> and <b>XrmQGetResource</b> return <b>True</b>; otherwise, they return <b>False</b>.</p>
<p>The <b>XrmQGetSearchList</b> function takes a list of names and classes and returns a list of database levels where a match might occur. The returned list is in best-to-worst order and uses the same algorithm as <b>XrmGetResource</b> for determining precedence. If list_return was large enough for the search list, <b>XrmQGetSearchList</b> returns <b>True</b>; otherwise, it returns <b>False</b>.</p>
<p>The size of the search list that the caller must allocate is dependent upon the number of levels and wildcards in the resource specifiers that are stored in the database. The worst case length is %3 sup n%, where <i>n</i> is the number of name or class components in names or classes.</p>
<p>When using <b>XrmQGetSearchList</b> followed by multiple probes for resources with a common name and class prefix, only the common prefix should be specified in the name and class list to <b>XrmQGetSearchList</b>.</p>
<p>The <b>XrmQGetSearchResource</b> function searches the specified database levels for the resource that is fully identified by the specified name and class. The search stops with the first match. <b>XrmQGetSearchResource</b> returns <b>True</b> if the resource was found; otherwise, it returns <b>False</b>.</p>
<p>A call to <b>XrmQGetSearchList</b> with a name and class list containing all but the last component of a resource name followed by a call to <b>XrmQGetSearchResource</b> with the last component name and class returns the same database entry as <b>XrmGetResource</b> and <b>XrmQGetResource</b> with the fully qualified name and class.</p> <h2>MATCHING RULES</h2>
<p>The algorithm for determining which resource database entry matches a given query is the heart of the resource manager. All queries must fully specify the name and class of the desired resource (use of the characters “*” and “?” are not permitted). The library supports up to 100 components in a full name or class. Resources are stored in the database with only partially specified names and classes, using pattern matching constructs. An asterisk (*) is a loose binding and is used to represent any number of intervening components, including none. A period (.) is a tight binding and is used to separate immediately adjacent components. A question mark (?) is used to match any single component name or class. A database entry cannot end in a loose binding; the final component (which cannot be the character “?”) must be specified. The lookup algorithm searches the database for the entry that most closely matches (is most specific for) the full name and class being queried. When more than one database entry matches the full name and class, precedence rules are used to select just one.</p>
<p>The full name and class are scanned from left to right (from highest level in the hierarchy to lowest), one component at a time. At each level, the corresponding component and/or binding of each matching entry is determined, and these matching components and bindings are compared according to precedence rules. Each of the rules is applied at each level before moving to the next level, until a rule selects a single entry over all others. The rules, in order of precedence, are:</p>
<dl> 
<dt>1.</dt> 
<dd>An entry that contains a matching component (whether name, class, or the character “?”) takes precedence over entries that elide the level (that is, entries that match the level in a loose binding).</dd> 
<dt>2.</dt> 
<dd>An entry with a matching name takes precedence over both entries with a matching class and entries that match using the character “?”. An entry with a matching class takes precedence over entries that match using the character “?”.</dd> 
<dt>3.</dt> 
<dd>An entry preceded by a tight binding takes precedence over entries preceded by a loose binding.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xrminitialize/">XrmInitialize</a></b>(3), <b><a href="/docs/linux/man/3-xrmmergedatabases/">XrmMergeDatabases</a></b>(3), <b><a href="/docs/linux/man/3-xrmputresource/">XrmPutResource</a></b>(3), <b><a href="/docs/linux/man/3-xrmuniquequark/">XrmUniqueQuark</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
