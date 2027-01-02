---
title: "cudf2lp(1)"
name: "cudf2lp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cudf2lp/"
description: "cudf2lp – a preprocessor for CUDF documents"
---

<p>cudf2lp – a preprocessor for CUDF documents</p>
 <h2>SYNOPSIS</h2>
<pre><code>cudf2lp [OPTION]... [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>cudf2lp</b> simplifies a given CUDF specification and converts it into a set of facts suitable to be processed with an ASP grounder and solver - e.g., <i>gringo</i>(1) and <i>clasp</i>(1). It is intended to be called by <i>aspcud</i>(1), but may also be used independently.</p>
<p>It reads from the given FILE or from standard input if omited.</p>
 <h2>OPTIONS</h2>
<p><b>cudf2lp</b> supports the following options:</p>

<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print help text</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version and license information</dd> 
<dt><b>-V</b>, <b>--verbose</b>[=<i>N</i>]</dt> 
<dd>set the verbosity level to <i>N</i> or the maximum if omitted</dd> 
<dt><b>-c</b> <i>CRITS</i>, <b>--criterion</b>=<i>CRITS</i></dt> 
<dd>preprocess for specific optimization criteria (defaults to none): <br/> <i>CRITS</i>: none | paranoid | trendy | <i>CRIT</i>\(','<i>CRIT</i>\)* <br/> <i>CRIT</i> : <i>SIGN</i> count(<i>SET</i>) | <br/> | <i>SIGN</i> sum(<i>SET</i>,<i>ATTR</i>) <br/> | <i>SIGN</i> unsat_recommends(<i>SET</i>) <br/> | <i>SIGN</i> aligned(<i>SET</i>,<i>ATTR</i>,<i>ATTR</i>) <br/> | <i>SIGN</i> notuptodate(<i>SET</i>) <br/> <i>SIGN</i> : '+' | '-' <br/> <i>ATTR</i> : CUDF attribute name <br/> <i>SET</i> : solution | changed | new | removed | up | down <br/> | installrequest | upgraderequest | request <p>for backwards compatibility, the following aliases can be used: <br/> new = count(new) <br/> removed = count(removed) <br/> changed = count(changed) <br/> notuptodate = notuptodate(solution) <br/> unsat_recommends = unsat_recommends(solution) <br/> sum(name) = sum(name,solution)</p> </dd> 
<dt><b>--addall</b></dt> 
<dd>disable preprocessing and add all packages  </dd>
</dl> <h2>AUTHOR</h2>
<p><b>cudf2lp</b> has been written by Roland Kaminski.</p>
 <h2>SEE ALSO</h2>
<p><i>aspcud</i>(1), <i>gringo</i>(1), <i>clasp</i>(1), and &lt;http://www.mancoosi.org/cudf/&gt; for the specification of the CUDF format.</p>
