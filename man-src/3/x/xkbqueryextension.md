---
title: "xkbqueryextension(3)"
name: "xkbqueryextension"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xkbqueryextension/"
description: "XkbQueryExtension – Determines the compatibility of a library at runtime."
---

<p>XkbQueryExtension – Determines the compatibility of a library at runtime.</p> <h2>SYNOPSIS</h2>
<pre><code>Bool XkbQueryExtension (Display
    *dpy, int *opcode_rtrn, int
    *event_rtrn, int *error_rtrn, int
    *major_in_out, int
  *minor_in_out);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>dpy</i></dt> 
<dd>connection to the X server</dd> 
<dt><i>opcode_rtrn</i></dt> 
<dd>backfilled with the major extension opcode</dd> 
<dt><i>event_rtrn</i></dt> 
<dd>backfilled with the extension base event code</dd> 
<dt><i>error_rtrn</i></dt> 
<dd>backfilled with the extension base error code</dd> 
<dt><i>major_in_out</i></dt> 
<dd>compile time lib major version in, server major version out</dd> 
<dt><i>minor_in_out</i></dt> 
<dd>compile time lib min version in, server minor version out</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Call <i>XkbQueryExtension</i> to check for the presence and compatibility of the extension in the server and to initialize the extension. Because of potential version mismatches, you cannot use the generic extension mechanism functions ( <i>XQueryExtension</i> and <i>XInitExtension</i> ) for checking for the presence of, and initializing the Xkb extension.</p>
<p>You must call <i>XkbQueryExtension</i> or <i>XkbOpenDisplay</i> before using any other Xkb library interfaces, unless such usage is explicitly allowed in the interface description in this document. The exceptions are: <i>XkbIgnoreExtension, XkbLibraryVersion,</i> and a handful of audible-bell functions. You should not use any other Xkb functions if the extension is not present or is uninitialized. In general, calls to Xkb library functions made prior to initializing the Xkb extension cause BadAccess protocol errors.</p>
<p><i>XkbQueryExtension</i> both determines whether a compatible Xkb extension is present in the X server and initializes the extension when it is present.</p>
<p>The <i>XkbQueryExtension</i> function determines whether a compatible version of the X Keyboard Extension is present in the server. If a compatible extension is present, <i>XkbQueryExtension</i> returns True; otherwise, it returns False.</p>
<p>If a compatible version of Xkb is present, <i>XkbQueryExtension</i> initializes the extension. It backfills the major opcode for the keyboard extension in <i>opcode_rtrn,</i> the base event code in <i>event_rtrn,</i> the base error code in <i>error_rtrn,</i> and the major and minor version numbers of the extension in <i>major_in_out</i> and <i>minor_in_out.</i> The major opcode is reported in the <i>req_major</i> fields of some Xkb events. For a discussion of the base event code.</p> <h2>RETURN VALUES</h2>
<dl> 
<dt>True</dt> 
<dd>The <i>XkbQueryExtension</i> function returns True if it determines a compatible version of the X Keyboard Extension is present in the server.</dd> 
<dt>False</dt> 
<dd>The <i>XkbQueryExtension</i> function returns False if it determines a compatible version of the X Keyboard Extension is not present in the server.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xkbignoreextension/">XkbIgnoreExtension</a></b>(3), <b><a href="/docs/linux/man/3-xkblibraryversion/">XkbLibraryVersion</a></b>(3), <b><a href="/docs/linux/man/3-xkbopendisplay/">XkbOpenDisplay</a></b>(3)</p>
