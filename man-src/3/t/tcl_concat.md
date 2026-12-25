---
title: "tcl_concat(3)"
name: "tcl_concat"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_concat/"
description: "Tcl_Concat – concatenate a collection of strings"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_Concat - concatenate a collection of strings</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
const char *
Tcl_Concat(argc, argv)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>int <i>argc</i> (in)</dt> 
<dd>Number of strings.</dd> 
<dt>const char *const <i>argv[]</i> (in)</dt> 
<dd>Array of strings to concatenate. Must have <i>argc</i> entries. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p><b>Tcl_Concat</b> is a utility procedure used by several of the Tcl commands. Given a collection of strings, it concatenates them together into a single string, with the original strings separated by spaces. This procedure behaves differently than <b>Tcl_Merge</b>, in that the arguments are simply concatenated: no effort is made to ensure proper list structure. However, in most common usage the arguments will all be proper lists themselves; if this is true, then the result will also have proper list structure.</p>
<p><b>Tcl_Concat</b> eliminates leading and trailing white space as it copies strings from <b>argv</b> to the result. If an element of <b>argv</b> consists of nothing but white space, then that string is ignored entirely. This white-space removal was added to make the output of the <b>concat</b> command cleaner-looking.</p>
<p>The result string is dynamically allocated using <b>Tcl_Alloc</b>; the caller must eventually release the space by calling <b>Tcl_Free</b>.</p> <h2>SEE ALSO</h2>
<p>Tcl_ConcatObj</p> <h2>KEYWORDS</h2>
<p>concatenate, strings</p>
