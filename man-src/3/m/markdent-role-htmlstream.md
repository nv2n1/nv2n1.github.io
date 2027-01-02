---
title: "Markdent::Role::HTMLStream(3)"
name: "markdent-role-htmlstream"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-role-htmlstream/"
description: "Markdent::Role::HTMLStream – A role for handlers which generate HTML"
---

<p>Markdent::Role::HTMLStream – A role for handlers which generate HTML</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This role implements most of the code needed for event receivers which generate a stream of HTML output based on those events.</p> <h2>REQUIRED METHODS</h2>
<p>This role requires that consuming classes implement two methods, &quot;$handler-&gt;start_document&quot; and &quot;$handler-&gt;end_document&quot;.</p> <h2>ROLES</h2>
<p>This role does the Markdent::Role::EventsAsMethods and Markdent::Role::Handler roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
