---
title: "pos_form_cursor(3)"
name: "pos_form_cursor"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pos_form_cursor/"
description: "pos_form_cursor – position a form window cursor"
---

<p><b>pos_form_cursor</b> - position a form window cursor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int pos_form_cursor(FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>pos_form_cursor</b> restores the cursor to the position required for the forms driver to continue processing requests. This is useful after <b>curses</b> routines have been called to do screen-painting in response to a form operation.</p> <h2>RETURN VALUE</h2>
<p>This routine returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The form has not been posted.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
