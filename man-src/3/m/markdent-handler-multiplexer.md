---
title: "Markdent::Handler::Multiplexer(3)"
name: "markdent-handler-multiplexer"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-handler-multiplexer/"
description: "Markdent::Handler::Multiplexer – Passes events on to multiple handlers"
---

<p>Markdent::Handler::Multiplexer – Passes events on to multiple handlers</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class passes the event stream onto one or more handlers. This is handy if you want to do multiple things with a document at once, for example generate HTML and capture the events to save for a cache.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Handler::Multiplexer-&gt;new( handlers =&gt; [ ... ] )</h3>
<p>This method creates a new handler. You must pass a list of one or more objects which do the Markdent::Role::Handler role as the &quot;handlers&quot; parameters.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::Handler role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
