---
title: "xquerytree(3)"
name: "xquerytree"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerytree/"
description: "XQueryTree – query window tree information"
---

<p>XQueryTree – query window tree information</p> <h2>SYNTAX</h2>
<p>Status XQueryTree(Display *<i>display</i>, Window <i>w</i>, Window *<i>root_return</i>, Window *<i>parent_return</i>, Window **<i>children_return</i>, unsigned int *<i>nchildren_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>children_return</i></dt> 
<dd>Returns the list of children.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>nchildren_return</i></dt> 
<dd>Returns the number of children.</dd> 
<dt><i>parent_return</i></dt> 
<dd>Returns the parent window.</dd> 
<dt><i>root_return</i></dt> 
<dd>Returns the root window.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the window whose list of children, root, parent, and number of children you want to obtain.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XQueryTree</b> function returns the root ID, the parent window ID, a pointer to the list of children windows (NULL when there are no children), and the number of children in the list for the specified window. The children are listed in current stacking order, from bottom-most (first) to top-most (last). <b>XQueryTree</b> returns zero if it fails and nonzero if it succeeds. To free a non-NULL children list when it is no longer needed, use <b>XFree</b>.</p>
<p><b>XQueryTree</b> can generate a <b>BadWindow</b> error.</p> <h2>BUGS</h2>
<p>This really should return a screen *, not a root window ID.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xgetwindowattributes/">XGetWindowAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xquerypointer/">XQueryPointer</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
