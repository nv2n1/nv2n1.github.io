---
title: "HTML::FormFu::Element::Multi(3)"
name: "html-formfu-element-multi"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-multi/"
description: "HTML::FormFu::Element::Multi – Combine multiple fields in a single element"
---

<p>HTML::FormFu::Element::Multi – Combine multiple fields in a single element</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $e = $form-&gt;element( Multi =&gt; 'foo' );</code></pre><h2>DESCRIPTION</h2>
<p>Combine multiple form fields in a single logical element.</p>
<p>Non-field elements cannot be added as children of the Multi element.</p> <h2>RENDERING NOTES</h2>
<p>If the Multi element is rendered with the default 'string' render-method, all child fields will be rendered with the 'string' render-method, regardless of their &quot;render_method&quot; in HTML::FormFu value.</p>
<p>Likewise, if the Multi element is rendered with the 'tt' render-method, all child fields will be rendered with the 'tt' render-method, regardless of their &quot;render_method&quot; in HTML::FormFu value.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
