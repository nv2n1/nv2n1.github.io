---
title: "HTML::FormFu::Element::Password(3)"
name: "html-formfu-element-password"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-password/"
description: "HTML::FormFu::Element::Password – Password form field"
---

<p>HTML::FormFu::Element::Password – Password form field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $element = $form-&gt;element( Password =&gt; 'foo' );</code></pre><h2>DESCRIPTION</h2>
<p>Password form field.</p> <h2>METHODS</h2> <h3>render_value</h3>
<p>Normally, when a form is redisplayed because of errors, password fields lose their values, requiring the user to retype it.</p>
<p>If &quot;render_value&quot; is true, password fields won't lose their value.</p>
<p>Default value: false</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Input, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
