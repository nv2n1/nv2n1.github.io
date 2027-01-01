---
title: "HTML::FormFu::Constraint::File::MIME(3)"
name: "html-formfu-constraint-file-mime"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-file-mime/"
description: "HTML::FormFu::Constraint::File::MIME – MIME Type Constraint"
---

<p>HTML::FormFu::Constraint::File::MIME – MIME Type Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Constraint an uploaded file's MIME-type (Content-Type).</p>
<p>&quot;types&quot; is checked before &quot;regex&quot;.</p> <h2>METHODS</h2> <h3>types</h3>
<p>Arguments: $mime_type</p>
<p>Arguments: \@mime_types</p>
<p>Optional.</p>
<p>Accepts a single MIME-type or an arrayref of MIME-types. Each is checked against the uploaded file's MIME-type (as given by the browser), and the constraint passes if any one of the given types matches.</p> <h3>regex</h3>
<p>Arguments: $regex</p>
<p>Optional.</p>
<p>Accepts a string to be interpreted as a regex, and is checked against the uploaded files's MIME-type (as given by the browser).</p>
<p>The regex uses the &quot;/x&quot; flag, so that whitespace in the given string is ignored.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
