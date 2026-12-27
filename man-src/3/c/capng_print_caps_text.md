---
title: "capng_print_caps_text(3)"
name: "capng_print_caps_text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-capng_print_caps_text/"
description: "capng_print_caps_text – print names of values for capabilities set"
---

<p>capng_print_caps_text – print names of values for capabilities set</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cap-ng.h&gt;
char *capng_print_caps_text(capng_print_t where, capng_type_t which);</code></pre><h2>DESCRIPTION</h2>
<p>capng_print_caps_text will create a text string representation of the internal capability set specified. The representation can be sent to either stdout or a buffer by passing CAPNG_PRINT_STDOUT or CAPNG_PRINT_BUFFER respectively for the where parameter. If the option was for a buffer, this function will malloc a buffer that the caller must free.</p>
<p>The legal values for the which parameter is CAPNG_EFFECTIVE, CAPNG_PERMITTED, CAPNG_INHERITABLE, CAPNG_BOUNDING_SET, or CAPNG_AMBIENT.</p>
 <h2>RETURN VALUE</h2>
<p>If CAPNG_PRINT_BUFFER was selected for where, this will be the text buffer and NULL on failure. Don't forget to free it. If CAPNG_PRINT_STDOUT was selected then this value will be NULL no matter what.</p>
 <h2>SEE ALSO</h2>
<p><b>capng_print_caps_numeric</b>(3), <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
