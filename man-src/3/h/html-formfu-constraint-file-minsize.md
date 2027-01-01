---
title: "HTML::FormFu::Constraint::File::MinSize(3)"
name: "html-formfu-constraint-file-minsize"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-file-minsize/"
description: "HTML::FormFu::Constraint::File::MinSize – Minimum File Size Constraint"
---

<p>HTML::FormFu::Constraint::File::MinSize – Minimum File Size Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Ensure that an uploaded file meets minimum size constraints.</p>
<p>Overrides &quot;localize_args&quot; in HTML::FormFu::Constraint, so that the value of &quot;minimum&quot; is passed as an argument to localize.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>METHODS</h2> <h3>minimum</h3> <h3>min</h3>
<p>The minimum file size in bytes.</p>
<p>&quot;min&quot; is an alias for &quot;minimum&quot;.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::File::Size, HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
