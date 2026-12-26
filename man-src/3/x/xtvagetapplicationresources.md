---
title: "xtvagetapplicationresources(3)"
name: "xtvagetapplicationresources"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtvagetapplicationresources/"
description: "XtGetApplicationResources, XtVaGetApplicationResources – obtain application resources"
---

<p>XtGetApplicationResources, XtVaGetApplicationResources – obtain application resources</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtGetApplicationResources(Widget <i>w</i>, XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ArgList <i>args</i>, Cardinal <i>num_args</i>);</p>
<p>void XtVaGetApplicationResources(Widget <i>w</i>, XtPointer <i>base</i>, XtResourceList <i>resources</i>, Cardinal <i>num_resources</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>args</i></dt> 
<dd>Specifies the argument list to override resources obtained from the resource database.</dd> 
<dt><i>base</i></dt> 
<dd>Specifies the base address of the subpart data structure where the resources should be written.</dd> 
<dt><i>num_args</i></dt> 
<dd>Specifies the number of arguments in the argument list.</dd> 
<dt><i>num_resources</i></dt> 
<dd>Specifies the number of resources in the resource list.</dd> 
<dt><i>resources</i></dt> 
<dd>Specifies the resource list for the subpart.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget that wants resources for a subpart or that identifies the resource database to search.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies the variable arguments to override resources obtained from the resource database.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtGetApplicationResources</b> function first uses the passed widget, which is usually an application shell, to construct a resource name and class list, Then, it retrieves the resources from the argument list, the resource database, or the resource list default values. After adding base to each address, <b>XtGetApplicationResources</b> copies the resources into the address given in the resource list. If args is NULL, num_args must be zero. However, if num_args is zero, the argument list is not referenced. The portable way to specify application resources is to declare them as members of a structure and pass the address of the structure as the base argument.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
