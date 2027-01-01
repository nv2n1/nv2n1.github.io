---
title: "HTML::FormFu::QueryType::Catalyst(3)"
name: "html-formfu-querytype-catalyst"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-querytype-catalyst/"
description: "HTML::FormFu::QueryType::Catalyst – uploaded file"
---

<p>HTML::FormFu::QueryType::Catalyst – uploaded file</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>If you use Catalyst::Controller::HTML::FormFu, it will automatically set &quot;query_type&quot; in HTML::FormFu to &quot;Catalyst&quot;.</p> <h2>METHODS</h2> <h3>headers</h3> <h3>filename</h3> <h3>fh</h3> <h3>slurp</h3> <h3>basename</h3> <h3>size</h3> <h3>tempname</h3> <h3>type</h3> <h2>REMOVED METHODS</h2> <h3>catalyst_upload</h3>
<p>We no longer keep a reference to the Catalyst::Request::Upload object, as it was causing issues under HTML::FormFu::MultiForm after the Catalyst 5.8 move to Moose.</p> <h3>copy_to</h3>
<p>Because &quot;catalyst_upload&quot; has been removed, we can no-longer call this Catalyst::Request::Upload method.</p> <h3>link_to</h3>
<p>Because &quot;catalyst_upload&quot; has been removed, we can no-longer call this Catalyst::Request::Upload method.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Upload</p>
<p>HTML::FormFu, HTML::FormFu::Element::File</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
