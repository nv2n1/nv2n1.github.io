---
title: "unfocus_current_field(3)"
name: "unfocus_current_field"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unfocus_current_field/"
description: "form_page – set and get form page number"
---

<p><b>form_page</b> - set and get form page number</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_current_field(FORM *form, FIELD *field);
FIELD *current_field(const FORM *form);
int unfocus_current_field(FORM *form);
int set_form_page(FORM *form, int n);
int form_page(const FORM *form);
int field_index(const FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_current_field</b> sets the current field of the given form; <b>current_field</b> returns the current field of the given form.</p>
<p>The function <b>unfocus_current_field</b> removes the focus from the current field of the form. In such state, inquiries via <b>current_field</b> shall return a <i>NULL</i> pointer.</p>
<p>The function <b>set_form_page</b> sets the form's page number (goes to page <i>n</i> of the form).</p>
<p>The function <b>form_page</b> returns the form's current page number.</p>
<p>The function <b>field_index</b> returns the index of the field in the field array of the form it is connected to. It returns <b>ERR</b> if the argument is the null pointer or the field is not connected.</p> <h2>RETURN VALUE</h2>
<p>Except for <b>form_page</b>, each routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_INVALID_FIELD</b></dt> 
<dd>Contents of a field are not valid.</dd> 
<dt><b>E_REQUEST_DENIED</b></dt> 
<dd>The form driver could not process the request.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>The <b>unfocus_current_field</b> function is an <i>ncurses</i> extension.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
