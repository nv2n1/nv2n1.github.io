---
title: "minput_config_variable(3)"
name: "minput_config_variable"
section: "3"
letter: "m"
url: "/docs/linux/man/3-minput_config_variable/"
description: "minput_config_variable –"
---

<p>minput_config_variable –</p>

 <h2>SYNOPSIS</h2>
<pre><code>int minput_config_variable (MSymbol language, MSymbol name, MSymbol variable, MPlist * value)</code></pre><h2>DESCRIPTION</h2>
<p>Configure the value of an input method variable. The <b>minput_config_variable()</b> function assigns <b>value</b> to the variable <b>variable</b> of the input method specified by <b>language</b> and <b>name</b>.</p>
<p>If <b>value</b> is a non-empty plist, it must be a plist of one element whose key is <b>Minteger</b>, <b>Msymbol</b>, or <b>Mtext</b>, and the value is of the corresponding type. That value is assigned to the variable.</p>
<p>If <b>value</b> is an empty plist, any configuration and customization of the variable are canceled, and the default value is assigned to the variable.</p>
<p>If <b>value</b> is NULL, the configuration of the variable is canceled, and the original value (what saved in per-user customization file, or the default value) is assigned to the variable.</p>
<p>In the latter two cases, <b>variable</b> can be <b>Mnil</b> to make all the variables of the input method the target of the operation.</p>
<p>If <b>name</b> is <b>Mnil</b>, this function configures the value of global variable, not that of a specific input method.</p>
<p>The configuration takes effect for input methods opened or re-opened later in the current session. To make the configuration take effect for the future session, it must be saved in a per-user customization file by the function <b>minput_save_config()</b>.</p> <h2>RETURN VALUE</h2>  <p>If the operation was successful, this function returns 0, otherwise returns -1. The operation fails in these cases:</p>

<ul> <li><b>value</b> is not in a valid form, the type does not match the definition, or the value is our of range.</li> <li><b>variable</b> is not available for the input method.</li> <li><b>language</b> and <b>name</b> do not specify an existing input method.  </li>
</ul> <h2>SEE ALSO</h2>
<p><b>minput_get_variable()</b>, <b>minput_save_config()</b>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2001 Information-technology Promotion Agency (IPA) <br/> Copyright (C) 2001-2011 National Institute of Advanced Industrial Science and Technology (AIST) <br/> Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License &lt;http://www.gnu.org/licenses/fdl.html&gt;.</p>
