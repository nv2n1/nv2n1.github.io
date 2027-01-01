---
title: "tool_dict_ensemble(3)"
name: "tool_dict_ensemble"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tool_dict_ensemble/"
description: "tool::dict_ensemble – Dictionary Tools"
---

<p>tool::dict_ensemble – Dictionary Tools</p> <h2>SYNOPSIS</h2>
<p>package require tool ?0.4.2?</p><p>object ensemble add field</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>dict_ensemble</b> command is a keyword added by <b>tool</b>. It defines a public variable (stored as a dict), and an access function to manipulated and access the values stored in that dict.</p>
<dl> 
<dt><i>object</i> <i>ensemble</i> <b>add</b> <i>field</i></dt> 
<dd>] <i>value</i> <i>value ...</i>] Adds elements to a list maintained with the <i>field</i> leaf of the dict maintained my this ensemble. Declares a variable <i>name</i> which will be initialized as an array, populated with <i>contents</i> for objects of this class, as well as any objects for classes which are descendents of this class.</dd>
</dl> <h2>AUTHORS</h2>
<p>Sean Woods</p> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>tool</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>TOOL, TclOO</p> <h2>CATEGORY</h2>
<p>Utility</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2015 Sean Woods &lt;yoda@etoyoc.com&gt;
</pre>
