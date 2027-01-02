---
title: "tickit_termctl_lookup(3)"
name: "tickit_termctl_lookup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_termctl_lookup/"
description: "tickit_termctl_name – return the name of a terminal control"
---

<p>tickit_termctl_name – return the name of a terminal control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char * tickit_termctl_name(TickitTermCtl ctl);
TickitTermCtl tickit_termctl_lookup(const char * name);
TickitType tickit_termctl_type(TickitTermCtl ctl);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_termctl_name</b>() returns the name of the given terminal control. These names are the lowercase strings given in <b>tickit_term</b>(7).</p>
<p><b>tickit_termctl_lookup</b>() returns the control constant for a given name. If the name is not recognised then -1 is returned.</p>
<p><b>tickit_termctl_type</b>() returns the type of the given terminal control, as one of the following constants: <br/>
</p>
<dl> 
<dt><b>TICKIT_TYPE_BOOL</b></dt> 
<dd>The value is an integer representing a simple boolean choice, where any nonzero value is true. Use <b>tickit_term_setctl_int</b>(3) and <b>tickit_term_getctl_int</b>(3).</dd> 
<dt><b>TICKIT_TYPE_INT</b></dt> 
<dd>The value is an integer representing a quantity, or a value in some particular enumeration. Use <b>tickit_term_setctl_int</b>(3) and <b>tickit_term_getctl_int</b>(3).</dd> 
<dt><b>TICKIT_TYPE_STR</b></dt> 
<dd>The value is a string. Use <b>tickit_term_setctl_str</b>(3).</dd>
</dl>
<p>For unrecognised control types, the function returns 0.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_termctl_name</b>() returns a constant string pointer. <b>tickit_termctl_lookup</b>() returns an control constant or -1. <b>tickit_termctl_type</b>() returns a control type constant or 0.</p> <h2>SEE ALSO</h2>
<p><b>tickit_term</b>(7), <b>tickit</b>(7)</p>
