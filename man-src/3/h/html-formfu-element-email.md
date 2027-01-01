---
title: "HTML::FormFu::Element::Email(3)"
name: "html-formfu-element-email"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-email/"
description: "HTML::FormFu::Element::Email – HTML5 email form field"
---

<p>HTML::FormFu::Element::Email – HTML5 email form field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $element = $form-&gt;element( Email =&gt; 'foo' );
    # no need to add a separate Constraint::Email</code></pre><h2>DESCRIPTION</h2>
<p>HTML5 email form field which provides native client-side validation in modern browsers.</p>
<p>Creates an input field with &quot;&lt;type=&quot;email&quot;&quot;&gt;.</p>
<p>This element automatically adds an Email constraint, so you don't have to.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Input, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element.</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
