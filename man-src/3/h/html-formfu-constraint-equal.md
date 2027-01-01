---
title: "HTML::FormFu::Constraint::Equal(3)"
name: "html-formfu-constraint-equal"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-equal/"
description: "HTML::FormFu::Constraint::Equal – Multi-field Equality Constraint"
---

<p>HTML::FormFu::Constraint::Equal – Multi-field Equality Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    - type: Password
      name: password
      constraints:
      - type: Equal
        others: repeat_password
    - type: Password
      name: repeat_password</code></pre><h2>DESCRIPTION</h2>
<p>All fields named in &quot;others&quot; in HTML::FormFu::Role::Constraint::Others must have an equal value to the field this constraint is attached to.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Constraint::Others, HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
