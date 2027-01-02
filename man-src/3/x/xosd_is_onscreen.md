---
title: "xosd_is_onscreen(3)"
name: "xosd_is_onscreen"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_is_onscreen/"
description: "xosd_is_onscreen – Returns wether the XOSD window is shown"
---

<p>xosd_is_onscreen – Returns wether the XOSD window is shown</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
xosd *xosd_is_onscreen (xosd *osd);</code></pre><h2>DESCRIPTION</h2>
<p><b>osd_is_onscreen</b> determines weather a XOSD window, is currently being shown (is mapped to the X display). Because XOSD displays data asynchronously (see <b>xosd_display</b>(3) for details) it can be difficult to know if data is being displayed, <b>xosd_is_onscreen</b> solves this problem.</p>

<p>Call <b>xosd_show</b>(3) or <b>xosd_hide</b>(3) to alter the visibility of the XOSD window.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The XOSD window to query.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>A 1 is returned if the window is onscreen (mapped), or 0 if it is hidden (unmapped). On error, -1 is returned and <i>xosd_error</i> is set to indicate the reason for the error.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>char *xosd_error</i></dt> 
<dd>A string to a text string describing the error, if one occurred.  </dd>
</dl> <h2>HISTORY</h2>
<p>The <b>xosd_is_onscreen</b> function first appeared in version 2.1 of the XOSD library.</p>
 <h2>AUTHORS</h2>
<p>The XOSD library was originally written by André Renaud and is currenly maintained by Tim Wright, who also wrote the <b>xosd_is_onscreen</b> function. Michael JasonSmith thinks he wrote this document, but is not sure; drop Micahel an email (&lt;mike@ldots.org&gt;) if you think he didn't write this document.</p>
 <h2>BUGS</h2>
<p>There are no known bugs with <b>xosd_is_onscreen</b>. Bug reports can be sent to &lt;xosd@ignavus.net&gt;.</p>
 <h2>SEE ALSO</h2><p> <b>xosd_display</b>(3), <b>xosd_show</b>(3), <b>xosd_hide</b>(3).</p>
