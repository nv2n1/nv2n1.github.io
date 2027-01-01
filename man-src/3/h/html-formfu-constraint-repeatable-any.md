---
title: "HTML::FormFu::Constraint::Repeatable::Any(3)"
name: "html-formfu-constraint-repeatable-any"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-repeatable-any/"
description: "HTML::FormFu::Constraint::Repeatable::Any – Ensure at least 1 of a repeated field is filled-in"
---

<p>HTML::FormFu::Constraint::Repeatable::Any – Ensure at least 1 of a repeated field is filled-in</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    elements:
      - type: Repeatable
        elements:
          - name: foo
            constraints:
              - type: Repeatable::Any</code></pre><h2>DESCRIPTION</h2>
<p>Ensure at least 1 of a repeated field is filled-in.</p>
<p>Any error will be attached to the first repetition of the field.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
