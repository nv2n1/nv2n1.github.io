---
title: "minput_get_variable(3)"
name: "minput_get_variable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_get_variable/"
description: "minput_get_variable –"
---

<p>minput_get_variable –</p>

 <h2>SYNOPSIS</h2>
<pre><code>MPlist* minput_get_variable (MSymbol language, MSymbol name, MSymbol variable)</code></pre><h2>DESCRIPTION</h2>
<pre>@brief Get information about input method variable(s).
The minput_get_variable() function returns information about
variable @b variable of the input method specified by @b language and @b name.
An input method variable controls behavior of an input method.
There are two kinds of variables, global and local.  A global
variable has a global definition, and the description and the value
may be inherited by a local variable.  Each input method defines a
local variable which has local value.  It may also declare a
local variable that inherits definition of a global variable of
the same name.
If @b language is #Mt and @b name is #Mnil, information about a global
variable is returned.  Otherwise information about a local variable
is returned.
If @b variable is #Mnil, information about all variables is
returned.
The return value is a @e well-formed plist (@ref m17nPlist) of this
format:
</pre>

<pre>  ((NAME DESCRIPTION STATUS VALUE [VALID-VALUE ...]) ...)
</pre><p>NAME is a symbol representing the variable name.</p>
<p>DESCRIPTION is an M-text describing the variable, or <b>Mnil</b> if the variable has no description.</p>
<p>STATUS is a symbol representing how the value is decided. The value is <b>Mnil</b> (the default value), <b>Mcustomized</b> (the value is customized by per-user customization file), or <b>Mconfigured</b> (the value is set by the call of <b>minput_config_variable()</b>). For a local variable only, it may also be <b>Minherited</b> (the value is inherited from the corresponding global variable).</p>
<p>VALUE is the initial value of the variable. If the key of this element is <b>Mt</b>, the variable has no initial value. Otherwise, the key is <b>Minteger</b>, <b>Msymbol</b>, or <b>Mtext</b> and the value is of the corresponding type.</p>
<p>VALID-VALUEs (if any) specify which values the variable can have. They have the same type (i.e. having the same key) as VALUE except for the case that VALUE is an integer. In that case, VALID-VALUE may be a plist of two integers specifying the range of possible values.</p>
<p>If there no VALID-VALUE, the variable can have any value as long as the type is the same as VALUE.</p>
<p>If <b>variable</b> is not <b>Mnil</b>, the first element of the returned plist contains the information about <b>variable</b>.</p> <h2>RETURN VALUE</h2>  <p>If the requested information was found, a pointer to a non-empty plist is returned. As the plist is kept in the library, the caller must not modify nor free it.</p>
<p>Otherwise (the specified input method or the specified variable does not exist), NULL is returned.</p>
 <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
