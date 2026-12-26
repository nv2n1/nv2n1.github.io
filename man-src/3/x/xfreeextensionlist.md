---
title: "xfreeextensionlist(3)"
name: "xfreeextensionlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xfreeextensionlist/"
description: "XQueryExtension, XListExtensions, XFreeExtensionList – list available extensions"
---

<p>XQueryExtension, XListExtensions, XFreeExtensionList – list available extensions</p> <h2>SYNTAX</h2>
<p>Bool XQueryExtension(<i>display, </i><i>name</i><i>, </i><i>major_opcode_return</i><i>, </i><i>first_event_return</i><i>, </i><i>first_error_return</i><i>)</i></p>
<p>char **XListExtensions(<i>display</i>, <i>nextensions_return</i>)</p>
<p>XFreeExtensionList(<i>list</i>)</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the extension name.</dd> 
<dt><i>major_opcode_return</i></dt> 
<dd>Returns the major opcode.</dd> 
<dt><i>first_event_return</i></dt> 
<dd>Returns the first event code, if any.</dd> 
<dt><i>first_error_return</i></dt> 
<dd>Returns the first error code, if any.</dd> 
<dt><i>nextensions_return</i></dt> 
<dd>Returns the number of extensions listed.</dd> 
<dt><i>list</i></dt> 
<dd>Specifies the list of extension names.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <i>XQueryExtension</i> function determines if the named extension is present. If the extension is not present, <i>XQueryExtension</i> returns <i>False</i>; otherwise, it returns <i>True</i>. If the extension is present, <i>XQueryExtension</i> returns the major opcode for the extension to major_opcode_return; otherwise, it returns zero. Any minor opcode and the request formats are specific to the extension. If the extension involves additional event types, <i>XQueryExtension</i> returns the base event type code to first_event_return; otherwise, it returns zero. The format of the events is specific to the extension. If the extension involves additional error codes, <i>XQueryExtension</i> returns the base error code to first_error_return; otherwise, it returns zero. The format of additional data in the errors is specific to the extension. If the extension name is not in the Host Portable Character Encoding the result is implementation-dependent. Uppercase and lowercase matter; the strings “thing”, “Thing”, and “thinG” are all considered different names.</p>
<p>The <i>XListExtensions</i> function returns a list of all extensions supported by the server. If the data returned by the server is in the Latin Portable Character Encoding, then the returned strings are in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent.</p>
<p>The <i>XFreeExtensionList</i> function frees the memory allocated by <i>XListExtensions</i>.</p>
