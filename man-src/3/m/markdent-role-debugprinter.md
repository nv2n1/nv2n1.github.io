---
title: "Markdent::Role::DebugPrinter(3)"
name: "markdent-role-debugprinter"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-debugprinter/"
description: "Markdent::Role::DebugPrinter – A role for classes which output debugging information"
---

<p>Markdent::Role::DebugPrinter – A role for classes which output debugging information</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role implements behavior shared by all classes which output debugging information.</p> <h2>ATTRIBUTES</h2>
<p>This roles provides the following attributes:</p> <h3>debug</h3>
<p>This is a read-write boolean attribute.</p>
<p>It defaults to the value of $ENV{MARKDENT_DEBUG}, if set, or 0.</p> <h2>METHODS</h2>
<p>This roles provides the following methods:</p> <h3>$object-&gt;_debug_parse_result( $text, $type, $extra )</h3>
<p>This method takes a text string, a parse result string (like &quot;preformatted&quot; or &quot;code_start&quot;), and an optional array reference of extra key/value pairs.</p>
<p>All of this will be concatenated together in a pretty(-ish) way and passed to &quot;$object-&gt;_print_debug&quot;.</p> <h3>$object-&gt;_print_debug($text)</h3>
<p>This warns out the provided text along with a delimiter above the message.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
