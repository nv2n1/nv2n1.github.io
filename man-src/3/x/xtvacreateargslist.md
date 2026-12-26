---
title: "xtvacreateargslist(3)"
name: "xtvacreateargslist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtvacreateargslist/"
description: "XtVaCreateArgsList – dynamically allocate a varargs list"
---

<p>XtVaCreateArgsList – dynamically allocate a varargs list</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtVarArgsList XtVaCreateArgsList(XtPointer <i>unused</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>unused</i></dt> 
<dd>Must be specified as NULL.</dd> 
<dt><i>...</i></dt> 
<dd>Specifies a variable parameter list of resource name and value pairs.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtVaCreateArgsList</b> function allocates memory and copies its arguments into a single list pointer, which may be used with <b>XtVaNestedList</b>. The end of both lists is identified by a <i>name</i> entry containing NULL. Any entries of type <b>XtVaTypedArg</b> are copied as specified without applying conversions. Data passed by reference (including Strings) are not copied, only the pointers themselves; the caller must ensure that the data remain valid for the lifetime of the created varargs list. The list should be freed using <b>XtFree</b> when no longer needed.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
