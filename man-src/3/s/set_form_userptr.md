---
title: "set_form_userptr(3)"
name: "set_form_userptr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_form_userptr/"
description: "set_form_userptr, form_userptr – associate application data with a form item"
---

<p><b>set_form_userptr</b>, <b>form_userptr</b> - associate application data with a form item</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_form_userptr(FORM *form, void *userptr);
void* form_userptr(const FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>Every form and every form item has a field that can be used to hold application-specific data (that is, the form-driver code leaves it alone). These functions get and set the form user pointer field.</p> <h2>RETURN VALUE</h2>
<p>The function <b>form_userptr</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The function <b>set_form_userptr</b> returns <b>E_OK</b> (success).</p> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>The user pointer is a void pointer. We chose not to leave it as a char pointer for SVr4 compatibility.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
