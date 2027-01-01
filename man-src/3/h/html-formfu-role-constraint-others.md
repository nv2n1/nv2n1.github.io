---
title: "HTML::FormFu::Role::Constraint::Others(3)"
name: "html-formfu-role-constraint-others"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-role-constraint-others/"
description: "HTML::FormFu::Role::Constraint::Others – Base class for constraints needing others() method"
---

<p>HTML::FormFu::Role::Constraint::Others – Base class for constraints needing others() method</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>METHODS</h2> <h3>others</h3>
<p>Arguments: \@nested_names</p> <h3>other_siblings</h3>
<p>Arguments: $bool</p>
<p>If true, the &quot;others&quot; list will be automatically generated from the &quot;nested_name&quot; of all fields which are considered siblings of the field the constraint is attached to.</p>
<p>Sibling are found by searching up through the field's parental hierarchy for the first block containing any other field. All fields attached at any depth to this block are considered siblings.</p> <h3>attach_errors_to_base</h3>
<p>If true, any error will cause the error message to be associated with the field the constraint is attached to.</p>
<p>Can be use in conjunction with &quot;attach_errors_to_others&quot;.</p>
<p>Is ignored if &quot;attach_errors_to&quot; is set.</p> <h3>attach_errors_to_others</h3>
<p>If true, any error will cause the error message to be associated with every field named in &quot;others&quot;.</p>
<p>Can be use in conjunction with &quot;attach_errors_to_base&quot;.</p>
<p>Is ignored if &quot;attach_errors_to&quot; is set.</p> <h3>attach_errors_to</h3>
<p>Arguments: \@field_names</p>
<p>Any error will cause the error message to be associated with every field named in &quot;attach_errors_to&quot;.</p>
<p>Overrides &quot;attach_errors_to_base&quot; and &quot;attach_errors_to_others&quot;.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
