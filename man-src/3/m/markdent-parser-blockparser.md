---
title: "Markdent::Parser::BlockParser(3)"
name: "markdent-parser-blockparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-parser-blockparser/"
description: "Markdent::Parser::BlockParser – Block parser for standard Markdown"
---

<p>Markdent::Parser::BlockParser – Block parser for standard Markdown</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class parses blocks for the standard Markdown dialect (as defined by Daring Fireball and mdtest).</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Parser::BlockParser-&gt;new( handler =&gt; $handler, span_parser =&gt; $span_parser )</h3>
<p>Creates a new block parser object. You must provide a span parser object.</p> <h3>$block_parser-&gt;parse_document(\$markdown)</h3>
<p>This method takes a reference to a markdown string and parses it for blocks. Each block which contains text (except preformatted text) will be parsed for span-level markup using this object's &quot;span_parser&quot;.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::BlockParser, Markdent::Role::AnyParser, and Markdent::Role::DebugPrinter roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
