---
title: "m17nPlist(3)"
name: "m17nplist"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nplist/"
description: "m17nPlist – Property List"
---

<p>m17nPlist – Property List</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>MPlist * mplist_deserialize (MText *mt) Generate a property list by deserializing an M-text. MPlist * mplist (void) Create a property list object. MPlist * mplist_copy (MPlist *plist) Copy a property list. MPlist * mplist_put (MPlist *plist, MSymbol key, void *val) Set the value of a property in a property list. void * mplist_get (MPlist *plist, MSymbol key) Get the value of a property in a property list. MPlist * mplist_put_func (MPlist *plist, MSymbol key, M17NFunc func) Set the value (function pointer) of a property in a property list. M17NFunc mplist_get_func (MPlist *plist, MSymbol key) Get the value (function pointer) of a property in a property list. MPlist * mplist_add (MPlist *plist, MSymbol key, void *val) Add a property at the end of a property list. MPlist * mplist_push (MPlist *plist, MSymbol key, void *val) Add a property at the beginning of a property list. void * mplist_pop (MPlist *plist) Remove a property at the beginning of a property list. MPlist * mplist_find_by_key (MPlist *plist, MSymbol key) Find a property of a specific key in a property list. MPlist * mplist_find_by_value (MPlist *plist, void *val) Find a property of a specific value in a property list. MPlist * mplist_next (MPlist *plist) Return the next sublist of a property list. MPlist * mplist_set (MPlist *plist, MSymbol key, void *val) Set the first property in a property list. int mplist_length (MPlist *plist) Return the length of a property list. MSymbol mplist_key (MPlist *plist) Return the key of the first property in a property list. void * mplist_value (MPlist *plist) Return the value of the first property in a property list.</p><h3>Variables</h3><p>MSymbol Minteger Symbol whose name is 'integer'. MSymbol Mplist Symbol whose name is 'plist'. MSymbol Mtext Symbol whose name is 'mtext'.</p><h2>Detailed Description</h2>
<pre>@addtogroup m17nPlist
@brief Property List objects and API for them.
A @e property @e list (or @e plist for short) is a list of zero or
more properties.  A property consists of a @e key and a @e value,
where key is a symbol and value is anything that can be cast to
&lt;tt&gt;(void *)&lt;/tt&gt;.
If the key of a property is a @e managing @e key, its @e value is
a @e managed @e object.  A property list itself is a managed
objects.
If each key of a plist is one of #Msymbol, #Mtext, #Minteger, and
#Mplist, the plist is called as @e well-formed and represented by
the following notation in the documentation.
</pre>

<pre>      PLIST ::= '(' ELEMENT * ')'
      ELEMENT ::= INTEGER | SYMBOL | M-TEXT | PLIST
      M-TEXT ::= '&quot;' text data ... '&quot;'
</pre>

<pre>For instance, if a plist has four elements; integer -20, symbol of
name &quot;sym&quot;, M-text of contents &quot;abc&quot;, and plist of integer 10 and
symbol of name &quot;another-symbol&quot;, it is represented as this:
  (-20 sym &quot;abc&quot; (10 another-symbol))
</pre> <h2>Variable Documentation</h2> <h3>MSymbol Minteger</h3>
<p>Symbol whose name is 'integer'. The symbol Minteger<b> has the name 'integer'</b>. The value of a property whose key is Minteger<b> must be an integer.</b></p>
 <h3>MSymbol Mplist</h3>
<p>Symbol whose name is 'plist'. The symbol Mplist<b> has the name 'plist'</b>. It is a managing key. A value of a property whose key is Mplist<b> must be a plist.</b></p>
 <h3>MSymbol Mtext</h3>
<p>Symbol whose name is 'mtext'. The symbol Mtext<b> has the name 'mtext'</b>. It is a managing key. A value of a property whose key is Mtext<b> must be an M-text.</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
