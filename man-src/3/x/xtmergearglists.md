---
title: "xtmergearglists(3)"
name: "xtmergearglists"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtmergearglists/"
description: "XtSetArg, XtMergeArgLists – set and merge ArgLists"
---

<p>XtSetArg, XtMergeArgLists – set and merge ArgLists</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>int XtSetArg(Arg <i>arg</i>, String <i>name</i>, XtArgVal <i>value</i>);</p>
<p>ArgList XtMergeArgLists(ArgList <i>args1</i>, Cardinal <i>num_args1</i>, ArgList <i>args2</i>, Cardinal <i>num_args2</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>arg</i></dt> 
<dd>Specifies the name-value pair to set.</dd> 
<dt><i>args1</i></dt> 
<dd>Specifies the first <b>ArgList</b>.</dd> 
<dt><i>args2</i></dt> 
<dd>Specifies the second <b>ArgList</b>.</dd> 
<dt><i>num_args1</i></dt> 
<dd>Specifies the number of arguments in the first argument list.</dd> 
<dt><i>num_args2</i></dt> 
<dd>Specifies the number of arguments in the second argument list.</dd> 
<dt><i>name</i></dt> 
<dd>Specifies the name of the resource.</dd> 
<dt><i>value</i></dt> 
<dd>Specifies the value of the resource if it will fit in an <b>XtArgVal</b> or the address.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtSetArg</b> function is usually used in a highly stylized manner to minimize the probability of making a mistake; for example:</p>
 <pre>Arg args[20];
int n;
n = 0;
XtSetArg(args[n], XtNheight, 100);      n++;
XtSetArg(args[n], XtNwidth, 200);       n++;
XtSetValues(widget, args, n);
</pre> <p>Alternatively, an application can statically declare the argument list and use <b>XtNumber</b>:</p>
 <pre>static Args args[] = {
        {XtNheight, (XtArgVal) 100},
        {XtNwidth, (XtArgVal) 200},
};
XtSetValues(Widget, args, XtNumber(args));
</pre> <p>Note that you should not use auto-increment or auto-decrement within the first argument to <b>XtSetArg</b>. <b>XtSetArg</b> can be implemented as a macro that dereferences the first argument twice.</p>
<p>The <b>XtMergeArgLists</b> function allocates enough storage to hold the combined <b>ArgList</b> structures and copies them into it. Note that it does not check for duplicate entries. When it is no longer needed, free the returned storage by using <b>XtFree</b>.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtoffset/">XtOffset</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
