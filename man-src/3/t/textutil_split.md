---
title: "textutil_split(3)"
name: "textutil_split"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textutil_split/"
description: "textutil::split – Procedures to split texts"
---

<p>textutil::split – Procedures to split texts</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::split ?0.9?</p><p>::textutil::split::splitn string ?len?</p><p>::textutil::split::splitx string ?regexp?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>textutil::split</b> provides commands that split strings by size and arbitrary regular expressions.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::textutil::split::splitn</b> <i>string</i> ?<i>len</i>?</dt> 
<dd>This command splits the given <i>string</i> into chunks of <i>len</i> characters and returns a list containing these chunks. The argument <i>len</i> defaults to <b>1</b> if none is specified. A negative length is not allowed and will cause the command to throw an error. Providing an empty string as input is allowed, the command will then return an empty list. If the length of the <i>string</i> is not an entire multiple of the chunk length, then the last chunk in the generated list will be shorter than <i>len</i>.</dd> 
<dt><b>::textutil::split::splitx</b> <i>string</i> ?<i>regexp</i>?</dt> 
<dd>This command splits the <i>string</i> and return a list. The string is split according to the regular expression <i>regexp</i> instead of a simple list of chars. <i>Note</i>: When parentheses are used in the <i>regexp</i>, i.e. regex capture groups, then these groups will be added into the result list as additional elements. If the <i>string</i> is empty the result is the empty list, like for <b>split</b>. If <i>regexp</i> is empty the <i>string</i> is split at every character, like <b>split</b> does. The regular expression <i>regexp</i> defaults to &quot;[\\t \\r\\n]+&quot;.</dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>regexp(3tcl), split(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>regular expression, split, string</p> <h2>CATEGORY</h2>
<p>Text processing</p>
