---
title: "nlist(3)"
name: "nlist"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nlist/"
description: "nlist – retrieve symbol table name list from an executable file"
---

<p><code>nlist</code> – retrieve symbol table name list from an executable file</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nlist.h&gt;
    (See libbsd(7) for include usage.)
  
  int
  
  nlist(const
    char *filename, struct
    nlist *nl);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>nlist</code>() function retrieves name list entries from the symbol table of an executable file (see <a href="/docs/linux/man/5-elf/">elf</a>(5)). The argument <var>nl</var> is set to reference the beginning of the list. The list is preened of binary and invalid data; if an entry in the name list is valid, the <var>n_type</var> and <var>n_value</var> for the entry are copied into the list referenced by <var>nl</var>. No other data is copied. The last entry in the list is always <code>NULL</code>.</p> <h2>RETURN VALUES</h2>
<p>The number of invalid entries is returned if successful; otherwise, if the file <var>filename</var> does not exist or is not executable, or the nl pointer is <code>NULL</code>, the returned value is -1.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-elf/">elf</a>(5)</p> <h2>HISTORY</h2>
<p>A <code>nlist</code>() function appeared in Version 6 AT&amp;T UNIX.</p>
