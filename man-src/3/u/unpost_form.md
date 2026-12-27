---
title: "unpost_form(3)"
name: "unpost_form"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unpost_form/"
description: "post_form, unpost_form – write or erase forms from associated subwindows"
---

<p><b>post_form</b>, <b>unpost_form</b> - write or erase forms from associated subwindows</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int post_form(FORM *form);
int unpost_form(FORM *form);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>post_form</b> displays a form to its associated subwindow. To trigger physical display of the subwindow, use <b>refresh</b>(3NCURSES) or some equivalent <b>curses</b> routine (the implicit <b>doupdate</b> triggered by an <b>curses</b> input request will do).</p>
<p>The function <b>unpost_form</b> erases form from its associated subwindow.</p> <h2>RETURN VALUE</h2>
<p>These routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_BAD_STATE</b></dt> 
<dd>Routine was called from an initialization or termination function.</dd> 
<dt><b>E_NOT_POSTED</b></dt> 
<dd>The form has not been posted.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the form.</dd> 
<dt><b>E_NO_ROOM</b></dt> 
<dd>Form is too large for its window.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The form has already been posted.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>form</b>(3FORM)</p>
