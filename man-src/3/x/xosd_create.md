---
title: "xosd_create(3)"
name: "xosd_create"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_create/"
description: "xosd_create – Create a new XOSD object"
---

<p>xosd_create – Create a new XOSD object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
xosd *xosd_create (int number_lines);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_init</b> creates a new xosd window that can be used to display textual or numerical data on a X11 display in a unmanaged, shaped window that appears to be transparent. It provides a similar effect to the on-screen display of many televisions and video recorders.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>number_lines</i></dt> 
<dd>The maximum number of lines of text that the window can display. This value cannot be changed.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success a pointer to a new <i>xosd</i> object is returned, otherwise <i>NULL</i> is returned.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>DISPLAY</b></dt> 
<dd>The environment variable that determines which X11 display the XOSD window appears.  </dd> 
<dt><i>char *xosd_error</i></dt> 
<dd>A string to a text string describing the error.  </dd>
</dl> <h2>HISTORY</h2>
<p>The <b>xosd_create</b> function first appeared in version 2.0 of the XOSD library, replacing the now depricated <b>xosd_init</b> function.</p>
 <h2>AUTHORS</h2>
<p>The XOSD library was originally written by André Renaud, and is currenly maintained by Tim Wright. This document was written by Michael JasonSmith.</p>
 <h2>BUGS</h2>
<p>There are no known bugs with <b>xosd_create</b>. Bug reports can be sent to &lt;xosd@ignavus.net&gt;.</p>
 <h2>SEE ALSO</h2><p> <b>xosd_destroy</b>(3), <b>xosd_show</b>(3), <b>xosd_set_pos</b>(3), <b>xosd_set_align</b>(3), <b>xosd_set_shadow_offset</b>(3), <b>xosd_set_offset</b>(3), <b>xosd_set_timeout</b>(3), <b>xosd_set_colour</b>(3), <b>xosd_set_font</b>(3), <b>xosd_show</b>(3), <b>xosd_scroll</b>(3).</p>
