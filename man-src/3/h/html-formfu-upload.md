---
title: "HTML::FormFu::Upload(3)"
name: "html-formfu-upload"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-upload/"
description: "HTML::FormFu::Upload – uploaded file"
---

<p>HTML::FormFu::Upload – uploaded file</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>An instance is created for each uploaded file.</p>
<p>You will normally get an object of one of the following classes, which inherit from HTML::FormFu::Upload:</p>
<dl> 
<dt>HTML::FormFu::QueryType::CGI</dt> 
 
<dt>HTML::FormFu::QueryType::Catalyst</dt> 
 
<dt>HTML::FormFu::QueryType::CGI::Simple</dt> 

</dl> <h2>METHODS</h2> <h3>parent</h3>
<p>Returns the field object that the upload object is associated with.</p> <h3>form</h3>
<p>Returns the HTML::FormFu object that the upload object's field is attached to.</p> <h3>populate</h3>
<p>See &quot;populate&quot; in HTML::FormFu for details.</p> <h2>SEE ALSO</h2>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
