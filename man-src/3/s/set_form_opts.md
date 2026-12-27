---
title: "set_form_opts(3)"
name: "set_form_opts"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_form_opts/"
description: "set_form_opts, form_opts_on, form_opts_off, form_opts – set and get form options"
---

<p><b>set_form_opts</b>, <b>form_opts_on</b>, <b>form_opts_off</b>, <b>form_opts</b> - set and get form options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_form_opts(FORM *form, Field_Options opts);
Field_Options form_opts(const FORM *form);
int form_opts_on(FORM *form, Field_Options opts);
int form_opts_off(FORM *form, Field_Options opts);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_form_opts</b> sets all the given form's option bits (form option bits may be logically “or”-ed together).</p>
<p>The function <b>form_opts_on</b> turns on the given option bits, and leaves others alone.</p>
<p>The function <b>form_opts_off</b> turns off the given option bits, and leaves others alone.</p>
<p>The function <b>form_opts</b> returns the form's current option bits.</p>
<p>The following options are defined (all are on by default):</p>
<dl> 
<dt>O_NL_OVERLOAD</dt> 
<dd>Overload the <b>REQ_NEW_LINE</b> forms driver request so that calling it at the end of a field goes to the next field.</dd> 
<dt>O_BS_OVERLOAD</dt> 
<dd>Overload the <b>REQ_DEL_PREV</b> forms driver request so that calling it at the beginning of a field goes to the previous field.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>Except for <b>form_opts</b>, each routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
