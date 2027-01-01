---
title: "HTML::FormFu::Element::Fieldset(3)"
name: "html-formfu-element-fieldset"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-fieldset/"
description: "HTML::FormFu::Element::Fieldset – Fieldset element"
---

<p>HTML::FormFu::Element::Fieldset – Fieldset element</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    my $fs = $form-&gt;element( Fieldset =&gt; 'address' );</code></pre><h2>DESCRIPTION</h2>
<p>Fieldset element.</p> <h2>METHODS</h2> <h3>legend</h3>
<p>If &quot;legend&quot; is set, it is used as the fieldset's legend</p> <h3>legend_loc</h3>
<p>Arguments: $localization_key</p>
<p>To set the legend to a localized string, set &quot;legend_loc&quot; to a key in your L10N file instead of using &quot;legend&quot;.</p> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element::Block, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
