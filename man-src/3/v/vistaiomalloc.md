---
title: "VistaIOMalloc(3)"
name: "vistaiomalloc"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiomalloc/"
description: "VistaIOMalloc, VistaIOCalloc, VistaIORealloc, VistaIOFree – memory allocation functions"
---

<p>VistaIOMalloc, VistaIOCalloc, VistaIORealloc, VistaIOFree – memory allocation functions</p> <h2>SYNOPSIS</h2>
<pre><code>VistaIOPointer VistaIOMalloc (size_t size);
VistaIOPointer VistaIOCalloc (size_t num, size_t elsize);
VistaIOPointer VistaIORealloc (VistaIOPointer ptr, size_t size);
void VistaIOFree (VistaIOPointer ptr);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>size</i></dt> 
<dd>Specifies the number of bytes desired.</dd> 
<dt><i>num</i></dt> 
<dd>Specifies the number of array elements desired.</dd> 
<dt><i>elsize</i></dt> 
<dd>Specifies the size of an array element, in bytes.</dd> 
<dt><i>ptr</i></dt> 
<dd>Specifies a pointer to the old storage or to the block of storage that is to be freed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>VistaIOMalloc</b> function returns a pointer to a block of storage of at least <i>size</i> bytes. It returns <small><b>NULL</b></small>, however, if <i>size</i> is zero.</p>
<p>The <b>VistaIOCalloc</b> function allocates space for <i>num</i> array elements of the size <i>elsize</i>, initializing the space to zero bits. Like <b>VistaIOMalloc</b>, it returns <small><b>NULL</b></small> if asked to allocate zero space.</p>
<p>The <b>VistaIORealloc</b> function changes a block of storage, pointed to by <i>ptr</i>, to be of size <i>size</i> (possibly moving it). If necessary, it allocates a new block at a different location, copies the old contents (or as much as will fit) into the new block, and then frees the old block. If <i>ptr</i> is <small><b>NULL</b></small>, <b>VistaIORealloc</b> allocates the new storage without copying the old contents; that is, it simply calls <b>VistaIOMalloc</b>. If <i>size</i> is zero, it frees storage pointed to by <i>ptr</i> and returns <small><b>NULL.</b></small></p>
<p>The <b>VistaIOFree</b> function frees storage, allowing it to be reused. If <i>ptr</i> is <small><b>NULL</b></small>, <b>VistaIOFree</b> has no effect.</p> <h2>RETURN VALUES</h2>
<p><b>VistaIOMalloc</b>, <b>VistaIOCalloc</b>, and <b>VistaIORealloc</b> each return a pointer to the allocated storage.</p>
<p><b>VistaIOFree</b> does not return a value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b>VistaIONew</b>(3), <b>VistaIONewString</b>(3), <b>VistaIOError</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p>If there is insufficient memory to allocate a requested block, <b>VistaIOMalloc</b>, <b>VistaIOCalloc</b>, or <b>VistaIORealloc</b> will terminate by calling <b>VistaIOError</b>(3) with the message ``Memory allocation failure''.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p> <h2>ACKNOWLEDGMENT</h2>
<p>These functions and this manual page are based on similar ones included in the X Toolkit Intrinsics, which is Copyright 1985, 1986, 1987, 1988 Massachusetts Institute of Technology, Cambridge, Massachusetts, and Digital Equipment Corporation, Maynard, Massachusetts.</p>
