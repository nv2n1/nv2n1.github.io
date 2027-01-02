---
title: "Markdent::Role::FilterHandler(3)"
name: "markdent-role-filterhandler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-filterhandler/"
description: "Markdent::Role::FilterHandler – A role for handlers which act as filters"
---

<p>Markdent::Role::FilterHandler – A role for handlers which act as filters</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role implements behavior and interface for filtering handlers. A filter handler takes events and does something to some of them, and then passes them on to another handler.</p> <h2>REQUIRED METHODS</h2>
<dl> 
<dt>•</dt> 
<dd>$handler-&gt;filter_event($event) <p>This method will always be called with a single object which does the Markdent::Role::Event role.</p> <p>If this method returns a single event, it will be passed on to the next handler. If it does not return an event, the event is dropped from the stream.</p> </dd>
</dl> <h2>ATTRIBUTES</h2>
<p>This role provides the following attributes:</p> <h3>handler</h3>
<p>This is a read-only attribute. It is an object which does the Markdent::Role::Handler role.</p>
<p>This is the handler to which the filter passes events after filtering.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
