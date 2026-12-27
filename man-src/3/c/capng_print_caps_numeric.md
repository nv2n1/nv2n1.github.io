---
title: "capng_print_caps_numeric(3)"
name: "capng_print_caps_numeric"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_print_caps_numeric/"
description: "capng_print_caps_numeric – print numeric values for capabilities set"
---

<p>capng_print_caps_numeric – print numeric values for capabilities set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
char *capng_print_caps_numeric(capng_print_t where, capng_select_t set);</code></pre><h2>DESCRIPTION</h2>
<p>capng_print_caps_numeric will create a numeric representation of the internal capabilities. The representation can be sent to either stdout or a buffer by passing CAPNG_PRINT_STDOUT or CAPNG_PRINT_BUFFER respectively for the where parameter. If the option was for a buffer, this function will malloc a buffer that the caller must free.</p>
<p>The set parameter controls what is included in the representation. The legal options are CAPNG_SELECT_CAPS for the traditional capabilities, CAPNG_SELECT_BOUNDS for the bounding set, CAPNG_SELECT_BOTH if printing both is desired, CAPNG_SELECT_AMBIENT if only printing the ambient capabilities, or CAPNG_SELECT_ALL if printing all is desired.</p>
 <h2>RETURN VALUE</h2>
<p>If CAPNG_PRINT_BUFFER was selected for where, this will be the text buffer and NULL on failure. Don't forget to free it. If CAPNG_PRINT_STDOUT was selected then this value will be NULL no matter what.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_print_caps_text</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
