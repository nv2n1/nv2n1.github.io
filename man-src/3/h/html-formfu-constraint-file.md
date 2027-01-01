---
title: "HTML::FormFu::Constraint::File(3)"
name: "html-formfu-constraint-file"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-constraint-file/"
description: "HTML::FormFu::Constraint::File – File Upload Constraint"
---

<p>HTML::FormFu::Constraint::File – File Upload Constraint</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Ensure the submitted value is a file upload.</p>
<p>This Constraint is not needed if you use any of the &quot;File::*&quot; Constraints, as they all make the same check as this Constraint does.</p> <h2>LIMITATIONS</h2>
<p>This can only verify that your CGI backend (CGI, Catalyst, CGI::Simple) thinks it was a file upload. If the user submits a filename which doesn't exist on their system, you will probably get a valid HTML::FormFu::Upload object, with a valid filehandle, but no Content-Length. This Constraint would still see this as a valid uploaded file - if you want to ensure that you get a file with content, instead use HTML::FormFu::Constraint::File::Size with min set to 1.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Constraint</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
