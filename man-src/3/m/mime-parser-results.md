---
title: "MIME::Parser::Results(3)"
name: "mime-parser-results"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mime-parser-results/"
description: "MIME::Parser::Results – results of the last entity parsed"
---

<p>MIME::Parser::Results – results of the last entity parsed</p> <h2>SYNOPSIS</h2>
<p>Before reading further, you should see MIME::Parser to make sure that you understand where this module fits into the grand scheme of things. Go on, do it now. I'll wait.</p><p>Ready? Ok...</p><pre><code>   ### Do parse, get results:
   my $entity = eval { $parser-&gt;parse(\*STDIN); };
   my $results  = $parser-&gt;results;
   ### Get all messages logged:
   @msgs = $results-&gt;msgs;
   ### Get messages of specific types (also tests if there were problems):
   $had_errors   = $results-&gt;errors;
   $had_warnings = $results-&gt;warnings;
   ### Get outermost header:
   $top_head  = $results-&gt;top_head;</code></pre><h2>DESCRIPTION</h2>
<p>Results from the last MIME::Parser parse.</p> <h2>PUBLIC INTERFACE</h2>
<dl> 
<dt>new</dt> 
<dd><i>Constructor.</i></dd> 
<dt>msgs</dt> 
<dd><i>Instance method.</i> Return all messages that we logged, in order. Every message is a string beginning with its type followed by &quot;: &quot;; the current types are &quot;debug&quot;, &quot;warning&quot;, and &quot;error&quot;.</dd> 
<dt>errors</dt> 
<dd><i>Instance method.</i> Return all error messages that we logged, in order. A convenience front-end onto <b>msgs()</b>.</dd> 
<dt>warnings</dt> 
<dd><i>Instance method.</i> Return all warning messages that we logged, in order. A convenience front-end onto <b>msgs()</b>.</dd> 
<dt>top_head</dt> 
<dd><i>Instance method.</i> Return the topmost header, if we were able to read it. This may be useful if the parse fails.</dd>
</dl> <h2>SEE ALSO</h2>
<p>MIME::Tools, MIME::Parser</p> <h2>AUTHOR</h2>
<p>Eryq (<i>eryq@zeegee.com</i>), ZeeGee Software Inc (<i>http://www.zeegee.com</i>).</p>
<p>All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
