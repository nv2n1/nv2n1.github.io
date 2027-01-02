---
title: "Markdent::Role::SpanParser(3)"
name: "markdent-role-spanparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-spanparser/"
description: "Markdent::Role::SpanParser – A role for span parsers"
---

<p>Markdent::Role::SpanParser – A role for span parsers</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role implements behavior shared by all span parsers.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>$parser-&gt;parse_block(\$text) <p>This method takes a scalar reference to a markdown block and parses it for span-level markup.</p> </dd>
</dl> <h2>ROLES</h2>
<p>This role does the Markdent::Role::AnyParser and Markdent::Role::DebugPrinter roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
