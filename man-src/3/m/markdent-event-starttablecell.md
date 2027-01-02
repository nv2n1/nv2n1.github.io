---
title: "Markdent::Event::StartTableCell(3)"
name: "markdent-event-starttablecell"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-event-starttablecell/"
description: "Markdent::Event::StartTableCell – An event for the start of a table cell"
---

<p>Markdent::Event::StartTableCell – An event for the start of a table cell</p> <h2>VERSION</h2>
<p>version 0.40</p> <h2>DESCRIPTION</h2>
<p>This class represents the start of a table cell.</p> <h2>ATTRIBUTES</h2>
<p>This class has the following attributes:</p> <h3>alignment</h3>
<p>The alignment for the cell. This will be one of &quot;left&quot;, &quot;right&quot;, or &quot;center&quot;.</p> <h3>colspan</h3>
<p>The colspan for the cell. This will be a positive integer.</p> <h3>is_header_cell</h3>
<p>A boolean indicating whether the cell is a header cell. This will be true for all cells in the table's header, but can also be true for cells in the table's body.</p> <h2>ROLES</h2>
<p>This class does the Markdent::Role::Event role.</p> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p>
<p>Bugs may be submitted at &lt;https://github.com/houseabsolute/Markdent/issues&gt;.</p>
<p>I am also usually active on IRC as 'autarch' on &quot;irc://irc.perl.org&quot;.</p> <h2>SOURCE</h2>
<p>The source code repository for Markdent can be found at &lt;https://github.com/houseabsolute/Markdent&gt;.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Dave Rolsky.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
<p>The full text of the license can be found in the <i>LICENSE</i> file included with this distribution.</p>
