---
title: "Markdent(3)"
name: "markdent"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent/"
description: "Markdent – An event-based Markdown parser toolkit"
---

<p>Markdent – An event-based Markdown parser toolkit</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>SYNOPSIS</h2>
<pre><code>    use Markdent::Simple::Document;
    my $parser = Markdent::Simple::Document-&gt;new;
    my $html   = $parser-&gt;markdown_to_html(
        title    =&gt; 'My Document',
        markdown =&gt; $markdown,
    );</code></pre><h2>DESCRIPTION</h2>
<p>This distribution provides a toolkit for parsing Markdown (and Markdown variants, aka dialects). Unlike the other Markdown Perl tools, this module can be used for more than just generating HTML. The core parser generates events (like XML's SAX), making it easy to analyze a Markdown document in any number of ways.</p>
<p>If you're only interested in converting Markdown to HTML, you can use the Markdent::Simple::Document class to do this, although you can just as well use better battle-tested tools like Text::Markdown.</p>
<p>See Markdent::Manual for more details on how Markdent works and how you can use it.</p> <h2>QUICK MARKDOWN TO HTML CONVERSION</h2>
<p>If you just want to do some quick Markdown to HTML conversion use either the Markdent::Simple::Document or Markdent::Simple::Fragment class.</p>
<p>This distribution also ships with a command line tool called markdent-html. See that tool's documentation for details on how to use it.</p> <h2>PROCESSING PIPELINES</h2>
<p>If you want to create a Markdown processing pipeline, start by looking at the various handler classes:</p>
<ul> <li>Markdent::Handler::HTMLStream::Document</li> <li>Markdent::Handler::HTMLStream::Fragment</li> <li>Markdent::Handler::HTMLStream::Multiplexer</li> <li>Markdent::Handler::HTMLStream::HTMLFilter</li> <li>Markdent::Handler::HTMLStream::CaptureEvents</li>
</ul>
<p>You will probably also want to write your own handler class as part of the pipeline. This will need to implement the Markdent::Role::Handler role.</p>
<p>To do that you'll need to review the many &quot;Markdent::Event::*&quot; classes. Each event represents something seen by the parse, such as a piece of the start or end of a piece of block (paragraph, header) or span markup (strong, link) or some text.</p>
<p>The start of a pipeline will generally be either the Markdent::Parser or Markdent::CapturedEvents class.</p> <h2>CUSTOM DIALECTS</h2>
<p>You may also want to implement a custom dialect to add some additional features to the parser. Your parser classes will need to consume either the Markdent::Role::Dialect::BlockParser or the Markdent::Role::Dialect::SpanParser role. The best way to understand how a dialect is implemented is to look at one of the existing dialect classes:</p>
<ul> <li>Markdent::Dialect::GitHub::BlockParser</li> <li>Markdent::Dialect::GitHub::SpanParser</li> <li>Markdent::Dialect::Theory::BlockParser</li> <li>Markdent::Dialect::Theory::SpanParser</li>
</ul>
<p>You'll also need to dig into the core Markdent::Parser::BlockParser and Markdent::Parser::SpanParser classes in order to see how these dialects interact with the core parser.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time, which seems unlikely at best.</p>
<p>To donate, log into PayPal and send money to autarch@urth.org or use the button on this page: &lt;http://www.urth.org/~autarch/fs-donation.html&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-markdent@rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>DONATIONS</h2>
<p>If you'd like to thank me for the work I've done on this module, please consider making a &quot;donation&quot; to me via PayPal. I spend a lot of free time creating free software, and would appreciate any support you'd care to offer.</p>
<p>Please note that <b>I am not suggesting that you must do this</b> in order for me to continue working on this particular software. I will continue to do so, inasmuch as I have in the past, for as long as it interests me.</p>
<p>Similarly, a donation made in this way will probably not make me work on this software much more, unless I get so many donations that I can consider working on free software full time (let's all have a chuckle at that together).</p>
<p>To donate, log into PayPal and send money to autarch@urth.org, or use the button at &lt;https://www.urth.org/fs-donation.html&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>CONTRIBUTORS</h2>
<ul> <li>Andrew Speer &lt;andrew.speer@isolutions.com.au&gt;</li> <li>Denis Ibaev &lt;dionys@gmail.com&gt;</li> <li>Jason McIntosh &lt;jmac@appleseed-sc.com&gt;</li> <li>Jonas Smedegaard &lt;dr@jones.dk&gt;</li> <li>Konrad Bucheli &lt;konrad.bucheli@gmx.ch&gt;</li> <li>Polina Shubina &lt;925043@mai.com&gt;</li> <li>Shlomi Fish &lt;shlomif@shlomifish.org&gt;</li> <li>Stefan Hornburg (Racke) &lt;racke@linuxia.de&gt;</li> <li>Tom Hukins &lt;tom@eborcom.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
