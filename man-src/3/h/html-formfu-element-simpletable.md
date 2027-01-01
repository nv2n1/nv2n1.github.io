---
title: "HTML::FormFu::Element::SimpleTable(3)"
name: "html-formfu-element-simpletable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-simpletable/"
description: "HTML::FormFu::Element::SimpleTable – simple table element"
---

<p>HTML::FormFu::Element::SimpleTable – simple table element</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<p>The following is yaml markup for a table consisting of a header row containing 2 "th" cells, and a further 2 rows, each containing 2 "td" cells.</p><pre><code>    type: SimpleTable
    headers:
      - One
      - Two
    rows:
      -
        - type: Input
          name: one_a
        - type: Input
          name: two_a
      -
        - type: Input
          name: one_b
        - type: Input
          name: two_b</code></pre><h2>DESCRIPTION</h2>
<p>Sometimes you just really need to use a table to display some fields in a grid format.</p>
<p>As its name suggests, this is a compromise between power and simplicity. If you want more control of the markup, you'll probably just have to revert to using nested block's, setting the tags to table, tr, td, etc. and adding the cell contents as elements.</p> <h2>METHODS</h2> <h3>headers</h3>
<p>Input Value: \@headers</p>
<p>&quot;headers&quot; accepts an arrayref of strings. Each string is xml-escaped and inserted into a new header cell.</p> <h3>rows</h3>
<p>Input Value: \@rows</p>
<p>&quot;rows&quot; accepts an array-ref, each item representing a new row. Each row should be comprised of an array-ref, each item representing a table cell.</p>
<p>Each cell item should be appropriate for passing to &quot;element&quot; in HTML::FormFu; so either a single element's definition, or an array-ref of element definitions.</p> <h3>odd_class</h3>
<p>Input Value: $string</p>
<p>The supplied string will be used as the class-name for each odd-numbered row (not counting any header row).</p> <h3>even_class</h3>
<p>Input Value: $string</p>
<p>The supplied string will be used as the class-name for each even-numbered row (not counting any header row).</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
