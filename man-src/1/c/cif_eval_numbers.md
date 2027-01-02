---
title: "cif_eval_numbers(1)"
name: "cif_eval_numbers"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cif_eval_numbers/"
description: "cif_eval_numbers – read a CIF file and convert those number values that are written as simple fractions (e.g. \"1/4\") into a single floating point number."
---

<p>cif_eval_numbers – read a CIF file and convert those number values that are written as simple fractions (e.g. &quot;1/4&quot;) into a single floating point number.</p>
 <h2>SYNOPSIS</h2>
<pre><code>cif_eval_numbers --options input1.cif input*.cif</code></pre><h2>DESCRIPTION</h2>
<p>Read a CIF file and convert those number values that are written as simple fractions (e.g. &quot;1/4&quot;) into a single floating point number.</p>
 <h2>OPTIONS</h2>
<p>-d, --dictionary cif_core.dic <br/> Use the specified DDL1 dictionary for determining which <br/> values are numeric.</p>
<p>-t, --tags-to-fix _tag_1,_tag_2,_tag_3 <br/> Specify an explicit list of tags that should be <br/> evaluated as numeric, without relying on a <br/> dictionary.</p>
<p>--fix-syntax-errors <br/> Try to fix those syntax errors in input CIFs that can <br/> be corrected unambiguously.</p>
<p>--no-fix-syntax-errors,</p>
<p>--dont-fix-syntax-errors <br/> Do not try to fix syntax errors in input CIFs (default).</p>
<p>--use-perl-parser <br/> Use development CIF parser written in Perl.</p>
<p>--use-c-parser <br/> Use faster C/Yacc CIF parser (default).</p>
<p>--debug <br/> Enable debug messages.</p>
<p>--no-debug <br/> Disable debug messages (default).</p>
<p>--help, --usage <br/> Output a short usage message (this message) and exit.</p>
<p>--version <br/> Output version information and exit.</p>
 <h2>REPORTING BUGS</h2>
<p>Report cif_eval_numbers bugs using e-mail: cod-bugs@ibt.lt</p>
