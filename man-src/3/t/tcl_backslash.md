---
title: "tcl_backslash(3)"
name: "tcl_backslash"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_backslash/"
description: "Tcl_Backslash – parse a backslash sequence"
---

<pre></pre> <h2>NAME</h2>
<p>Tcl_Backslash - parse a backslash sequence</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
char
Tcl_Backslash(src, countPtr)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*src</i> (in)</dt> 
<dd>Pointer to a string starting with a backslash.</dd> 
<dt>int <i>*countPtr</i> (out)</dt> 
<dd>If <i>countPtr</i> is not NULL, <i>*countPtr</i> gets filled in with number of characters in the backslash sequence, including the backslash character. <pre>    </pre>  </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The use of <b>Tcl_Backslash</b> is deprecated in favor of <b>Tcl_UtfBackslash</b>.</p>
<p>This is a utility procedure provided for backwards compatibility with non-internationalized Tcl extensions. It parses a backslash sequence and returns the low byte of the Unicode character corresponding to the sequence. <b>Tcl_Backslash</b> modifies <i>*countPtr</i> to contain the number of characters in the backslash sequence.</p>
<p>See the Tcl manual entry for information on the valid backslash sequences. All of the sequences described in the Tcl manual entry are supported by <b>Tcl_Backslash</b>.</p> <h2>SEE ALSO</h2>
<p>Tcl(3tcl), <a href="/docs/linux/man/3-tcl_utfbackslash/">Tcl_UtfBackslash</a>(3tcl)</p>
 <h2>KEYWORDS</h2>
<p>backslash, parse</p>
