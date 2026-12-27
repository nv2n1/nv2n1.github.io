---
title: "set_field_userptr(3)"
name: "set_field_userptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_field_userptr/"
description: "set_field_userptr, field_userptr – associate application data with a form field"
---

<p><b>set_field_userptr</b>, <b>field_userptr</b> - associate application data with a form field</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_userptr(FIELD *field, void *userptr);
void *field_userptr(const FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>Every form field has a field that can be used to hold application-specific data (that is, the form-driver code leaves it alone). These functions get and set that field.</p> <h2>RETURN VALUE</h2>
<p>The function <b>field_userptr</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The function <b>set_field_userptr</b> returns <b>E_OK</b> (success).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>The user pointer is a void pointer. We chose not to leave it as a char pointer for SVr4 compatibility.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
