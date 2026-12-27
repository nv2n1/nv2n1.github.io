---
title: "form_request_by_name(3)"
name: "form_request_by_name"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_request_by_name/"
description: "form_request_by_name, form_request_name – handle printable form request names"
---

<p><b>form_request_by_name</b>, <b>form_request_name</b> - handle printable form request names</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
const char *form_request_name(int request);
int form_request_by_name(const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>form_request_name</b> returns the printable name of a form request code. The function <b>form_request_by_name</b> searches in the name-table for a request with the given name and returns its request code. Otherwise E_NO_MATCH is returned.</p> <h2>RETURN VALUE</h2>
<p><b>form_request_name</b> returns <i>NULL</i> on error and sets <b>errno</b> to <b>E_BAD_ARGUMENT</b>.</p>
<p><b>form_request_by_name</b> returns <b>E_NO_MATCH</b> on error. It does not set <b>errno</b>.</p> <h2>PORTABILITY</h2>
<p>These routines are specific to <i>ncurses</i>. They were not supported on Version 7, BSD or System V implementations. It is recommended that any code depending on them be conditioned using NCURSES_VERSION.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
