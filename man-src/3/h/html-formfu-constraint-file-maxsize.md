---
title: "HTML::FormFu::Constraint::File::MaxSize(3)"
name: "html-formfu-constraint-file-maxsize"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-file-maxsize/"
description: "HTML::FormFu::Constraint::File::MaxSize – Maximum File Size Constraint"
---

<p>HTML::FormFu::Constraint::File::MaxSize – Maximum File Size Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Ensure that an uploaded file meets maximum size constraints.</p>
<p>Overrides &quot;localize_args&quot; in HTML::FormFu::Constraint, so that the value of &quot;maximum&quot; is passed as an argument to localize.</p>
<p>This constraint doesn't honour the not() value.</p> <h2>METHODS</h2> <h3>maximum</h3> <h3>max</h3>
<p>The maximum file size in bytes.</p>
<p>&quot;max&quot; is an alias for &quot;maximum&quot;.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint::File::Size, HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
