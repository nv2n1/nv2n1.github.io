---
title: "set_new_page(3)"
name: "set_new_page"
section: "3"
letter: "s"
url: "/docs/linux/man/3-set_new_page/"
description: "set_new_page, new_page – form pagination functions"
---

<p><b>set_new_page</b>, <b>new_page</b> - form pagination functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;form.h&gt;
int set_new_page(FIELD *field, bool new_page_flag);
bool new_page(const FIELD *field);</code></pre><h2>DESCRIPTION</h2>
<p>The function <b>set_new_page</b> sets or resets a flag marking the given field as the beginning of a new page on its form.</p>
<p>The function <b>new_page</b> is a predicate which tests if a given field marks a page beginning on its form.</p> <h2>RETURN VALUE</h2>
<p>The function <b>new_page</b> returns <b>TRUE</b> or <b>FALSE</b>.</p>
<p>The function <b>set_new_page</b> returns one of the following:</p>
<dl> 
<dt><b>E_OK</b></dt> 
<dd>The routine succeeded.</dd> 
<dt><b>E_CONNECTED</b></dt> 
<dd>The given field is already connected to a form.</dd>
</dl> <h2>PORTABILITY</h2>
<p>These routines emulate the System V forms library. They were not supported on Version 7 or BSD versions.</p> <h2>AUTHORS</h2>
<p>Juergen Pfeifer. Manual pages and adaptation for new curses by Eric S. Raymond.</p> <h2>SEE ALSO</h2>
<p><b>ncurses</b>(3NCURSES) and related pages whose names begin “form_” for detailed descriptions of the entry points.</p>
