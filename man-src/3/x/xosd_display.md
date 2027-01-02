---
title: "xosd_display(3)"
name: "xosd_display"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xosd_display/"
description: "xosd_display – Display data to an XOSD window"
---

<p>xosd_display – Display data to an XOSD window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xosd.h&gt;
int xosd_display (xosd *osd, int line, xosd_command command, ...);</code></pre><h2>DESCRIPTION</h2>
<p><b>xosd_display</b> displays either a string, a percentage bar (like a progress bar) or a slider on an X display. The data is displayed in a borderless shaped-window, so it appears to float on top of the other windows, like the on-screen displays found in many televisions. Users cannot interact with the display in any way.</p>

<p>The data is displayed until the timeout limit, set by calling <b>xosd_set_timeout</b>(3), is reached, but <b>xosd_display</b> returns immediately. If blocking is required <b>xosd_wait_until_no_display</b>(3) should be called after <b>xosd_display</b>. A window that is displaying data can be hidden by calling <b>xosd_hide</b>(3).</p>

<p>The type of data displayed is determined by the <i>command</i> argument. There are two types of data that can be displayed: text or integers.</p>
 <h3>Displaying Textual Data</h3>
<p>Text is normally displayed by passing <b>XOSD_string</b> as the argument to <i>command</i>, followed by a string in UTF-8 format. If formatted text is desired, pass <b>XOSD_printf</b> as the argument to <i>command</i>, followed by string that has the same format as <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3), and as many additional arguments as is required by the format string.</p>
 <h3>Displaying Integer Values</h3>
<p>Integer values (which must be within the range 0 to 100) can be displayed in two ways: a percentage-bar or a slider. A percentage bar looks like a volume display on a TV, and is created by passing <b>XOSD_percentage</b> as the argument to <i>command</i>. A slider (see the XOSD plug-in for <b><a href="/docs/linux/man/1-xmms/">xmms</a></b>(1) for an example) is created by passing <b>XOSD_slider</b> as the argument to <i>command</i>. An <b>int</b> between 0 and 100 is expected as the final argument when either <b>XOSD_percentage</b> or <b>XOSD_slider</b> is passed as the argument to <i>command</i>.</p>
 <h2>ARGUMENTS</h2>
<dl> 
<dt><i>osd</i></dt> 
<dd>The XOSD window to use as the display.  </dd> 
<dt><i>line</i></dt> 
<dd>The line of the display to change. The value of <i>line</i> must be less than <i>number_lines</i>, set in the call to <b>xosd_create</b>(3).  </dd> 
<dt><i>command</i></dt> 
<dd>One of <b>XOSD_percentage</b>, <b>XOSD_slider</b> or <b>XOSD_string</b>. If the value of <i>command</i> is <b>XOSD_string</b>, then the next argument should be a string in UTF-8 format. If <b>XOSD_percentage</b> or <b>XOSD_slider</b> is given then an <b>int</b> between 1 and 100 is expected as the next argument.  </dd>
</dl> <h2>RETURN VALUE</h2>
<p>If the <i>command</i> is either <b>XOSD_percentage</b> or <b>XOSD_slider</b> then the integer value of the bar or slider is returned (between 1 and 100). For <b>XOSD_string</b> and <b>XOSD_printf</b> the number of characters written to the display is returned.</p>

<p>On error -1 is returned and <i>xosd_error</i> is set to indicate the reason for the error.</p>
 <h2>ENVIRONMENT</h2>
<dl> 
<dt><i>char *xosd_error</i></dt> 
<dd>A string describing the error, if one occurred.  </dd> 
<dt><b>enum xosd_command</b></dt> 
<dd>The type of information that can be displayed, defined as an enumerated type. There are four values defined: <b>XOSD_percentage</b>, <b>XOSD_string</b>, <b>XOSD_printf</b>, and <b>XOSD_slider</b>.  </dd>
</dl> <h2>AUTHORS</h2>
<p>The XOSD library was originally written by André Renaud, and is currently maintained by Tim Wright. This document was written by Michael JasonSmith.</p>
 <h2>BUGS</h2>
<p>There are no known bugs with <b>xosd_display</b>. Bug reports can be sent to &lt;xosd@ignavus.net&gt;.</p>
 <h2>SEE ALSO</h2><p> <b>xosd_create</b>(3), <b>xosd_set_timeout</b>(3), <b>xosd_wait_until_no_display</b>(3), <b>xosd_hide</b>(3), <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3).</p>
