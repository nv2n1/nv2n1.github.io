---
title: "HTML::FormFu::Element::URL(3)"
name: "html-formfu-element-url"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-url/"
description: "HTML::FormFu::Element::URL – HTML5 URL form field"
---

<p>HTML::FormFu::Element::URL – HTML5 URL form field</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $element = $form-&gt;element( URL =&gt; 'foo' );
    # no need to add a separate constraint</code></pre><h2>DESCRIPTION</h2>
<p>HTML5 URL form field which provides native client-side validation in modern browsers.</p>
<p>Creates an input field with &quot;&lt;type=&quot;url&quot;&quot;&gt;.</p>
<p>Also sets the &quot;pattern&quot; attribute to restrict the client-side validation to only our desired schemes (http and/or https).</p>
<p>This element automatically adds a Regex constraint, so you don't have to.</p>
<p>If neither &quot;http_only&quot; or &quot;https_only&quot; are set, the constraint allows any HTTP or HTTPS url.</p> <h2>METHODS</h2> <h3>http_only</h3> <h3>https_only</h3> <h3>message</h3>
<p>Arguments: $string</p>
<p>Set the error message on the Regex constraint which is automatically added.</p> <h3>message_xml</h3>
<p>Arguments: $string</p>
<p>If you don't want your error message to be XML-escaped, use the &quot;message_xml&quot; method instead of &quot;message&quot;.</p> <h3>message_loc</h3>
<p>Arguments: $localization_key</p>
<p>Set the error message using a L10N key.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Input, HTML::FormFu::Role::Element::Field, HTML::FormFu::Element.</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
