---
title: "racc(1)"
name: "racc"
section: "1"
letter: "r"
url: "/docs/linux/man/1-racc/"
description: "racc – Ruby LALR parser generator"
---

<p>racc – Ruby LALR parser generator</p> <h2>SYNOPSIS</h2>
<pre><code>racc [options] file</code></pre><h2>DESCRIPTION</h2>
<p>Racc is a LALR(1) parser generator. It is written in Ruby itself, and generates Ruby program.</p> <h2>OPTIONS</h2>
<dl> 
<dt> <br/> <b>-g, --debug</b></dt> 
<dd>output parser for user level debugging.</dd> 
<dt> <br/> <b>-o, --output-file &lt;outfile&gt;</b></dt> 
<dd>file name of output. [&lt;fname&gt;.tab.rb]</dd> 
<dt> <br/> <b>-e, --executable &lt;rubypath&gt;</b></dt> 
<dd> <pre>    insert #! line in output.  ('ruby' to default)</pre> </dd> 
<dt> <br/> <b>-E, --embedded</b></dt> 
<dd>output file which don't need runtime.</dd> 
<dt> <br/> <b>-l, --no-line-convert</b></dt> 
<dd>never convert line numbers. (for ruby&lt;=1.4.3)</dd> 
<dt> <br/> <b>-c, --line-convert-all</b></dt> 
<dd>convert line numbers also header and footer.</dd> 
<dt> <br/> <b>-a, --no-omit-actions</b></dt> 
<dd>never omit actions.</dd> 
<dt> <br/> <b>-v, --verbose</b></dt> 
<dd>create &lt;filename&gt;.output file.</dd> 
<dt> <br/> <b>-O, --log-file &lt;fname&gt;</b></dt> 
<dd>file name of verbose output. [&lt;fname&gt;.output]</dd> 
<dt> <br/> <b>-C, --check-only</b></dt> 
<dd>syntax check only.</dd> 
<dt> <br/> <b>-S, --output-status</b></dt> 
<dd>output status time to time.</dd> 
<dt> <br/> <b>--no-extentions</b></dt> 
<dd>run without any ruby extentions.</dd> 
<dt> <br/> <b>-h, --help</b></dt> 
<dd>print this message and quit.</dd> 
<dt> <br/> <b>--version</b></dt> 
<dd>print version and quit.</dd> 
<dt> <br/> <b>--runtime-version</b></dt> 
<dd>print runtime version and quit.</dd> 
<dt> <br/> <b>--copyright</b></dt> 
<dd>print copyright and quit.</dd>
</dl> <h2>SEE ALSO</h2>
<p>/usr/share/doc/racc/html.en/index.html (English) or /usr/share/doc/racc/html.ja/index.html (Japanese).</p>
