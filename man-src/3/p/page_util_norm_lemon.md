---
title: "page_util_norm_lemon(3)"
name: "page_util_norm_lemon"
section: "3"
letter: "p"
url: "/docs/linux/man/3-page_util_norm_lemon/"
description: "page_util_norm_lemon – page AST normalization, LEMON"
---

<p>page_util_norm_lemon – page AST normalization, LEMON</p> <h2>SYNOPSIS</h2>
<p>package require page::util::norm_lemon ?0.2?</p><p>package require snit</p><p>::page::util::norm::lemon tree</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a single utility command which takes an AST for a lemon grammar and normalizes it in various ways. The result is called a <i>Normalized Lemon Grammar Tree</i>.</p>
<p><i>Note</i> that this package can only be used from within a plugin managed by the package <b>page::pluginmgr</b>.</p> <h2>API</h2>
<dl> 
<dt><b>::page::util::norm::lemon</b> <i>tree</i></dt> 
<dd>This command assumes the <i>tree</i> object contains for a lemon grammar. It normalizes this tree in place. The result is called a <i>Normalized Lemon Grammar Tree</i>. <p>The exact operations performed are left undocumented for the moment.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>page</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>KEYWORDS</h2>
<p>graph walking, lemon, normalization, page, parser generator, text processing, tree walking</p> <h2>CATEGORY</h2>
<p>Page Parser Generator</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2007 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
