---
title: "dump(3)"
name: "dump"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dump/"
description: "dump – Dump information about Tcl interpreter in TkCon"
---

<p>dump – Dump information about Tcl interpreter in TkCon</p> <h2>SYNOPSIS</h2>
<p>dump method ?-nocomplain? ?-filter pattern? ?--? pattern ?pattern ...?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The dump command provides a way for the user to spit out state information about the interpreter in a Tcl readable (and human readable) form. It takes the general form:</p>
<dl> 
<dt><b>dump</b> <i>method</i> ?<i>-nocomplain</i>? ?<i>-filter pattern</i>? ?<b>--</b>? <i>pattern</i> ?<i>pattern ...</i>?</dt> 

</dl>
<p>The patterns represent glob-style patterns (as in <b>string</b> <i>match pattern $str</i>). <i>-nocomplain</i> will prevent dump from throwing an error if no items matched the pattern. <i>-filter</i> is interpreted as appropriate for the method. The various methods are:</p>
<dl> 
<dt><b>dump</b> <i>command</i> <i>args</i></dt> 
<dd>Outputs one or more commands.</dd> 
<dt><b>dump</b> <i>procedure</i> <i>args</i></dt> 
<dd>Outputs one or more procs in sourceable form.</dd> 
<dt><b>dump</b> <i>variable</i> <i>args</i></dt> 
<dd>Outputs the values of variables in sourceable form. Recognizes nested arrays. The -filter pattern is used as to filter array element names and is interepreted as a glob pattern (defaults to {*}). It is passed down for nested arrays.</dd> 
<dt><b>dump</b> <i>widget</i> <i>args</i></dt> 
<dd>Outputs one or more widgets by giving their configuration options. The -filter pattern is used as to filter the config options and is interpreted as a case insensitive regexp pattern (defaults to {.*}).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>idebug</b>(3tk), <b>observe</b>(3tk), <b>tkcon</b>(1), <b>tkcon</b>(3tk), <b>tkconrc</b>(5)</p> <h2>KEYWORDS</h2>
<p>Tk, console, dump</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Jeffrey Hobbs &lt;jeff at hobbs.org&gt;
</pre>
