---
title: "term_send(3)"
name: "term_send"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term_send/"
description: "term::send – General output to terminals"
---

<p>term::send – General output to terminals</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require term::send ?0.2?</p><p>::term::send::wrch chan str</p><p>::term::send::wr str</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides the most primitive commands for sending characters to a terminal. They are in essence convenient wrappers around the builtin command <b>puts</b>.</p>
<dl> 
<dt><b>::term::send::wrch</b> <i>chan</i> <i>str</i></dt> 
<dd>Send the text <i>str</i> to the channel specified by the handle <i>chan</i>. In contrast to the builtin command <b>puts</b> this command does not terminate the string with a line terminator. It also forces an flush of Tcl internal and OS buffers to ensure that the characters are processed immediately.</dd> 
<dt><b>::term::send::wr</b> <i>str</i></dt> 
<dd>This convenience command is like <b>::term::send::wrch</b>, except that the destination channel is fixed to <i>stdout</i>.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>term</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>character output, control, terminal</p> <h2>CATEGORY</h2>
<p>Terminal control</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2006 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
