---
title: "tickit_windowctl_lookupl(3)"
name: "tickit_windowctl_lookupl"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit_windowctl_lookupl/"
description: "tickit_windowctl_name – return the name of a window control"
---

<p>tickit_windowctl_name – return the name of a window control</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tickit.h&gt;
const char * tickit_windowctl_name(TickitWindowCtl ctl);
TickitWindowCtl tickit_windowctl_lookup(const char * name);
TickitType tickit_windowctl_type(TickitWindowCtl ctl);</code></pre><p>Link with -ltickit.</p><h2>DESCRIPTION</h2>
<p><b>tickit_windowctl_name</b>() returns the name of the given window control. These names are the lowercase strings given in <b>tickit_window</b>(7).</p>
<p><b>tickit_windowctl_lookup</b>() returns the control constant for a given name. If the name is not recognised then -1 is returned.</p>
<p><b>tickit_windowctl_type</b>() returns the type of the given window control, as one of the following constants: <br/>
</p>
<dl> 
<dt><b>TICKIT_TYPE_BOOL</b></dt> 
<dd>The value is an integer representing a simple boolean choice, where any nonzero value is true. Use <b>tickit_window_setctl_int</b>(3) and <b>tickit_window_getctl_int</b>(3).</dd> 
<dt><b>TICKIT_TYPE_INT</b></dt> 
<dd>The value is an integer representing a quantity, or a value in some particular enumeration. Use <b>tickit_window_setctl_int</b>(3) and <b>tickit_window_getctl_int</b>(3).</dd>
</dl>
<p>For unrecognised control types, the function returns 0.</p> <h2>RETURN VALUE</h2>
<p><b>tickit_windowctl_name</b>() returns a constant string pointer. <b>tickit_windowctl_lookup</b>() returns an control constant or -1. <b>tickit_windowctl_type</b>() returns a control type constant or 0.</p> <h2>SEE ALSO</h2>
<p><b>tickit_window</b>(7), <b>tickit</b>(7)</p>
