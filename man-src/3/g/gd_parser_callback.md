---
title: "gd_parser_callback(3)"
name: "gd_parser_callback"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd_parser_callback/"
description: "gd_parser_callback – set the syntax error callback handler for a Dirfile"
---

<p>gd_parser_callback – set the syntax error callback handler for a Dirfile</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdata.h&gt;
void gd_parser_callback(DIRFILE *dirfile, gd_parser_callback_t sehandler, void *extra);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gd_parser_callback</b>() function updates the syntax error callback function of the DIRFILE object <i>dirfile</i> to be <i>sehandler</i>, and the caller supplied extra pointer passed to the handler to be <i>extra</i>, discarding any syntax error handler and extra pointer which were previously registered for this DIRFILE. If <i>sehandler</i> is NULL, the existing handler will be removed and the default behaviour (abort on error) restored. See <b>gd_cbopen</b>(3) for a discussion on the requirements for the syntax handler.</p>
<p>Since parsing of an existing format specification occurs when the DIRFILE object is created, before this function can be called, this function is only useful to set or modify a callback function or its caller data before calling <b>gd_include</b>(3), which will invoke the callback function if syntax errors are found in the included fragment.</p>
<p>This function always succeeds, and has no return value.</p>
 <h2>HISTORY</h2>
<p>The <b>dirfile_parser_callback</b>() function appeared in GetData-0.5.0.</p>
<p>In GetData-0.7.0, this function was renamed to <b>gd_parser_callback</b>().</p>
 <h2>SEE ALSO</h2>
<p><b>gd_cbopen</b>(3), <b>gd_include</b>(3), <a href="/docs/linux/man/5-dirfile/">dirfile</a>(5)</p>
