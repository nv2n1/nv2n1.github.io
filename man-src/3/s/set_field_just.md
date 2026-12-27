---
title: "set_field_just(3)"
name: "set_field_just"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_field_just/"
description: "set_field_just, field_just – retrieve field characteristics"
---

<p><b>set_field_just</b>, <b>field_just</b> - retrieve field characteristics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_just(FIELD *field, int justification);
int field_just(const FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_field_just</b> sets the justification attribute of a field; <b>field_just</b> returns a field's justification attribute. The attribute may be one of NO_JUSTIFICATION, JUSTIFY_RIGHT, JUSTIFY_LEFT, or JUSTIFY_CENTER.</p> <h2>RETURN VALUE</h2>
<p>The function <b>field_just</b> returns one of: NO_JUSTIFICATION, JUSTIFY_RIGHT, JUSTIFY_LEFT, or JUSTIFY_CENTER.</p>
<p>The function <b>set_field_just</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
