---
title: "xtgeterrordatabasetext(3)"
name: "xtgeterrordatabasetext"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtgeterrordatabasetext/"
description: "XtGetErrorDatabase, XtGetErrorDatabaseText – obtain error database"
---

<p>XtGetErrorDatabase, XtGetErrorDatabaseText – obtain error database</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XrmDatabase *XtGetErrorDatabase(void);</p>
<p>void XtGetErrorDatabaseText(const char *<i>name</i>, const char *<i>type</i>, const char *<i>class</i>, const char *<i>defaultMsg</i>, char *<i>buffer_return</i>, int <i>nbytes</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>buffer_return</i></dt> 
<dd>Specifies the buffer into which the error message is to be returned.</dd> 
<dt><i>class</i></dt> 
<dd>Specifies the resource class of the error message.</dd> 
<dt><i>default</i></dt> 
<dd>Specifies the default message to use.</dd> 
<dt><i>name</i></dt> 
<dd></dd> 
<dt><i>type</i></dt> 
<dd>Specifies the name and type that are concatenated to form the resource name of the error message.</dd> 
<dt><i>nbytes</i></dt> 
<dd>Specifies the size of the buffer in bytes.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtGetErrorDatabase</b> function has been superceded by <b>XtAppGetErrorDatabase</b>.</p>
<p>The <b>XtGetErrorDatabaseText</b> function has been superceded by <b>XtAppGetErrorDatabaseText</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xtappgeterrordatabase/">XtAppGetErrorDatabase</a></b>(3) <b><a href="/docs/linux/man/3-xtappgeterrordatabasetext/">XtAppGetErrorDatabaseText</a></b>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
