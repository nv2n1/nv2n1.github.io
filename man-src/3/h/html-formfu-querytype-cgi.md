---
title: "HTML::FormFu::QueryType::CGI(3)"
name: "html-formfu-querytype-cgi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-querytype-cgi/"
description: "HTML::FormFu::QueryType::CGI – uploaded file"
---

<p>HTML::FormFu::QueryType::CGI – uploaded file</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>METHODS</h2> <h3>headers</h3>
<p>As of HTML::FormFu version 0.02004, returns a HTTP::Headers object. - Previously returned a hashref of values.</p> <h3>filename</h3>
<p>Returns the browser-submitted filename of the local file.</p> <h3>fh</h3>
<p>Returns a read-only filehandle.</p> <h3>slurp</h3>
<p>Returns the contents of the uploaded file.</p> <h3>size</h3>
<p>A shortcut for &quot;$upload-&gt;headers-&gt;content_length&quot;.</p>
<p>Returns the size of the uploaded file in bytes.</p> <h3>type</h3>
<p>A shortcut for &quot;$upload-&gt;headers-&gt;content_type&quot;.</p>
<p>Returns the browser-submitted Content-Type of the uploaded file.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Upload</p>
<p>HTML::FormFu, HTML::FormFu::Element::File</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
