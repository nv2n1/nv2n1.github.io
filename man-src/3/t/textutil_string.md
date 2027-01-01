---
title: "textutil_string(3)"
name: "textutil_string"
section: "3"
letter: "t"
url: "/docs/linux/man/3-textutil_string/"
description: "textutil::string – Procedures to manipulate texts and strings."
---

<p>textutil::string – Procedures to manipulate texts and strings.</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5 9</p><p>package require textutil::string ?0.9?</p><p>::textutil::string::chop string</p><p>::textutil::string::tail string</p><p>::textutil::string::cap string</p><p>::textutil::string::capEachWord string</p><p>::textutil::string::uncap string</p><p>::textutil::string::longestCommonPrefixList list</p><p>::textutil::string::longestCommonPrefix ?string...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The package <b>textutil::string</b> provides miscellaneous string manipulation commands.</p>
<p>The complete set of procedures is described below.</p>
<dl> 
<dt><b>::textutil::string::chop</b> <i>string</i></dt> 
<dd>A convenience command. Removes the last character of <i>string</i> and returns the shortened string.</dd> 
<dt><b>::textutil::string::tail</b> <i>string</i></dt> 
<dd>A convenience command. Removes the first character of <i>string</i> and returns the shortened string.</dd> 
<dt><b>::textutil::string::cap</b> <i>string</i></dt> 
<dd>Capitalizes the first character of <i>string</i> and returns the modified string.</dd> 
<dt><b>::textutil::string::capEachWord</b> <i>string</i></dt> 
<dd>Capitalizes the first character of word of the <i>string</i> and returns the modified string. Words quoted with either backslash or dollar-sign are left untouched.</dd> 
<dt><b>::textutil::string::uncap</b> <i>string</i></dt> 
<dd>The complementary operation to <b>::textutil::string::cap</b>. Forces the first character of <i>string</i> to lower case and returns the modified string.</dd> 
<dt><b>::textutil::string::longestCommonPrefixList</b> <i>list</i></dt> 
 
<dt><b>::textutil::string::longestCommonPrefix</b> ?<i>string</i>...?</dt> 
<dd>Computes the longest common prefix for either the <i>string</i>s given to the command, or the strings specified in the single <i>list</i>, and returns it as the result of the command. <p>If no strings were specified the result is the empty string. If only one string was specified, the string itself is returned, as it is its own longest common prefix.</p> </dd>
</dl> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>textutil</i> of the <i>Tcllib Trackers</i> [http://core.tcl.tk/tcllib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p>
<p>When proposing code changes, please provide <i>unified diffs</i>, i.e the output of <b>diff -u</b>.</p>
<p>Note further that <i>attachments</i> are strongly preferred over inlined patches. Attachments can be made by going to the <b>Edit</b> form of the ticket immediately after its creation, and then using the left-most button in the secondary navigation bar.</p> <h2>SEE ALSO</h2>
<p>regexp(3tcl), split(3tcl), string(3tcl)</p> <h2>KEYWORDS</h2>
<p>capitalize, chop, common prefix, formatting, prefix, string, uncapitalize</p> <h2>CATEGORY</h2>
<p>Text processing</p>
