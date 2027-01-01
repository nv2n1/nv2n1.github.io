---
title: "Devel::StackTrace::AsHTML(3)"
name: "devel-stacktrace-ashtml"
section: "3"
letter: "d"
url: "/docs/linux/man/3-devel-stacktrace-ashtml/"
description: "Devel::StackTrace::AsHTML – Displays stack trace in HTML"
---

<p>Devel::StackTrace::AsHTML – Displays stack trace in HTML</p> <h2>SYNOPSIS</h2>
<pre><code>  use Devel::StackTrace::AsHTML;
  my $trace = Devel::StackTrace-&gt;new;
  my $html  = $trace-&gt;as_html;</code></pre><h2>DESCRIPTION</h2>
<p>Devel::StackTrace::AsHTML adds &quot;as_html&quot; method to Devel::StackTrace which displays the stack trace in beautiful HTML, with code snippet context and function parameters. If you call it on an instance of Devel::StackTrace::WithLexicals, you even get to see the lexical variables of each stack frame.</p> <h2>AUTHOR</h2>
<p>Tatsuhiko Miyagawa &lt;miyagawa@bulknews.net&gt;</p>
<p>Shawn M Moore</p>
<p>HTML generation code is ripped off from CGI::ExceptionManager written by Tokuhiro Matsuno and Kazuho Oku.</p> <h2>COPYRIGHT</h2>
<p>The following copyright notice applies to all the files provided in this distribution, including binary files, unless explicitly noted otherwise.</p>
<p>Copyright 2009-2013 Tatsuhiko Miyagawa</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Devel::StackTrace Devel::StackTrace::WithLexicals CGI::ExceptionManager</p>
