---
title: "Markdent::Handler::MinimalTree(3)"
name: "markdent-handler-minimaltree"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-handler-minimaltree/"
description: "Markdent::Handler::MinimalTree – A Markdent handler which builds a tree"
---

<p>Markdent::Handler::MinimalTree – A Markdent handler which builds a tree</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class implements an event receiver which in turn builds a tree using Tree::Simple.</p>
<p>It is primarily intended for use in testing.</p> <h2>METHODS</h2>
<p>This class provides the following methods:</p> <h3>Markdent::Handler::MinimalTree-&gt;new(...)</h3>
<p>This method creates a new handler.</p> <h3>$mhmt-&gt;tree</h3>
<p>Returns the root tree for the document.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::EventsAsMethods and Markdent::Role::Handler roles.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
