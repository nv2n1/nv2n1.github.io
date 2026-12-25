---
title: "ttk_getcurrenttheme(3)"
name: "ttk_getcurrenttheme"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_getcurrenttheme/"
description: "Ttk_CreateTheme, Ttk_GetTheme, Ttk_GetDefaultTheme, Ttk_GetCurrentTheme – create and use Tk themes."
---

<p>Ttk_CreateTheme, Ttk_GetTheme, Ttk_GetDefaultTheme, Ttk_GetCurrentTheme – create and use Tk themes.</p> <h2>SYNOPSIS</h2>
<pre><code>Ttk_Theme Ttk_CreateTheme(interp, name, parentTheme);
Ttk_Theme Ttk_GetTheme(interp, name);
Ttk_Theme Ttk_GetDefaultTheme(interp);
Ttk_Theme Ttk_GetCurrentTheme(interp);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp * <i>interp</i> (in)</dt> 
<dd>The Tcl interpreter in which to register/query available themes.</dd> 
<dt>Ttk_Theme <i>parentTheme</i> (in)</dt> 
<dd>Fallback or parent theme from which the new theme will inherit elements and layouts.</dd> 
<dt>const char * <i>name</i> (in)</dt> 
<dd>The name of the theme.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>Ttk_RegisterLayout, Ttk_BuildLayout</p>
