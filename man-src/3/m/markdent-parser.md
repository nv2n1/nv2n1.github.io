---
title: "Markdent::Parser(3)"
name: "markdent-parser"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-parser/"
description: "Markdent::Parser – A markdown parser"
---

<p>Markdent::Parser – A markdown parser</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>  my $handler = Markdent::Handler::HTMLStream-&gt;new( ... );
  my $parser = Markdent::Parser-&gt;new(
      dialect =&gt; ...,
      handler =&gt; $handler,
  );
  $parser-&gt;parse( markdown =&gt; $markdown );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides the primary interface for creating a parser. It ties a block and span parser together with a handler.</p>
<p>By default, it will parse the standard Markdown dialect, but you can provide alternate block or span parser classes.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Parser-&gt;new(...)</h3>
<p>This method creates a new parser. It accepts the following parameters:</p>
<ul> <li>dialects =&gt; $name or [ $name1, $name2 ] <p>You can use this to apply dialect roles to the standard parser class.</p> <p>If a dialect name does not contain a namespace separator (::), the constructor looks for roles named &quot;Markdent::Dialect::${dialect}::BlockParser&quot; and &quot;Markdent::Dialect::${dialect}::SpanParser&quot;.</p> <p>If a dialect name does contain a namespace separator, it is used a prefix - $dialect::BlockParser and $dialect::SpanParser.</p> <p>If any relevant roles are found, they will be used by the parser.</p> <p>It is okay if a given dialect only provides a block or span parser, but not both.</p> </li> <li>block_parser_class =&gt; $class <p>This defaults to Markdent::Parser::BlockParser, but can be any class which implements the Markdent::Role::BlockParser role.</p> </li> <li>span_parser_class =&gt; $class <p>This defaults to Markdent::Parser::SpanParser, but can be any class which implements the Markdent::Role::SpanParser role.</p> </li> <li>handler =&gt; $handler <p>This can be any object which implements the Markdent::Role::Handler role. It is required.</p> </li>
</ul> <h3>$parser-&gt;parse( markdown =&gt; $markdown )</h3>
<p>This method parses the given document. The parsing will cause events to be fired which will be passed to the parser's handler.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::EventsAsMethods and Markdent::Role::Handler roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
