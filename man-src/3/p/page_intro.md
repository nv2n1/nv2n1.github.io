---
title: "page_intro(3)"
name: "page_intro"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_intro/"
description: "page_intro – page introduction"
---

<p>page_intro – page introduction</p> <h2>DESCRIPTION</h2>
<p><i>page</i> (short for <i>parser generator</i>) stands for a set of related packages which help in the construction of parser generators, and other utilities doing text processing.</p>
<p>They are mainly geared towards supporting the Tcllib application <b>page</b>, with the package <b>page::pluginmgr</b> in a central role as the plugin management for the application. The other packages are performing low-level text processing and utility tasks geared towards parser generation and mainly accessed by <b>page</b> through plugins.</p>
<p>The packages implementing the plugins are not documented as regular packages, as they cannot be loaded into a general interpreter, like tclsh, without extensive preparation of the interpreter. Preparation which is done for them by the plugin manager.</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>page, parser generator, text processing</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
