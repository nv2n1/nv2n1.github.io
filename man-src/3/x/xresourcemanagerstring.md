---
title: "xresourcemanagerstring(3)"
name: "xresourcemanagerstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xresourcemanagerstring/"
description: "XResourceManagerString, XScreenResourceString – obtain server resource properties"
---

<p>XResourceManagerString, XScreenResourceString – obtain server resource properties</p> <h2>SYNTAX</h2>
<p>char *XResourceManagerString(Display *<i>display</i>);</p>
<p>char *XScreenResourceString(Screen *<i>screen</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XResourceManagerString</b> function returns the RESOURCE_MANAGER property from the server's root window of screen zero, which was returned when the connection was opened using <b>XOpenDisplay</b>. The property is converted from type STRING to the current locale. The conversion is identical to that produced by <b>XmbTextPropertyToTextList</b> for a single element STRING property. The returned string is owned by Xlib and should not be freed by the client. The property value must be in a format that is acceptable to <b>XrmGetStringDatabase</b>. If no property exists, NULL is returned.</p>
<p>The <b>XScreenResourceString</b> function returns the SCREEN_RESOURCES property from the root window of the specified screen. The property is converted from type STRING to the current locale. The conversion is identical to that produced by <b>XmbTextPropertyToTextList</b> for a single element STRING property. The property value must be in a format that is acceptable to <b>XrmGetStringDatabase</b>. If no property exists, NULL is returned. The caller is responsible for freeing the returned string by using <b>XFree</b>.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
