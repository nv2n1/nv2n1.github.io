---
title: "m17nSymbol(3)"
name: "m17nsymbol"
section: "3"
letter: "m"
url: "/docs/linux/man/3-m17nsymbol/"
description: "m17nSymbol_-_Sy – – Symbol objects and API for them."
---

<p>m17nSymbol_-_Sy – - Symbol objects and API for them.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>MSymbol msymbol (const char *name) Get a symbol. MSymbol msymbol_as_managing_key (const char *name) Create a managing key. int msymbol_is_managing_key (MSymbol symbol) Check if a symbol is a managing key. MSymbol msymbol_exist (const char *name) char * msymbol_name (MSymbol symbol) int msymbol_put (MSymbol symbol, MSymbol key, void *val) Set the value of a symbol property. void * msymbol_get (MSymbol symbol, MSymbol key) Get the value of a symbol property. int msymbol_put_func (MSymbol symbol, MSymbol key, M17NFunc func) Set the value (function pointer) of a symbol property. M17NFunc msymbol_get_func (MSymbol symbol, MSymbol key) Get the value (function pointer) of a symbol property.</p><h3>Variables</h3><p>MSymbol Mnil Symbol whose name is 'nil'. MSymbol Mt Symbol whose name is 't'. MSymbol Mstring Symbol whose name is 'string'. MSymbol Msymbol Symbol whose name is 'symbol'.</p><h2>Detailed Description</h2>
<p>Symbol objects and API for them.</p>
<p>The m17n library uses objects called <i>symbols</i> as unambiguous identifiers. Symbols are similar to atoms in the X library, but a symbol can have zero or more <i>symbol</i> <i>properties</i>. A symbol property consists of a <i>key</i> and a <i>value</i>, where key is also a symbol and value is anything that can be cast to (void *)<i>.</i> <br/> <i> 'The symbol property that belongs to the symbol S and</i> <i>whose key is K' may be shortened to 'K property of S'.</i></p>
<p>Symbols are used mainly in the following three ways.</p>

<dl> 
<dt>•</dt> 
<dd>As keys of symbol properties and other properties.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>To represent various objects, e.g. charsets, coding systems, fontsets.</dd>
</dl>

<dl> 
<dt>•</dt> 
<dd>As arguments of the m17n library functions to control their behavior.</dd>
</dl>
<p>There is a special kind of symbol, a <i>managing</i> <i>key</i>. The value of a property whose key is a managing key must be a <i>managed</i> <i>object</i>. See <b>Managed Object</b> for the detail.</p> <h2>Variable Documentation</h2> <h3>MSymbol Mnil</h3>
<p>Symbol whose name is 'nil'. The symbol <b>Mnil</b> has the name 'nil'<b> and, in general, represents </b><i>false</i><b> or </b><i>no</i><b>. When coerced to 'int', its value is zero. </b><b>Mnil</b><b> can't have any symbol property.</b></p>
 <h3>MSymbol Mt</h3>
<p>Symbol whose name is 't'. The symbol <b>Mt</b> has the name 't'<b> and, in general, represents </b><i>true</i><b> or </b><i>yes</i><b>.</b></p>
 <h3>MSymbol Mstring</h3>
<p>Symbol whose name is 'string'. The symbol <b>Mstring</b> has the name 'string'<b> and is used as an argument of the functions </b><b>mchar_define_property()</b><b>, etc.</b></p>
 <h3>MSymbol Msymbol</h3>
<p>Symbol whose name is 'symbol'. The symbol <b>Msymbol</b> has the name 'symbol'<b> and is used as an argument of the functions </b><b>mchar_define_property()</b><b>, etc.</b></p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for The m17n Library from the source code.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
