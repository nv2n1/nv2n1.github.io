---
title: "HTML::FormFu::Role::Element::Input(3)"
name: "html-formfu-role-element-input"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-role-element-input/"
description: "HTML::FormFu::Role::Element::Input – Role for input fields"
---

<p>HTML::FormFu::Role::Element::Input – Role for input fields</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Base-class for HTML::FormFu::Element::Button, HTML::FormFu::Element::Checkbox, HTML::FormFu::Element::File, HTML::FormFu::Element::Hidden, HTML::FormFu::Element::Password, HTML::FormFu::Element::Radio, HTML::FormFu::Element::Text.</p> <h2>METHODS</h2> <h3>datalist_options</h3>
<p>Arguments: none</p>
<p>Arguments: \@options</p>
<p>Use either &quot;datalist_options&quot; or &quot;datalist_values&quot; to generate a HTML5-compatible &quot;datalist&quot; group of &quot;option&quot; tags. This will be associated with the &quot;input&quot; element via a &quot;list&quot; attribute on the &quot;input&quot; tag.</p>
<p>The &quot;datalist&quot; ID attribute <b>must</b> be set using either &quot;datalist_id&quot; or &quot;auto_datalist_id&quot;.</p>

<pre>    ---
    elements:
      - type: Text
        name: foo
        options:
          - [ 01, January ]
          - [ 02, February ]
          - [ 03, March ]
          - [ 04, April ]
</pre>
<p>The syntax is similar to &quot;options&quot; in HTML::FormFu::Role::Element::Group, except hash-ref items only accept &quot;value&quot; and &quot;label&quot; keys (and their variants).</p>
<p>If passed no arguments, it returns an arrayref of the currently set datalist options.</p>
<p>Its arguments must be an array-ref of items. Each item may be an array ref of the form &quot;[ $value, $label ]&quot; or a hash-ref of the form &quot;{ value =&gt; $value, label =&gt; $label }&quot;.</p>
<p>When using the hash-ref construct, the &quot;label_xml&quot; and &quot;label_loc&quot; variants of &quot;label&quot; are supported, as are the &quot;value_xml&quot; and &quot;value_loc&quot; variants of &quot;value&quot;.</p> <h3>datalist_values</h3>
<p>Arguments: \@values</p>

<pre>    ---
    elements:
      - type: Radiogroup
        name: foo
        values:
          - jan
          - feb
          - mar
          - apr
</pre>
<p>A more concise alternative to &quot;datalist_options&quot;.</p>
<p>Its arguments must be an array-ref of values. The labels used are the result of ucfirst($value).</p> <h3>datalist_id</h3>
<p>Arguments: [$string]</p>
<p>Sets the &quot;datalist&quot; ID attribute, and automatically sets this &quot;input&quot; element's &quot;list&quot; ID to the same.</p>
<p>Either &quot;datalist_id&quot; or &quot;auto_datalist_id&quot; is required, if either &quot;datalist_options&quot; or &quot;datalist_values&quot; are set.</p> <h3>auto_datalist_id</h3>
<p>See &quot;auto_datalist_id&quot; in HTML::FormFu for details.</p> <h2>ATTRIBUTE ACCESSORS</h2>
<p>Get / set input attributes directly with these methods.</p>
<p>Arguments: [$string]</p>
<p>Return Value: $string</p> <h3>alt</h3> <h3>autocomplete</h3> <h3>checked</h3> <h3>maxlength</h3> <h3>pattern</h3> <h3>placeholder</h3> <h3>size</h3> <h2>BOOLEAN ATTRIBUTE ACCESSORS</h2>
<p>Arguments: [$bool]</p>
<p>Return Value: $self Return Value: $string Return Value: undef</p>
<p>Get / set boolean XHTML attributes such as &quot;required=&quot;required&quot;&quot;.</p>
<p>If given any true argument, the attribute value will be set equal to the attribute key name. E.g. &quot;$element-&gt;required(1)&quot; will set the attribute &quot;required=&quot;required&quot;&quot;.</p>
<p>If given a false argument, the attribute key will be deleted.</p>
<p>When used as a setter, the return value is $self to allow chaining.</p> <h3>autofocus</h3> <h3>multiple</h3> <h3>required</h3> <h2>SEE ALSO</h2>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Role::Element::Field, HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
