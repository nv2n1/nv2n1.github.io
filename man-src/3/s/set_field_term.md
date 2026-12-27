---
title: "set_field_term(3)"
name: "set_field_term"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_field_term/"
description: "form_hook – set hooks for automatic invocation by applications"
---

<p><b>form_hook</b> - set hooks for automatic invocation by applications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_init(FORM *form, Form_Hook func);
Form_Hook field_init(const FORM *form);
int set_field_term(FORM *form, Form_Hook func);
Form_Hook field_term(const FORM *form);
int set_form_init(FORM *form, Form_Hook func);
Form_Hook form_init(const FORM *form);
int set_form_term(FORM *form, Form_Hook func);
Form_Hook form_term(const FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>These functions make it possible to set hook functions to be called at various points in the automatic processing of input event codes by <b>form_driver</b>.</p> <h3>set_field_init</h3>
<p>sets a hook to be called at form-post time and each time the selected field changes (after the change).</p> <h3>field_init</h3>
<p>returns the current field init hook, if any (<i>NULL</i> if there is no such hook).</p> <h3>set_field_term</h3>
<p>sets a hook to be called at form-unpost time and each time the selected field changes (before the change).</p> <h3>field_term</h3>
<p>returns the current field term hook, if any (<i>NULL</i> if there is no such hook).</p> <h3>set_form_init</h3>
<p>sets a hook to be called at form-post time and just after a page change once it is posted.</p> <h3>form_init</h3>
<p>returns the current form init hook, if any (<i>NULL</i> if there is no such hook).</p> <h3>set_form_term</h3>
<p>sets a hook to be called at form-unpost time and just before a page change once it is posted.</p> <h3>form_term</h3>
<p>returns the current form term hook, if any (<i>NULL</i> if there is no such hook).</p> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error. Other routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
