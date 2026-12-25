---
title: "tcl_stringcasematch(3)"
name: "tcl_stringcasematch"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_stringcasematch/"
description: "Tcl_StringMatch, Tcl_StringCaseMatch – test whether a string matches a pattern"
---

<p>Tcl_StringMatch, Tcl_StringCaseMatch – test whether a string matches a pattern</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tcl.h&gt;
int
Tcl_StringMatch(str, pattern)
int
Tcl_StringCaseMatch(str, pattern, flags)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>const char <i>*str</i> (in)</dt> 
<dd>String to test.</dd> 
<dt>const char <i>*pattern</i> (in)</dt> 
<dd>Pattern to match against string. May contain special characters from the set *?\[].</dd> 
<dt>int <i>flags</i> (in)</dt> 
<dd>OR-ed combination of match flags, currently only <b>TCL_MATCH_NOCASE</b>. 0 specifies a case-sensitive search.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>This utility procedure determines whether a string matches a given pattern. If it does, then <b>Tcl_StringMatch</b> returns 1. Otherwise <b>Tcl_StringMatch</b> returns 0. The algorithm used for matching is the same algorithm used in the <b>string match</b> Tcl command and is similar to the algorithm used by the C-shell for file name matching; see the Tcl manual entry for details.</p>
<p>In <b>Tcl_StringCaseMatch</b>, the algorithm is the same, but you have the option to make the matching case-insensitive. If you choose this (by passing <b>TCL_MATCH_NOCASE</b>), then the string and pattern are essentially matched in the lower case.</p>
 <h2>KEYWORDS</h2>
<p>match, pattern, string</p>
