---
title: "Web::Machine::Manual(3)"
name: "web-machine-manual"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-machine-manual/"
description: "Web::Machine::Manual – Learn how to use Web::Machine"
---

<p>Web::Machine::Manual – Learn how to use Web::Machine</p> <h2>VERSION</h2>
<p>version 0.17</p> <h2>Web::Machine IN A NUTSHELL</h2>
<p>The basic idea behind &quot;Web::Machine&quot; is that the handling of a web request is implemented as a state machine. If you're not familiar with state machines, think of a flowchart. We look at the request and the resource we provide and ask questions about them. Is our service available? Is this a GET, POST, PUT, etc.? Does the request ask for a content type our resource provides?</p>
<p>The result of each question leads us to the next state (or flowchart box). Eventually we reach a point where we have a response for the client. Since this is all built on top of Plack and PSGI &lt;http://plackperl.org/&gt;, the response consists of a status code, some headers, and an optional body.</p>
<p>The best way to understand the full request/response cycle is to look at the original Erlang webmachine state diagram &lt;https://github.com/basho/webmachine/wiki/Diagram&gt;. Each diamond in that diagram corresponds to a method that your Web::Machine::Resource subclass can implement. The return value from your method determines what method to call next.</p>
<p>However, unlike on that diagram, we often support return values beyond simple true/false values for methods. The Web::Machine::Resource documentation describes what each method can return.</p> <h2>Web::Machine and Plack</h2>
<p>&quot;Web::Machine&quot; is built on top of Plack and follows the PSGI &lt;http://plackperl.org/&gt; spec. You can mix &quot;Web::Machine&quot; applications with other Plack applications using standard Plack tools like Plack::Builder.</p> <h3>Web::Machine and Plack Middleware</h3>
<p>Since &quot;Web::Machine&quot; implements the complete request and response cycle, some Plack middleware is not really needed with &quot;Web::Machine&quot;. For example, it wouldn't make sense to use something like &quot;Plack::Middleware::XSLT&quot; with &quot;Web::Machine&quot;. &quot;Web::Machine&quot; implements the full content negotiation process, so if you want to handle requests for &quot;text/html&quot; it probably makes more sense to do this in your resources. The benefit of doing so is that with &quot;Web::Machine&quot; you can easily ensure that you return a proper &quot;406 Not Acceptable&quot; status for content types you <i>can't</i> handle.</p>
<p>There are still many pieces of Plack middleware that are useful with &quot;Web::Machine&quot;, such as logging middleware, debugging/linting middleware, etc.</p>
<p>That all said, &quot;Web::Machine&quot; won't break if you use an inappropriate middleware; you'll just lose some of the benefits you get from implementing things the &quot;Web::Machine&quot; way.</p> <h3>Bodies Must be Bytes</h3>
<p>The PSGI spec requires that the body you return contain bytes, not Perl characters. In other words, strings you return must be passed through &quot;Encode::encode&quot; so that Perl interprets their contents as bytes.</p>
<p>If your data is not binary or ASCII, your resource should make sure to provide charset_provided() and default_charset() methods. This will make sure that &quot;Web::Machine&quot; knows how to turn your response bodies into bytes.</p>
<p><b>CAVEAT:</b> Note that currently &quot;Web::Machine&quot; does not provide full charset or encoding support when the body is returned as a CODE ref. This is a bug to be remedied in the future, but currently you are responsible for making sure this code ref returns bytes.</p> <h2>SUPPORT</h2>
<p>bugs may be submitted through &lt;https://github.com/houseabsolute/webmachine-perl/issues&gt;.</p> <h2>AUTHORS</h2>
<ul> <li>Stevan Little &lt;stevan@cpan.org&gt;</li> <li>Dave Rolsky &lt;autarch@urth.org&gt;</li>
</ul> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2016 by Infinity Interactive, Inc.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
