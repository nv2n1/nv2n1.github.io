---
title: "set_form_sub(3)"
name: "set_form_sub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_form_sub/"
description: "form_win – make and break form window and subwindow associations"
---

<p><b>form_win</b> - make and break form window and subwindow associations</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_form_win(FORM *form, WINDOW *win);
WINDOW *form_win(const FORM *form);
int set_form_sub(FORM *form, WINDOW *sub);
WINDOW *form_sub(const FORM *form);
int scale_form(const FORM *form, int *rows, int *columns);</code></pre><h2>DESCRIPTION</h2>
<p>Every form has an associated pair of <b>curses</b> windows. The form window displays any title and border associated with the window; the form subwindow displays the items of the form that are currently available for selection.</p>
<p>The first four functions get and set those windows. It is not necessary to set either window; by default, the driver code uses <b>stdscr</b> for both.</p>
<p>In the <b>set_</b> functions, window argument of <i>NULL</i> is treated as though it were <b>stsdcr</b>. A form argument of <i>NULL</i> is treated as a request to change the system default form window or subwindow.</p>
<p>The function <b>scale_form</b> returns the minimum size required for the subwindow of <i>form</i>.</p> <h2>RETURN VALUE</h2>
<p>Routines that return pointers return <i>NULL</i> on error. Routines that return an integer return one of the following error codes:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_POSTED</b></dt> 
<dd>The form has already been posted.</dd> 
<dt><b>E_NOT_CONNECTED</b></dt> 
<dd>No items are connected to the form.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES), <b>curses_variables</b>(3NCURSES), <b>form</b>(3FORM)</p>
