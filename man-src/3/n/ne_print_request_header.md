---
title: "ne_print_request_header(3)"
name: "ne_print_request_header"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_print_request_header/"
description: "ne_add_request_header, ne_print_request_header – add headers to a request"
---

<p>ne_add_request_header, ne_print_request_header – add headers to a request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
void ne_add_request_header(ne_request *request, const char *name, const char *value);
void ne_print_request_header(ne_request *request, const char *name, const char *format, ...);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <b>ne_add_request_header</b> and <b>ne_print_request_header</b> can be used to add headers to a request, before it is sent.</p>
<p><b>ne_add_request_header</b> simply adds a header of given <i>name</i>, with given <i>value</i>.</p>
<p><b>ne_print_request_header</b> adds a header of given <i>name</i>, taking the value from the <b>printf</b>-like <i>format</i> string parameter and subsequent variable-length argument list.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
