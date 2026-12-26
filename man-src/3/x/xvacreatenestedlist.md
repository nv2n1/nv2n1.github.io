---
title: "xvacreatenestedlist(3)"
name: "xvacreatenestedlist"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xvacreatenestedlist/"
description: "XVaCreateNestedList – allocate a nested variable argument list"
---

<p>XVaCreateNestedList – allocate a nested variable argument list</p> <h2>SYNTAX</h2>
<p>typedef void * XVaNestedList;</p>
<p>XVaNestedList XVaCreateNestedList(int <i>dummy</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>dummy</i></dt> 
<dd>Specifies an unused argument (required by ANSI C).</dd> 
<dt>...</dt> 
<dd>Specifies the variable length argument list.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XVaCreateNestedList</b> function allocates memory and copies its arguments into a single list pointer, which may be used as a value for arguments requiring a list value. Any entries are copied as specified. Data passed by reference is not copied; the caller must ensure data remains valid for the lifetime of the nested list. The list should be freed using <b>XFree</b> when it is no longer needed.</p> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
