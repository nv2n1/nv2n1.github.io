---
title: "HTML::FormFu::Constraint::MinMaxFields(3)"
name: "html-formfu-constraint-minmaxfields"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-minmaxfields/"
description: "HTML::FormFu::Constraint::MinMaxFields – Min/Max Multi-field Constraint"
---

<p>HTML::FormFu::Constraint::MinMaxFields – Min/Max Multi-field Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    type: MinMaxFields
    name: foo
    others: [bar, baz]
    min: 1
    max: 1</code></pre><h2>DESCRIPTION</h2>
<p>Ensure that at least a minimum and only a maximum number of fields are present.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>METHODS</h2> <h3>minimum</h3> <h3>min</h3>
<p>The minimum number of named fields which must be filled in.</p>
<p>&quot;min&quot; is an alias for &quot;minimum&quot;.</p> <h3>maximum</h3> <h3>max</h3>
<p>The maximum number of named fields which must be filled in.</p>
<p>&quot;max&quot; is an alias for &quot;maximum&quot;.</p>
<p>The default for max is the number of all affected fields, in other words one more than the number of elements given to others.</p> <h3>attach_errors_to_base</h3>
<p>Default Value: 1</p> <h3>attach_errors_to_others</h3>
<p>Default Value: 0</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Constraint::Others, HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Mario Minati &quot;mario.minati@googlemail.com&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
