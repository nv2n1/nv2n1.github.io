---
title: "HTML::FormFu::Element::File(3)"
name: "html-formfu-element-file"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-file/"
description: "HTML::FormFu::Element::File – File upload form field"
---

<p>HTML::FormFu::Element::File – File upload form field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      type: File
      name: photo
    my $photo = $form-&gt;param('photo');
    my $blob = $photo-&gt;slurp;</code></pre><h2>DESCRIPTION</h2>
<p>File upload form field.</p>
<p>See the documentation relevant to the query_type you're using:</p>
<dl> 
<dt>HTML::FormFu::QueryType::CGI</dt> 
 
<dt>HTML::FormFu::QueryType::Catalyst</dt> 
 
<dt>HTML::FormFu::QueryType::CGI::Simple</dt> 

</dl>  <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Input, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
