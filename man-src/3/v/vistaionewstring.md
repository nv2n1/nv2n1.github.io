---
title: "VistaIONewString(3)"
name: "vistaionewstring"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaionewstring/"
description: "VistaIONewString – allocate a copy of a string"
---

<p>VistaIONewString – allocate a copy of a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;vistaio.h&gt;
VistaIOString VistaIONewString (string)
VistaIOString string;
</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt><i>string</i></dt> 
<dd>Specifies a null-terminated string.</dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>VistaIONewString</b> copies a string into a newly-allocated block of memory, which it obtains using <b>VistaIOMalloc</b>(3). It is a convenience macro that calls <b>VistaIOMalloc</b>(3) with the following arguments specified:</p>
 <pre><b>(strcpy (VistaIOMalloc (strlen (<i>string</i>) + 1), <i>string</i>))</b></pre> <h2>RETURN VALUES</h2>
<p><b>VistaIONewString</b> returns a pointer to the new copy of the string.</p> <h2>SEE ALSO</h2>
<p><b>VistaIOMalloc</b>(3), <b>VistaIONew</b>(3), <b>VistaIOError</b>(3),</p>
 <h2>DIAGNOSTICS</h2>
<p>If there is insufficient memory to allocate the new block, <b>VistaIONewString</b> terminates by calling <b>VistaIOError</b>(3) with the message ``Out of memory''.</p> <h2>AUTHOR</h2>
<p>Art Pope &lt;pope@cs.ubc.ca&gt;</p>
<p>Adaption to vistaio: Gert Wollny &lt;gw.fossdev@gmail.com&gt;</p> <h2>ACKNOWLEDGMENT</h2>
<p>This macro and this manual page are based on similar ones included in the X Toolkit Intrinsics, which is Copyright 1985, 1986, 1987, 1988 Massachusetts Institute of Technology, Cambridge, Massachusetts, and Digital Equipment Corporation, Maynard, Massachusetts.</p>
