---
title: "elf_errmsg(3)"
name: "elf_errmsg"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_errmsg/"
description: "elf_errmsg – return the error message string for a given libelf error code."
---

<p>elf_errmsg – return the error message string for a given libelf error code.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
const char *elf_errmsg(int err);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_errmsg</b> function retrieves a human-readable string corresponding to the most recent error code set by a libelf library function. If <i>err</i> is 0, the function returns the error message for the most recent error code. If <i>err</i> is non-zero, the function returns the error message for the specified error code.</p>
 <h2>PARAMETERS</h2>
<dl> 
<dt><i>err</i></dt> 
<dd>An <i>int</i> value specifying the error code. If this value is 0, the function returns the error message for the most recent error or NULL if none occurred. If this value is -1, the behaviour is similar to the previous case except that a legal string will be returned instead of NULL.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>The <b>elf_errmsg</b> function returns a string containing the error message. If there is no corresponding error message, it returns NULL.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errno</b>(3)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
