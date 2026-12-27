---
title: "dynamic_field_info(3)"
name: "dynamic_field_info"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dynamic_field_info/"
description: "dynamic_field_info, field_info – retrieve field characteristics"
---

<p><b>dynamic_field_info</b>, <b>field_info</b> - retrieve field characteristics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int field_info(const FIELD *field,
               int *rows, int *cols,
               int *frow, int *fcol,
               int *nrow, int *nbuf);
int dynamic_field_info(const FIELD *field,
                       int *rows, int *cols, int *max);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>field_info</b> returns the sizes and other attributes passed in to the field at its creation time. The attributes are: height, width, row of upper-left corner, column of upper-left corner, number off-screen rows, and number of working buffers.</p>
<p>The function <b>dynamic_field_info</b> returns the actual size of the field, and its maximum possible size. If the field has no size limit, the location addressed by the third argument will be set to 0. A field can be made dynamic by turning off the <b>O_STATIC</b> option with <b>field_opts_off</b>.</p> <h2>RETURN VALUE</h2>
<p>These routines return one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_SYSTEM_ERROR</b></dt> 
<dd>System error occurred (see <b><a href="/docs/linux/man/3-errno/">errno</a></b>(3)).</dd> 
<dt><b>E_BAD_ARGUMENT</b></dt> 
<dd>Routine detected an incorrect or out-of-range argument.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p>
<p>A null (zero pointer) is accepted for any of the return values, to ignore that value. Not all implementations allow this, e.g., Solaris 2.7 does not.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
