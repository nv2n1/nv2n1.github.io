---
title: "free_form(3)"
name: "free_form"
section: "3"
letter: "f"
url: "/docs/linux/man/3-free_form/"
description: "new_form, free_form – create and destroy forms"
---

<p><b>new_form</b>, <b>free_form</b> - create and destroy forms</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
FORM *new_form(FIELD **fields);
int free_form(FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>new_form</b> creates a new form connected to a specified field pointer array (which must be <i>NULL</i>-terminated).</p>
<p>The function <b>free_form</b> disconnects <i>form</i> from its field array and frees the storage allocated for the form.</p> <h2>RETURN VALUE</h2>
<p>The function <b>new_form</b> returns <i>NULL</i> on error. It sets <b>errno</b> according to the function's success:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>The field is already connected to a form.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred, e.g., malloc failure.</dd>
</dl>
<p>The function <b>free_form</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The form has already been posted.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
