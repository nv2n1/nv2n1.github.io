---
title: "HTML::FormFu::Constraint::DependOn(3)"
name: "html-formfu-constraint-dependon"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-dependon/"
description: "HTML::FormFu::Constraint::DependOn – Multi-field Dependency Constraint"
---

<p>HTML::FormFu::Constraint::DependOn – Multi-field Dependency Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    type: DependOn
    name: foo
    others: bar</code></pre><h2>DESCRIPTION</h2>
<p>If a value is submitted for the field this constraint is attached to, then a value must also be submitted for all fields named in &quot;others&quot; in HTML::FormFu::Role::Constraint::Others.</p>
<p>By default, if any of the named fields in &quot;others&quot; in HTML::FormFu::Role::Constraint::Others are missing, an error will be attached to each missing field. This behaviour can be changed by setting any of &quot;attach_errors_to_base&quot; in HTML::FormFu::Role::Constraint::Others, &quot;attach_errors_to_others&quot; in HTML::FormFu::Role::Constraint::Others or &quot;attach_errors_to&quot; in HTML::FormFu::Role::Constraint::Others.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Constraint::Others, HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
