---
title: "econf_errLocation(3)"
name: "econf_errlocation"
section: "3"
letter: "e"
url: "/docs/linux/man/3-econf_errlocation/"
description: "econf_errLocation – retrieve the location of the last error"
---

<p>econf_errLocation – retrieve the location of the last error</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libeconf.h&gt;
void econf_errLocation(char **filename, uint64_t *line_nr);</code></pre><h2>DESCRIPTION</h2>
<p><b>econf_errLocation</b> retrieves the file path and line number where the last libeconf error occurred. This information is stored in thread-local storage and is updated whenever a libeconf function encounters a parsing or processing error.</p>

<p>The <i>filename</i> argument is a pointer to a string pointer. On return, <b>econf_errLocation</b> sets this pointer to a newly allocated string containing the absolute path of the file where the error occurred. The caller is responsible for freeing this memory using <b><a href="/docs/linux/man/3-free/">free</a></b>(3).</p>

<p>The <i>line_nr</i> argument is a pointer to a 64-bit unsigned integer. On return, it is set to the line number within the file where the error was detected.</p>
 <h2>RETURN VALUE</h2>
<p>This function does not return a value.</p>
 <h2>NOTES</h2>
<p>If no error has occurred, or if the error location is not available, <i>*filename</i> may be set to <b>NULL</b> and <i>*line_nr</i> to 0. Always check if <i>*filename</i> is not <b>NULL</b> before attempting to use or free it.</p>
 <h2>SEE ALSO</h2>
<p><b>econf_errString</b>(3), <b>libeconf</b>(3)</p>
