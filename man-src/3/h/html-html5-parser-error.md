---
title: "HTML::HTML5::Parser::Error(3)"
name: "html-html5-parser-error"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-parser-error/"
description: "HTML::HTML5::Parser::Error – an error that occurred during parsing"
---

<p>HTML::HTML5::Parser::Error – an error that occurred during parsing</p> <h2>DESCRIPTION</h2>
<p>The &quot;error_handler&quot; and &quot;errors&quot; methods of &quot;HTML::HTML5::Parser&quot; generate &quot;HTML::HTML5::Parser::Error&quot; objects.</p>
<p>&quot;HTML::HTML5::Parser::Error&quot; overloads stringification, so can be printed, matched against regular expressions, etc.</p>
<p>Note that HTML::HTML5::Parser is not a validation tool, and there are many classes of error that it does not care about, so will not raise.</p> <h3>Constructor</h3>
<dl> 
<dt>&quot;new(level=&gt;$level, type=&gt;$type, token=&gt;$token, ...)&quot;</dt> 
<dd>Constructs a new &quot;HTML::HTML5::Parser::Error&quot; object.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>&quot;level&quot;</dt> 
<dd>Returns the level of error. ('MUST', 'SHOULD', 'WARN', 'INFO' or undef.)</dd> 
<dt>&quot;layer&quot;</dt> 
<dd>Returns the parsing layer involved, often undef. e.g. 'encode'.</dd> 
<dt>&quot;type&quot;</dt> 
<dd>Returns the type of error as a string.</dd> 
<dt>&quot;tag_name&quot;</dt> 
<dd>Returns the tag name (if any).</dd> 
<dt>&quot;source_line&quot;</dt> 
<dd> <pre>  ($line, $col) = $error-&gt;source_line();
  $line = $error-&gt;source_line;
    </pre> <p>In scalar context, &quot;source_line&quot; returns the line number of the source code that triggered the error.</p> <p>In list context, returns a line/column pair. (Tab characters count as one column, not eight.)</p> </dd> 
<dt>&quot;to_string&quot;</dt> 
<dd>Returns a friendly error string.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::HTML5::Parser.</p> <h2>AUTHOR</h2>
<p>Toby Inkster, &lt;tobyink@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2011-2012 by Toby Inkster</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
