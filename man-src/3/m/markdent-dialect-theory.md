---
title: "Markdent::Dialect::Theory(3)"
name: "markdent-dialect-theory"
section: "3"
letter: "m"
url: "/docs/linux/man/3-markdent-dialect-theory/"
description: "Markdent::Dialect::Theory – Markdown extensions proposed by David Wheeler (aka Theory)"
---

<p>Markdent::Dialect::Theory – Markdown extensions proposed by David Wheeler (aka Theory)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Markdent::Parser;
  my $parser = Markdent::Parser-&gt;new( dialects =&gt; 'Theory', handler =&gt; ... );</code></pre><h2>DESCRIPTION</h2>
<p>The Theory roles add parsing for Markdown extensions proposed by David Wheeler (aka Theory). See &lt;http://justatheory.com/computers/markup/markdown-table-rfc.html&gt; and &lt;http://justatheory.com/computers/markup/modest-markdown-proposal.html&gt; for details.</p> <h3>DEVIATIONS</h3>
<p>The dialect differs from David Wheeler's proposals in a few ways. Most of these deviations were discussed with David Wheeler and included with his approval.</p>
<ul> <li>The header's &quot;marker&quot; row can use &quot;+====+&quot; as well as &quot;+----+&quot;:  <pre>  | Header 1 | Header 2 |
  +==========+==========+
  | Body 1   | Body 2   |
    </pre> </li> <li>The table does not require a header:  <pre>  | Body 1 | Body 2 |
  | Body 3 | Body 4 |
    </pre> </li> <li>You can include a header marker at the beginning and/or end of the table. This matches how MySQL outputs tables from its CLI tool.  <pre>  +------+-------------+------------------------------+--------+
  | id   | name        | description                  | price  |
  +------+-------------+------------------------------+--------+
  |    1 | gizmo       | Takes care of the doohickies |   1.99 |
  |    2 | doodad      | Collects *gizmos*            |  23.80 |
  |   10 | dojigger    | Foo                          | 102.98 |
  | 1024 | thingamabob | Self-explanatory, no?        |   0.99 |
  +------+-------------+------------------------------+--------+
    </pre> </li> <li>Currently it just does tables, not definition lists. This will be fixed in a future release.</li> <li>Table continuation lines are expected to have the same number of cells as the line being continued. In other words, this doesn't work:  <pre> | cell1 | cell2     |
         : continues
    </pre> <p>Instead, you must write this:</p>  <pre> | cell1 | cell2     |
 :       : continues :
    </pre> <p>This is not an approved deviation, and may be corrected in a future release if I can figure out how to do so (patches welcome).</p> </li>
</ul> <h2>BUGS</h2>
<p>See Markdent for bug reporting details.</p> <h2>AUTHOR</h2>
<p>Dave Rolsky, &lt;autarch@urth.org&gt;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009-2012 Dave Rolsky, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
