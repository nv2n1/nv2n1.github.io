---
title: "xtnewstring(3)"
name: "xtnewstring"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtnewstring/"
description: "XtMalloc, XtCalloc, XtRealloc, XtFree, XtNew, XtNewString – memory management functions"
---

<p>XtMalloc, XtCalloc, XtRealloc, XtFree, XtNew, XtNewString – memory management functions</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>char *XtMalloc(Cardinal <i>size</i>);</p>
<p>char *XtCalloc(Cardinal <i>num</i>, Cardinal <i>size</i>);</p>
<p>char *XtRealloc(char *<i>ptr</i>, Cardinal <i>num</i>);</p>
<p>void XtFree(char *<i>ptr</i>);</p>
<p><i>type</i> *XtNew(<i>type</i>);</p>
<p>String XtNewString(String <i>string</i>);</p>
<p>Cardinal XtAsprintf(char **<i>new_string</i>, const char *<i>format</i>, ...);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>num</i></dt> 
<dd>Specifies the number of bytes or array elements.</dd> 
<dt><i>ptr</i></dt> 
<dd>Specifies a pointer to the old storage or to the block of storage that is to be freed.</dd> 
<dt><i>size</i></dt> 
<dd>Specifies the size of an array element (in bytes) or the number of bytes desired.</dd> 
<dt><i>string</i></dt> 
<dd>Specifies a previously declared string.</dd> 
<dt><i>type</i></dt> 
<dd>Specifies a previously declared data type.</dd> 
<dt><i>new_string</i></dt> 
<dd>Specifies a pointer to write a newly allocated string to.</dd> 
<dt><i>format</i></dt> 
<dd>Specifies a formatting string as defined by <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3c)</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtMalloc</b> functions returns a pointer to a block of storage of at least the specified size bytes. If there is insufficient memory to allocate the new block, <b>XtMalloc</b> calls <b>XtErrorMsg</b>.</p>
<p>The <b>XtCalloc</b> function allocates space for the specified number of array elements of the specified size and initializes the space to zero. If there is insufficient memory to allocate the new block, <b>XtCalloc</b> calls <b>XtErrorMsg</b>.</p>
<p>The <b>XtRealloc</b> function changes the size of a block of storage (possibly moving it). Then, it copies the old contents (or as much as will fit) into the new block and frees the old block. If there is insufficient memory to allocate the new block, <b>XtRealloc</b> calls <b>XtErrorMsg</b>. If ptr is NULL, <b>XtRealloc</b> allocates the new storage without copying the old contents; that is, it simply calls <b>XtMalloc</b>.</p>
<p>The <b>XtFree</b> function returns storage and allows it to be reused. If ptr is NULL, <b>XtFree</b> returns immediately.</p>
<p><b>XtNew</b> returns a pointer to the allocated storage. If there is insufficient memory to allocate the new block, <b>XtNew</b> calls <b>XtErrorMsg</b>. <b>XtNew</b> is a convenience macro that calls <b>XtMalloc</b> with the following arguments specified:</p>

<p>((type *) XtMalloc((unsigned) sizeof(type))</p>
<p><b>XtNewString</b> returns a pointer to a new string which is a duplicate of <i>string</i>. If there is insufficient memory to allocate the new block, or the argument is NULL <b>XtNewString</b> returns NULL. The memory can be freed with <b>XtFree</b>.</p>
<p>The <b>XtAsprintf</b> function allocates space for a string large enough to hold the string specified by the <a href="/docs/linux/man/3-sprintf/">sprintf</a>(3c) format pattern when used with the remaining arguments, and fills it with the formatted results. The address of the allocated string is placed into the pointer passed as ret. The length of the string (not including the terminating null byte) is returned. If there is insufficient memory to allocate the new block, <b>XtAsprintf</b> calls <b>XtErrorMsg</b>.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
