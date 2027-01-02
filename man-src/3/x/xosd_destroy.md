---
title: "xosd_destroy(3)"
name: "xosd_destroy"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_destroy/"
description: "xosd_destroy – Destroy an XOSD object"
---

<p>xosd_destroy – Destroy an XOSD object</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_destroy (xosd *osd);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_destroy</b> destroys an XOSD object freeing up any memory used. The <i>osd</i> object must have been created by <b>xosd_create</b>(3xosd).</p>
<p><b>xosd_destroy</b> is not intended to be used on its own, but functions as a helper within the display_info tool.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The object to destroy.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success 1 is returned, otherwise 0 is returned and <i>xosd_error</i> is set to indicate the reason for the error.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>char *xosd_error</i></dt> 
<dd>A string to a text string describing the error, if one occurred.  </dd>
</dl> <h2>HISTORY</h2>
<p>The <b>xosd_destroy</b> function first appeared in version 2.0 of the XOSD library, replacing the now depricated <b>xosd_uninit</b> function.</p>
 <h2>AUTHORS</h2>
<p>The XOSD library was originally written by Andr� Renaud, and is currenly maintained by Tim Wright. This document was written by Michael JasonSmith.</p>
 <h2>BUGS</h2>
<p>There are no known bugs with <b>xosd_destroy</b>. Bug reports can be sent to &lt;xosd@ignavus.net&gt;.</p>
 <h2>SEE ALSO</h2><p> <b>xosd_create</b>(3).</p>
