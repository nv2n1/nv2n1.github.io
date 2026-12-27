---
title: "tcl_prefix(3)"
name: "tcl_prefix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tcl_prefix/"
description: "tcl::prefix – facilities for prefix matching"
---

<p>tcl::prefix – facilities for prefix matching</p> <h2>SYNOPSIS</h2>
<pre><code>::tcl::prefix all table string
::tcl::prefix longest table string
::tcl::prefix match ?option ...? table string
</code></pre><h2>DESCRIPTION</h2>
<p>This document describes commands looking up a prefix in a list of strings. The following commands are supported:</p>
<dl> 
<dt><b>::tcl::prefix all</b> <i>table</i> <i>string</i></dt> 
<dd>Returns a list of all elements in <i>table</i> that begin with the prefix <i>string</i>.</dd> 
<dt><b>::tcl::prefix longest</b> <i>table</i> <i>string</i></dt> 
<dd>Returns the longest common prefix of all elements in <i>table</i> that begin with the prefix <i>string</i>.</dd> 
<dt><b>::tcl::prefix match</b> ?<i>option ...</i>? <i>table string</i></dt> 
<dd>If <i>string</i> equals one element in <i>table</i> or is a prefix to exactly one element, the matched element is returned. If not, the result depends on the <b>-error</b> option. (It is recommended that the <i>table</i> be sorted before use with this subcommand, so that the list of matches presented in the error message also becomes sorted, though this is not strictly necessary for the operation of this subcommand itself.) The following options are supported:</dd>
</dl> <dl> 
<dt><b>-exact</b> </dt> 
<dd>Accept only exact matches.</dd> 
<dt><b>-message </b><i>string</i></dt> 
<dd>Use <i>string</i> in the error message at a mismatch. Default is “option”.</dd> 
<dt><b>-error </b><i>options</i></dt> 
<dd>The <i>options</i> are used when no match is found. If <i>options</i> is empty, no error is generated and an empty string is returned. Otherwise the <i>options</i> are used as <b>return</b> options when generating the error message. The default corresponds to setting “-level 0”. Example: If “<b>-error</b> {-errorcode MyError -level 1}” is used, an error would be generated as:</dd>
</dl>  <pre>return -errorcode MyError -level 1 -code error \
       &quot;ambiguous option ...&quot;</pre> <h2>EXAMPLES</h2>
<p>Basic use:</p>
 <pre>namespace import ::tcl::prefix
<b>prefix match</b> {apa bepa cepa} apa
     <i>→ apa</i>
<b>prefix match</b> {apa bepa cepa} a
     <i>→ apa</i>
<b>prefix match</b> -exact {apa bepa cepa} a
     <i>→ bad option &quot;a&quot;: must be apa, bepa, or cepa</i>
<b>prefix match</b> -message &quot;switch&quot; {apa ada bepa cepa} a
     <i>→ ambiguous switch &quot;a&quot;: must be apa, ada, bepa, or cepa</i>
<b>prefix longest</b> {fblocked fconfigure fcopy file fileevent flush} fc
     <i>→ fco</i>
<b>prefix all</b> {fblocked fconfigure fcopy file fileevent flush} fc
     <i>→ fconfigure fcopy</i></pre> <p>Simplifying option matching:</p>
 <pre>array set opts {-apa 1 -bepa &quot;&quot; -cepa 0}
foreach {arg val} $args {
    set opts([<b>prefix match</b> {-apa -bepa -cepa} $arg]) $val
}</pre> <p>Creating a <b>switch</b> that supports prefixes:</p>
 <pre>switch [<b>prefix match</b> {apa bepa cepa} $arg] {
    apa  { }
    bepa { }
    cepa { }
}</pre> <h2>SEE ALSO</h2>
<p>lsearch(3tcl), namespace(3tcl), string(3tcl), <a href="/docs/linux/man/3-tcl_getindexfromobj/">Tcl_GetIndexFromObj</a>(3tcl)</p> <h2>KEYWORDS</h2>
<p>prefix, table lookup</p>
