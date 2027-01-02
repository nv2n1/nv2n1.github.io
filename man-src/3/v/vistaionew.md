---
title: "VistaIONew(3)"
name: "vistaionew"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaionew/"
description: "VistaIONew – allocate storage for an instance of a data type"
---

<p>VistaIONew – allocate storage for an instance of a data type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
type *VistaIONew (type)
type;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>type</i></dt> 
<dd>Specifies a previously declared data type.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIONew</b> allocates storage for one instance of a data type. It is a convenience macro that calls <b>VistaIOMalloc</b>(3) with the following arguments specified:</p>
 <pre><b>((<i>type</i> *) VistaIOMalloc (sizeof (<i>type</i>))</b></pre> <h2>RETURN VALUES</h2>
<p><b>VistaIONew</b> returns a pointer to the allocated storage.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOMalloc</b>(3), <b>VistaIONewString</b>(3), <b>VistaIOError</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p>If there is insufficient memory to allocate the new block, <b>VistaIONew</b> terminates by calling <b>VistaIOError</b>(3) with the message ``Out of memory''.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p> <h2>ACKNOWLEDGMENT</h2>
<p>This macro and this manual page are based on similar ones included in the X Toolkit Intrinsics, which is Copyright 1985, 1986, 1987, 1988 Massachusetts Institute of Technology, Cambridge, Massachusetts, and Digital Equipment Corporation, Maynard, Massachusetts.</p>
