---
title: "xuniquecontext(3)"
name: "xuniquecontext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xuniquecontext/"
description: "XSaveContext, XFindContext, XDeleteContext, XUniqueContext – associative look-up routines"
---

<p>XSaveContext, XFindContext, XDeleteContext, XUniqueContext – associative look-up routines</p> <h2>SYNTAX</h2>
<p>int XSaveContext(Display *<i>display</i>, XID <i>rid</i>, XContext <i>context</i>, _Xconst char *<i>data</i>);</p>
<p>int XFindContext(Display *<i>display</i>, XID <i>rid</i>, XContext <i>context</i>, XPointer *<i>data_return</i>);</p>
<p>int XDeleteContext(Display *<i>display</i>, XID <i>rid</i>, XContext <i>context</i>);</p>
<p>XContext XUniqueContext(void);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>context</i></dt> 
<dd>Specifies the context type to which the data belongs.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the data to be associated with the window and type.</dd> 
<dt><i>data_return</i></dt> 
<dd>Returns the data.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>rid</i></dt> 
<dd>Specifies the resource ID with which the data is associated.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If an entry with the specified resource ID and type already exists, <b>XSaveContext</b> overrides it with the specified context. The <b>XSaveContext</b> function returns a nonzero error code if an error has occurred and zero otherwise. Possible errors are <b>XCNOMEM</b> (out of memory).</p>
<p>Because it is a return value, the data is a pointer. The <b>XFindContext</b> function returns a nonzero error code if an error has occurred and zero otherwise. Possible errors are <b>XCNOENT</b> (context-not-found).</p>
<p>The <b>XDeleteContext</b> function deletes the entry for the given resource ID and type from the data structure. This function returns the same error codes that <b>XFindContext</b> returns if called with the same arguments. <b>XDeleteContext</b> does not free the data whose address was saved.</p>
<p>The <b>XUniqueContext</b> function creates a unique context type that may be used in subsequent calls to <b>XSaveContext</b>.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
