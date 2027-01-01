---
title: "trim(3)"
name: "trim"
section: "3"
letter: "t"
url: "/docs/linux/man/3-trim/"
description: "textutil::trim – Procedures to trim strings"
---

<p>textutil::trim – Procedures to trim strings</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::trim ?0.8?</p><p>::textutil::trim::trim string ?regexp?</p><p>::textutil::trim::trimleft string ?regexp?</p><p>::textutil::trim::trimright string ?regexp?</p><p>::textutil::trim::trimPrefix string prefix</p><p>::textutil::trim::trimEmptyHeading string</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>textutil::trim</b> provides commands that trim strings using arbitrary regular expressions.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::textutil::trim::trim</b> <i>string</i> ?<i>regexp</i>?</dt> 
<dd>Remove in <i>string</i> any leading and trailing substring according to the regular expression <i>regexp</i> and return the result as a new string. This is done for all <i>lines</i> in the string, that is any substring between 2 newline chars, or between the beginning of the string and a newline, or between a newline and the end of the string, or, if the string contain no newline, between the beginning and the end of the string. The regular expression <i>regexp</i> defaults to &quot;[ \\t]+&quot;.</dd> 
<dt><b>::textutil::trim::trimleft</b> <i>string</i> ?<i>regexp</i>?</dt> 
<dd>Remove in <i>string</i> any leading substring according to the regular expression <i>regexp</i> and return the result as a new string. This apply on any <i>line</i> in the string, that is any substring between 2 newline chars, or between the beginning of the string and a newline, or between a newline and the end of the string, or, if the string contain no newline, between the beginning and the end of the string. The regular expression <i>regexp</i> defaults to &quot;[ \\t]+&quot;.</dd> 
<dt><b>::textutil::trim::trimright</b> <i>string</i> ?<i>regexp</i>?</dt> 
<dd>Remove in <i>string</i> any trailing substring according to the regular expression <i>regexp</i> and return the result as a new string. This apply on any <i>line</i> in the string, that is any substring between 2 newline chars, or between the beginning of the string and a newline, or between a newline and the end of the string, or, if the string contain no newline, between the beginning and the end of the string. The regular expression <i>regexp</i> defaults to &quot;[ \\t]+&quot;.</dd> 
<dt><b>::textutil::trim::trimPrefix</b> <i>string</i> <i>prefix</i></dt> 
<dd>Removes the <i>prefix</i> from the beginning of <i>string</i> and returns the result. The <i>string</i> is left unchanged if it doesn't have <i>prefix</i> at its beginning.</dd> 
<dt><b>::textutil::trim::trimEmptyHeading</b> <i>string</i></dt> 
<dd>Looks for empty lines (including lines consisting of only whitespace) at the beginning of the <i>string</i> and removes it. The modified string is returned as the result of the command.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>regexp(3tcl), split(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>prefix, regular expression, string, trimming</p> <h2>CATEGORY</h2>
<p>Text processing</p>
