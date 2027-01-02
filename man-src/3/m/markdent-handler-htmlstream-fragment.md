---
title: "Markdent::Handler::HTMLStream::Fragment(3)"
name: "markdent-handler-htmlstream-fragment"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-handler-htmlstream-fragment/"
description: "Markdent::Handler::HTMLStream::Fragment – Turns Markdent events into an HTML fragment"
---

<p>Markdent::Handler::HTMLStream::Fragment – Turns Markdent events into an HTML fragment</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class takes an event stream and turns it into an HTML document, without a doctype, &quot;&lt;html&gt;&quot;, &quot;&lt;head&gt;&quot; or &quot;&lt;body&gt;&quot; tags.</p> <h2>METHODS</h2>
<p>This role provides the following methods:</p> <h3>Markdent::Handler::HTMLStream::Document-&gt;new(...)</h3>
<p>This method creates a new handler. It accepts the following parameters:</p>
<dl> 
<dt>•</dt> 
<dd>output =&gt; $fh <p>The file handle or object to which HTML output will be streamed. If you want to capture the output in a string, you can open a filehandle to a string:</p>  <pre>  my $buffer = q{};
  open my $fh, '&gt;', \$buffer;
    </pre> <p>If you pass a file handle (or IO::Handle object), then all calls to print() will be checked, and an error will be thrown.</p> <p>You can pass an object of any other class, it must implement its own print() method, and error handling is left up to this method.</p> </dd>
</dl> <h2>ROLES</h2>
<p>This class does the Markdent::Role::HTMLStream, Markdent::Role::EventsAsMethods, and Markdent::Role::Handler roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
