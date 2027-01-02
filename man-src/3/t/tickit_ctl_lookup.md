---
title: "tickit_ctl_lookup(3)"
name: "tickit_ctl_lookup"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_ctl_lookup/"
description: "tickit_ctl_name – return the name of a toplevel instance control"
---

<p>tickit_ctl_name – return the name of a toplevel instance control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char * tickit_ctl_name(TickitCtl ctl);
TickitCtl tickit_ctl_lookup(const char * name);
TickitType tickit_ctl_type(TickitCtl ctl);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_ctl_name</b>() returns the name of the given toplevel instance control. These names are the lowercase strings given in <b>tickit</b>(7).</p>
<p><b>tickit_ctl_lookup</b>() returns the control constant for a given name. If the name is not recognised then -1 is returned.</p>
<p><b>tickit_ctl_type</b>() returns the type of the given instance control, as one of the following constants: <br/>
</p>
<dl> 
<dt><b>TICKIT_TYPE_BOOL</b></dt> 
<dd>The value is an integer representing a simple boolean choice, where any nonzero value is true. Use <b>tickit_setctl_int</b>(3) and <b>tickit_getctl_int</b>(3).</dd> 
<dt><b>TICKIT_TYPE_INT</b></dt> 
<dd>The value is an integer representing a quantity, or a value in some particular enumeration. Use <b>tickit_setctl_int</b>(3) and <b>tickit_getctl_int</b>(3).</dd>
</dl>
<p>For unrecognised control types, the function returns 0.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_ctl_name</b>() returns a constant string pointer. <b>tickit_ctl_lookup</b>() returns an control constant or -1. <b>tickit_ctl_type</b>() returns a control type constant or 0.</p> <h2>SEE ALSO</h2>
<p><b>tickit</b>(7)</p>
