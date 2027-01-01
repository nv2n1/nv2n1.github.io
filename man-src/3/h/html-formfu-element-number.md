---
title: "HTML::FormFu::Element::Number(3)"
name: "html-formfu-element-number"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-number/"
description: "HTML::FormFu::Element::Number – Number element with formatting"
---

<p>HTML::FormFu::Element::Number – Number element with formatting</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>  ---
  elements:
    - type: Number
      locale: de_DE
      precision: 2
      trailing_zeroes: 1</code></pre><h2>DESCRIPTION</h2>
<p>This element formats numbers according to the current locale. You can set this locale either by setting &quot;$form-&gt;locale&quot; or by setting the element's locale. If none of them is set the element uses the system's locale.</p> <h2>METHODS</h2> <h3>locale</h3>
<p>Set the locale for this element. The format of the number is chosen according to this locale.</p> <h3>precision</h3>
<p>Set the precision for the number. Defaults to 2.</p> <h3>trailing_zeroes</h3>
<p>If this is set to 1 the number has trailing zeroes. Defaults to 0.</p> <h3>CHANGED BEHAVIOUR AS OF VERSION 0.09011</h3>
<p>Previous to version 0.09011, this element generated an input field with &quot;type=&quot;number&quot;&quot; attribute which was not valid xhtml. Neither was the formatted numbers valid html5 - which expects the value to be a floating-point number. This element now generates a &quot;type=&quot;text&quot;&quot; attribute.</p> <h2>SEE ALSO</h2>
<p>HTML::FormFu::Deflator::FormatNumber</p>
<p>HTML::FormFu::Filter::FormatNumber</p>
<p>&quot;locale&quot; in HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Moritz Onken &quot; onken at houseofdesign.de &quot;</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
