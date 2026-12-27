---
title: "set_form_fields(3)"
name: "set_form_fields"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_form_fields/"
description: "form_field – make and break connections between fields and forms"
---

<p><b>form_field</b> - make and break connections between fields and forms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_form_fields(FORM *form, FIELD **fields);
FIELD **form_fields(const FORM *form);
int field_count(const FORM *form);
int move_field(FIELD *field, int frow, int fcol);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_form_fields</b> changes the field pointer array of the given <i>form</i>. The array must be terminated by a <i>NULL</i>.</p>
<p>The function <b>form_fields</b> returns the field array of the given form.</p>
<p>The function <b>field_count</b> returns the count of fields in <i>form</i>.</p>
<p>The function <b>move_field</b> moves the given field (which must be disconnected) to a specified location on the screen.</p> <h2>RETURN VALUE</h2>
<p>The function <b>form_fields</b> returns a pointer (which may be <i>NULL</i>). It does not set <b>errno</b>.</p>
<p>The function <b>field_count</b> returns <b>ERR</b> if the <i>form</i> parameter is <i>NULL</i>.</p>
<p>The functions <b>set_form_fields</b> and <b>move_field</b> return one of the following codes on error:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>The field is already connected to a form.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The form is already posted.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>The SVr4 forms library documentation specifies the <b>field_count</b> error value as -1 (which is the value of <b>ERR</b>).</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
