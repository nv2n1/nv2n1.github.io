---
title: "Markdent::Parser::SpanParser(3)"
name: "markdent-parser-spanparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-parser-spanparser/"
description: "Markdent::Parser::SpanParser – Span parser for standard Markdown"
---

<p>Markdent::Parser::SpanParser – Span parser for standard Markdown</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class parses spans for the standard Markdown dialect (as defined by Daring Fireball and mdtest).</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Parser::SpanParser-&gt;new( handler =&gt; $handler )</h3>
<p>Creates a new span parser object. You must provide a span parser object.</p> <h3>$span_parser-&gt;extract_link_ids(\$markdown)</h3>
<p>This method takes a reference to a markdown string and parses it for link ids. These are removed from the document and stored in the span parser for later use.</p> <h3>$span_parser-&gt;parse_block(\$block)</h3>
<p>Parses a block for span-level markup.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::SpanParser, Markdent::Role::AnyParser, and Markdent::Role::DebugPrinter roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
