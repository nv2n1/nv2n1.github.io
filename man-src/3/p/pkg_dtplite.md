---
title: "pkg_dtplite(3)"
name: "pkg_dtplite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pkg_dtplite/"
description: "pkg_dtplite – Lightweight DocTools Markup Processor"
---

<p>pkg_dtplite – Lightweight DocTools Markup Processor</p> <h2>SYNOPSIS</h2>
<p>package require dtplite ?1.3.2?</p><p>dtplite::print-via cmd</p><p>dtplite::do arguments</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package provided by this document, <b>dtplite</b>, is the foundation for the <b>dtplite</b> application. It is a light wrapper around the various <b>doctools</b> packages.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>dtplite::print-via</b> <i>cmd</i></dt> 
<dd>Redirect print operations of the package to the specified <i>cmd</i>. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>dtplite::do</b> <i>arguments</i></dt> 
<dd>The main command it takes a <i>single list</i> of <i>arguments</i>, processes them, and performs the specified action. <p>The result of the command is the empty string.</p> <p>The details of the syntax inside of the <i>arguments</i> list are explained in section <i>COMMAND LINE</i> of the documentation for the <b>dtplite</b> application.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>doctools</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>docidx introduction, doctoc introduction, doctools introduction</p> <h2>KEYWORDS</h2>
<p>HTML, TMML, conversion, docidx, doctoc, doctools, manpage, markup, nroff</p> <h2>CATEGORY</h2>
<p>Documentation tools</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004-2013 Andreas Kupries &lt;andreas_kupries@users.sourceforge.net&gt;
</pre>
