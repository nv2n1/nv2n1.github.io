---
title: "xosd_set_bar_length(3)"
name: "xosd_set_bar_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_set_bar_length/"
description: "xosd_set_bar_length – Change the length of the percentage bar or slider"
---

<p>xosd_set_bar_length – Change the length of the percentage bar or slider</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_set_bar_length (xosd *osd, int displayPercentage);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_set_bar_length</b> changes the percentage of the display used by a slider or percentage bar. Normally the XOSD choses a sensible length for the bar, but you may wish to change the default behavior if there are only a small number of possible values to be displayed.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The XOSD window to alter.  </dd> 
<dt><i>displayPercentage</i></dt> 
<dd>The percentage of the display to be used up by the slider or percentage bar, as an interger between 0 and 100. Setting <i>displayPercentage</i> to -1 reverts to the default behaviour.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, a zero is returned. On error, -1 is returned and <i>xosd_error</i> is set to indicate the reason for the error.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>char *xosd_error</i></dt> 
<dd>A string describing the error, if one occurred.  </dd>
</dl> <h2>BUGS</h2>
<p>There are no known bugs with <b>xosd_set_bar_length</b>. Bug reports can be sent to &lt;xosd@ignavus.net&gt;.</p>
 <h2>AUTHORS</h2>
<p>The XOSD library was originally written by André Renaud, and is currently maintained by Tim Wright. This document was written by Michael JasonSmith.</p>
 <h2>SEE ALSO</h2><p> <b>xosd_create</b>(3), <b>xosd_display</b>(3).</p>
