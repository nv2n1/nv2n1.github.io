---
title: "elf_errno(3)"
name: "elf_errno"
section: "3"
letter: "e"
url: "/docs/linux/man/3-elf_errno/"
description: "elf_errno – retrieve the error code of the last failing libelf function call."
---

<p>elf_errno – retrieve the error code of the last failing libelf function call.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libelf.h&gt;
int elf_errno(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>elf_errno</b> function retrieves the error code of the last failing libelf library function. This error code indicates the type of error that occurred during the failing function call. Each thread maintains its own separate error code.</p>
 <h2>PARAMETERS</h2>
<p>This function does not take any parameters.</p>
 <h2>RETURN VALUE</h2>
<p>The <b>elf_errno</b> function returns an integer representing the most recent error code for the current thread. If no error has occurred, it returns 0. If an error occurred, the function returns a non-zero error code that corresponds to the specific error. Error codes can be passed to <b>elf_errmsg</b> in order to create a string describing the error.</p>
 <h2>SEE ALSO</h2>
<p><b>elf_errmsg</b>(3)</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;elfutils-devel@sourceware.org&gt; or https://sourceware.org/bugzilla/.</p>
