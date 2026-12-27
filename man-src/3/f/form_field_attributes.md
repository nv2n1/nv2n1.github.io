---
title: "form_field_attributes(3)"
name: "form_field_attributes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-form_field_attributes/"
description: "form_field_attributes – color and attribute control for form fields"
---

<p><b>form_field_attributes</b> - color and attribute control for form fields</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_field_fore(FIELD *field, chtype attr);
chtype field_fore(const FIELD *field);
int set_field_back(FIELD *field, chtype attr);
chtype field_back(const FIELD *field);
int set_field_pad(FIELD *field, int pad);
int field_pad(const FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_field_fore</b> sets the foreground attribute of <i>field</i>. This is the highlight used to display the field contents. The function <b>field_fore</b> returns the foreground attribute. The default is <b>A_STANDOUT</b>.</p>
<p>The function <b>set_field_back</b> sets the background attribute of <i>form</i>. This is the highlight used to display the extent fields in the form. The function <b>field_back</b> returns the background attribute. The default is <b>A_NORMAL</b>.</p>
<p>The function <b>set_field_pad</b> sets the character used to fill the field. The function <b>field_pad</b> returns the given form's pad character. The default is a blank.</p> <h2>RETURN VALUE</h2>
<p>These routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
