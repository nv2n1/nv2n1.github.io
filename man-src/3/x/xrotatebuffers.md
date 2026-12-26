---
title: "xrotatebuffers(3)"
name: "xrotatebuffers"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xrotatebuffers/"
description: "XStoreBytes, XStoreBuffer, XFetchBytes, XFetchBuffer, XRotateBuffers – manipulate cut and paste buffers"
---

<p>XStoreBytes, XStoreBuffer, XFetchBytes, XFetchBuffer, XRotateBuffers – manipulate cut and paste buffers</p> <h2>SYNTAX</h2>
<p>int XStoreBytes(Display *<i>display</i>, _Xconst char *<i>bytes</i>, int <i>nbytes</i>);</p>
<p>int XStoreBuffer(Display *<i>display</i>, _Xconst char *<i>bytes</i>, int <i>nbytes</i>, int <i>buffer</i>);</p>
<p>char *XFetchBytes(Display *<i>display</i>, int *<i>nbytes_return</i>);</p>
<p>char *XFetchBuffer(Display *<i>display</i>, int *<i>nbytes_return</i>, int <i>buffer</i>);</p>
<p>int XRotateBuffers(Display *<i>display</i>, int <i>rotate</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>buffer</i></dt> 
<dd>Specifies the buffer in which you want to store the bytes or from which you want the stored data returned.</dd> 
<dt><i>bytes</i></dt> 
<dd>Specifies the bytes, which are not necessarily ASCII or null-terminated.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>nbytes</i></dt> 
<dd>Specifies the number of bytes to be stored.</dd> 
<dt><i>nbytes_return</i></dt> 
<dd>Returns the number of bytes in the buffer.</dd> 
<dt><i>rotate</i></dt> 
<dd>Specifies how much to rotate the cut buffers.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The data can have embedded null characters and need not be null-terminated. The cut buffer's contents can be retrieved later by any client calling <b>XFetchBytes</b>.</p>
<p><b>XStoreBytes</b> can generate a <b>BadAlloc</b> error.</p>
<p>If an invalid buffer is specified, the call has no effect. The data can have embedded null characters and need not be null-terminated.</p>
<p><b>XStoreBuffer</b> can generate a <b>BadAlloc</b> error.</p>
<p>The <b>XFetchBytes</b> function returns the number of bytes in the nbytes_return argument, if the buffer contains data. Otherwise, the function returns NULL and sets nbytes to 0. The appropriate amount of storage is allocated and the pointer returned. The client must free this storage when finished with it by calling <b>XFree</b>.</p>
<p>The <b>XFetchBuffer</b> function returns zero to the nbytes_return argument if there is no data in the buffer or if an invalid buffer is specified.</p>
<p><b>XFetchBuffer</b> can generate a <b>BadValue</b> error.</p>
<p>The <b>XRotateBuffers</b> function rotates the cut buffers, such that buffer 0 becomes buffer n, buffer 1 becomes n + 1 mod 8, and so on. This cut buffer numbering is global to the display. Note that <b>XRotateBuffers</b> generates <b>BadMatch</b> errors if any of the eight buffers have not been created.</p>
<p><b>XRotateBuffers</b> can generate a <b>BadMatch</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>Some argument or pair of arguments has the correct type and range but fails to match in some other way required by the request.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
