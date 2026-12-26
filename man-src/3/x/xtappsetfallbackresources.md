---
title: "xtappsetfallbackresources(3)"
name: "xtappsetfallbackresources"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtappsetfallbackresources/"
description: "XtAppSetFallbackResources – set fallback resources"
---

<p>XtAppSetFallbackResources – set fallback resources</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtAppSetFallbackResources(XtAppContext <i>app_context</i>, String* <i>specification_list</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>app_context</i></dt> 
<dd>Specifies the application context.</dd> 
<dt><i>specification_list</i></dt> 
<dd>Specifies a NULL-terminated list of resource specifications to pre-load the database, or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Each entry in <i>specification_list</i> points to a string in the format <b>XrmPutLineResource</b>. following a call to <b>XtAppSetFallbackResources</b>, when a resource database is being created for a particular screen and the Intrinsics are not able to find or read an application-specific class resource file and if <i>specification_list</i> is not NULL the resource specification in <i>specification_list</i> will be merged into the screen resource database in place of the application-specific class resource file. <b>XtAppSetFallbackResources</b> is not required to copy <i>specification_list</i>; the caller must ensure that the contents of the list and the strings addressed by the list remain valid until all displays are initialized or until <b>XtAppSetFallbackResources</b> is called again. The value NULL for <i>specification_list</i> removes any previous fallback resource specification for the application context. The intended use for fallback resources is to provide a minimal number of resources that will make the application usable (or at least terminate with helpful diagnostic messages) when some problem exists in finding and loading the application defaults file.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
