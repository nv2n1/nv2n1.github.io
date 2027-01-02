---
title: "Markdent::Role::AnyParser(3)"
name: "markdent-role-anyparser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-anyparser/"
description: "Markdent::Role::AnyParser – A role for block and span parsers"
---

<p>Markdent::Role::AnyParser – A role for block and span parsers</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role implements behavior shared by all types of parser.</p> <h2>ATTRIBUTES</h2>
<p>This role provides the following attributes:</p> <h3>handler</h3>
<p>This is a read-only attribute. It is an object which does the Markdent::Role::Handler role.</p>
<p>This is required for all parsers.</p> <h2>METHODS</h2> <h3>$parser-&gt;_detab_text(\$text)</h3>
<p>This takes a scalar reference to a piece of text that will be outputted and replaces tabs with spaces. This is down <i>after</i> a piece of text is parser for markup.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::DebugPrinter role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
