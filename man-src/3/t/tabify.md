---
title: "tabify(3)"
name: "tabify"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tabify/"
description: "textutil::tabify – Procedures to (un)tabify strings"
---

<p>textutil::tabify – Procedures to (un)tabify strings</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::tabify ?0.8?</p><p>::textutil::tabify::tabify string ?num?</p><p>::textutil::tabify::tabify2 string ?num?</p><p>::textutil::tabify::untabify string ?num?</p><p>::textutil::tabify::untabify2 string ?num?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>textutil::tabify</b> provides commands that convert between tabulation and ordinary whitespace in strings.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::textutil::tabify::tabify</b> <i>string</i> ?<i>num</i>?</dt> 
<dd>Tabify the <i>string</i> by replacing any substring of <i>num</i> space chars by a tabulation and return the result as a new string. <i>num</i> defaults to 8.</dd> 
<dt><b>::textutil::tabify::tabify2</b> <i>string</i> ?<i>num</i>?</dt> 
<dd>Similar to <b>::textutil::tabify</b> this command tabifies the <i>string</i> and returns the result as a new string. A different algorithm is used however. Instead of replacing any substring of <i>num</i> spaces this command works more like an editor. <i>num</i> defaults to 8. <p>Each line of the text in <i>string</i> is treated as if there are tabstops every <i>num</i> columns. Only sequences of space characters containing more than one space character and found immediately before a tabstop are replaced with tabs.</p> </dd> 
<dt><b>::textutil::tabify::untabify</b> <i>string</i> ?<i>num</i>?</dt> 
<dd>Untabify the <i>string</i> by replacing any tabulation char by a substring of <i>num</i> space chars and return the result as a new string. <i>num</i> defaults to 8.</dd> 
<dt><b>::textutil::tabify::untabify2</b> <i>string</i> ?<i>num</i>?</dt> 
<dd>Untabify the <i>string</i> by replacing any tabulation char by a substring of at most <i>num</i> space chars and return the result as a new string. Unlike <b>textutil::tabify::untabify</b> each tab is not replaced by a fixed number of space characters. The command overlays each line in the <i>string</i> with tabstops every <i>num</i> columns instead and replaces tabs with just enough space characters to reach the next tabstop. This is the complement of the actions taken by <b>::textutil::tabify::tabify2</b>. <i>num</i> defaults to 8. <p>There is one asymmetry though: A tab can be replaced with a single space, but not the other way around.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>regexp(3tcl), split(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>formatting, string, tabstops</p> <h2>CATEGORY</h2>
<p>Text processing</p>
