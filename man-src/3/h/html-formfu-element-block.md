---
title: "HTML::FormFu::Element::Block(3)"
name: "html-formfu-element-block"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element-block/"
description: "HTML::FormFu::Element::Block – Block element"
---

<p>HTML::FormFu::Element::Block – Block element</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Block
        elements:
          - type: Text
            name: foo
      - type: Block
        tag: span
        content: Whatever</code></pre><h2>DESCRIPTION</h2>
<p>Block element which may contain other elements.</p> <h2>METHODS</h2> <h3>tag</h3>
<p>Specifies which tag name should be used to render the block.</p>
<p>Default Value: 'div'</p> <h3>content</h3>
<p>If &quot;content&quot; is set, it is used as the block's contents, and any attached elements are ignored.</p> <h3>content_xml</h3>
<p>Arguments: $string</p>
<p>If you don't want the content to be XML-escaped, use the &quot;content_xml&quot; method instead of &quot;content&quot;.</p> <h3>content_loc</h3>
<p>Arguments: $localization_key</p>
<p>To set the content to a localized string, set &quot;content_loc&quot; to a key in your L10N file instead of using &quot;content&quot;.</p> <h3>elements</h3>
<p>See &quot;elements&quot; in HTML::FormFu for details.</p> <h3>element</h3>
<p>See &quot;element&quot; in HTML::FormFu for details.</p> <h3>deflators</h3>
<p>See &quot;deflators&quot; in HTML::FormFu for details.</p> <h3>deflator</h3>
<p>See &quot;deflator&quot; in HTML::FormFu for details.</p> <h3>filters</h3>
<p>See &quot;filters&quot; in HTML::FormFu for details.</p> <h3>filter</h3>
<p>See &quot;filter&quot; in HTML::FormFu for details.</p> <h3>constraints</h3>
<p>See &quot;constraints&quot; in HTML::FormFu for details.</p> <h3>constraint</h3>
<p>See &quot;constraint&quot; in HTML::FormFu for details.</p> <h3>inflators</h3>
<p>See &quot;inflators&quot; in HTML::FormFu for details.</p> <h3>inflator</h3>
<p>See &quot;inflator&quot; in HTML::FormFu for details.</p> <h3>validators</h3>
<p>See &quot;validators&quot; in HTML::FormFu for details.</p> <h3>validator</h3>
<p>See &quot;validator&quot; in HTML::FormFu for details.</p> <h3>transformers</h3>
<p>See &quot;transformers&quot; in HTML::FormFu for details.</p> <h3>transformer</h3>
<p>See &quot;transformer&quot; in HTML::FormFu for details.</p> <h3>auto_datalist_id</h3>
<p>See &quot;auto_datalist_id&quot; in HTML::FormFu for details.</p> <h2>CSS CLASSES</h2> <h3>auto_id</h3>
<p>See &quot;auto_id&quot; in HTML::FormFu for details.</p> <h3>auto_block_id</h3>
<p>Arguments: [$string]</p>
<p>If set, the Block will be given an auto-generated id attribute, if it doesn't have one already.</p>
<p>The following character substitution will be performed: %f will be replaced by $form-&gt;id, %r will be replaced by $block-&gt;repeatable_count.</p>
<p>Default Value: not defined</p>
<p>Unlike most other auto_* methods, this is not an 'inherited accessor'.</p> <h3>auto_label</h3>
<p>See &quot;auto_label&quot; in HTML::FormFu for details.</p> <h3>auto_error_field_class</h3>
<p>See &quot;auto_error_field_class&quot; in HTML::FormFu for details.</p> <h3>auto_error_class</h3>
<p>See &quot;auto_error_class&quot; in HTML::FormFu for details.</p> <h3>auto_error_message</h3>
<p>See &quot;auto_error_message&quot; in HTML::FormFu for details.</p> <h3>auto_constraint_class</h3>
<p>See &quot;auto_constraint_class&quot; in HTML::FormFu for details.</p> <h3>auto_inflator_class</h3>
<p>See &quot;auto_inflator_class&quot; in HTML::FormFu for details.</p> <h3>auto_validator_class</h3>
<p>See &quot;auto_validator_class&quot; in HTML::FormFu for details.</p> <h3>auto_transformer_class</h3>
<p>See &quot;auto_transformer_class&quot; in HTML::FormFu for details.</p> <h3>default_args</h3>
<p>See &quot;default_args&quot; in HTML::FormFu for details.</p> <h2>RENDERING</h2> <h3>start</h3> <h3>end</h3> <h2>INTROSPECTION</h2> <h3>get_elements</h3>
<p>See &quot;get_elements&quot; in HTML::FormFu for details.</p> <h3>get_element</h3>
<p>See &quot;get_element&quot; in HTML::FormFu for details.</p> <h3>get_all_elements</h3>
<p>See &quot;get_all_elements&quot; in HTML::FormFu for details.</p> <h3>get_fields</h3>
<p>See &quot;get_fields&quot; in HTML::FormFu for details.</p> <h3>get_field</h3>
<p>See &quot;get_field&quot; in HTML::FormFu for details.</p> <h3>get_deflators</h3>
<p>See &quot;get_deflators&quot; in HTML::FormFu for details.</p> <h3>get_deflator</h3>
<p>See &quot;get_deflator&quot; in HTML::FormFu for details.</p> <h3>get_filters</h3>
<p>See &quot;get_filters&quot; in HTML::FormFu for details.</p> <h3>get_filter</h3>
<p>See &quot;get_filter&quot; in HTML::FormFu for details.</p> <h3>get_constraints</h3>
<p>See &quot;get_constraints&quot; in HTML::FormFu for details.</p> <h3>get_constraint</h3>
<p>See &quot;get_constraint&quot; in HTML::FormFu for details.</p> <h3>get_inflators</h3>
<p>See &quot;get_inflators&quot; in HTML::FormFu for details.</p> <h3>get_inflator</h3>
<p>See &quot;get_inflator&quot; in HTML::FormFu for details.</p> <h3>get_validators</h3>
<p>See &quot;get_validators&quot; in HTML::FormFu for details.</p> <h3>get_validator</h3>
<p>See &quot;get_validator&quot; in HTML::FormFu for details.</p> <h3>get_transformers</h3>
<p>See &quot;get_transformers&quot; in HTML::FormFu for details.</p> <h3>get_transformer</h3>
<p>See &quot;get_transformer&quot; in HTML::FormFu for details.</p> <h3>get_errors</h3>
<p>See &quot;get_errors&quot; in HTML::FormFu for details.</p> <h3>clear_errors</h3>
<p>See &quot;clear_errors&quot; in HTML::FormFu for details.</p> <h2>SEE ALSO</h2>
<p>Base-class for HTML::FormFu::Element::Fieldset.</p>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>REMOVED METHODS</h2> <h3>element_defaults</h3>
<p>Has been removed; use &quot;default_args&quot; instead.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
