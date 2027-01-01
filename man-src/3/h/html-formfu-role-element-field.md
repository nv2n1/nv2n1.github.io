---
title: "HTML::FormFu::Role::Element::Field(3)"
name: "html-formfu-role-element-field"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-role-element-field/"
description: "HTML::FormFu::Role::Element::Field – Role for all form-field elements"
---

<p>HTML::FormFu::Role::Element::Field – Role for all form-field elements</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Base-class for all form-field elements.</p> <h2>METHODS</h2> <h3>default</h3>
<p>Set the form-field's default value.</p>
<p>Is an output accessor.</p> <h3>value</h3>
<p>For most fields, &quot;value&quot; is an alias for &quot;default&quot;.</p>
<p>For the HTML::FormFu::Element::Checkbox and HTML::FormFu::Element::Radio elements, &quot;value&quot; sets what the value of the field will be if it is checked or selected. If the &quot;default&quot; is the same as the &quot;value&quot;, then the field will be checked or selected when rendered.</p>
<p>For the HTML::FormFu::Element::Radiogroup and HTML::FormFu::Element::Select elements, the &quot;value&quot; is ignored: values or options provides the equivalent function.</p>
<p>Is an output accessor.</p> <h3>non_param</h3>
<p>Arguments: bool</p>
<p>Default Value: false</p>
<p>If true, values for this field are never returned by &quot;params&quot; in HTML::FormFu, &quot;param&quot; in HTML::FormFu and &quot;valid&quot; in HTML::FormFu.</p>
<p>This is useful for Submit buttons, when you only use its value as an indicator</p> <h3>placeholder</h3>
<p>Sets the HTML5 attribute &quot;placeholder&quot; to the specified value.</p>
<p>Is an output accessor.</p> <h3>javascript</h3>
<p>Arguments: [$javascript]</p>
<p>If set, the contents will be rendered within a &quot;script&quot; tag, within the field's container.</p> <h3>retain_default</h3>
<p>If &quot;retain_default&quot; is true and the form was submitted, but the field didn't have a value submitted, then when the form is redisplayed to the user the field will have its value set to its default value, rather than the usual behaviour of having an empty value.</p>
<p>Default Value: &quot;false&quot;</p> <h3>force_default</h3>
<p>If &quot;force_default&quot; is true and the form was submitted, and the field has a default/value set, then when the form is redisplayed to the user the field will have its value set to its default value.</p>
<p>If the default value is being changed after FormFu-&gt;process is being called the later default value is respected for rendering, *but* nevertheless the input value doesn't respect that, it will remain the first value.</p>
<p>Default Value: &quot;false&quot;</p> <h3>default_empty_value</h3>
<p>Designed for use by Checkbox fields. Normally if a checkbox is not checked, no value is submitted for that field. If &quot;default_empty_value&quot; is true, the Checkbox field is given an empty value during process. Please note that, with this setting, the checkbox gets an EMPTY value (as opposed to no value at all without enabling it), NOT the default value assigned to the element (if any).</p>
<p>Default Value: &quot;false&quot;</p> <h3>repeatable_count</h3>
<p>Only available for fields attached to a Repeatable element, after $repeatable-&gt;repeat($count) has been called.</p>
<p>The value is inherited from &quot;repeatable_count&quot; in HTML::FormFu::Element::Repeatable.</p> <h3>clone</h3>
<p>See &quot;clone&quot; in HTML::FormFu for details.</p> <h3>deflators</h3>
<p>See &quot;deflators&quot; in HTML::FormFu for details.</p> <h3>deflator</h3>
<p>See &quot;deflator&quot; in HTML::FormFu for details.</p> <h3>auto_datalist_id</h3>
<p>Arguments: [$string]</p>
<p>If any Input element had a datalist, but does not have &quot;datalist_id&quot; in HTML::FormFu::Role::Element::Input set, &quot;auto_datalist_id&quot; is used to generate the datalist id.</p>
<p>The following character substitution will be performed: %f will be replaced by $form-&gt;id, %n will be replaced by $field-&gt;name, %r will be replaced by $block-&gt;repeatable_count.</p>
<p>Is an inheriting accessor.</p> <h2>FORM LOGIC AND VALIDATION</h2> <h3>filters</h3>
<p>See &quot;filters&quot; in HTML::FormFu for details.</p> <h3>filter</h3>
<p>See &quot;filter&quot; in HTML::FormFu for details.</p> <h3>constraints</h3>
<p>See &quot;constraints&quot; in HTML::FormFu for details.</p> <h3>constraint</h3>
<p>See &quot;constraint&quot; in HTML::FormFu for details.</p> <h3>inflators</h3>
<p>See &quot;inflators&quot; in HTML::FormFu for details.</p> <h3>inflator</h3>
<p>See &quot;inflator&quot; in HTML::FormFu for details.</p> <h3>validators</h3>
<p>See &quot;validators&quot; in HTML::FormFu for details.</p> <h3>validator</h3>
<p>See &quot;validator&quot; in HTML::FormFu for details.</p> <h3>transformers</h3>
<p>See &quot;transformers&quot; in HTML::FormFu for details.</p> <h3>transformer</h3>
<p>See &quot;transformer&quot; in HTML::FormFu for details.</p> <h2>CUSTOMIZING GENERATED MARKUP</h2>
<p>Each field is, by default, wrapped in a container. Each container may also contain a label, a comment, and after an invalid submission may contain 1 or more error messages.</p>
<p>Example of generated form:</p>

<pre>    1   &lt;form action=&quot;&quot; method=&quot;post&quot;&gt;
    2       &lt;div class=&quot;has-errors&quot;&gt;    # container
    3           &lt;ul class=&quot;errors&quot;&gt;     # error container
    4               &lt;li&gt;                # error message
    5                   This field must contain an email address
    6               &lt;/li&gt;
    7           &lt;/li&gt;
    8           &lt;label&gt;Foo&lt;/label&gt;      # label
    9           &lt;input name=&quot;foo&quot; type=&quot;text&quot; value=&quot;example.com&quot; /&gt;
    10          &lt;span class=&quot;comment&quot;&gt;  # comment
    11              This is Foo
    12          &lt;/span&gt;
    13      &lt;/div&gt;
    14  &lt;/form&gt;
    # Line 2 starts the 'container' - by default a DIV.
    # Line 2 starts an error container, which may contain 1 or more error
             messages - in this case, a unordered list (UL).
    # Line 4 starts a single error message - in this case, a list item (LI).
    # Line 8 shows a 'label'.
    # Line 9 shows the field's 'input' tag.
    # Lines 10 starts a 'comment'.
</pre>
<p>To re-order the various parts of each form (label, input, errors, etc) and arbitrary extra tags, see the layout method.</p> <h3>CONTAINER</h3>
<p><i>container_tag</i></p>
<p>Default value: 'div'</p>
<p>The container wrapping each entire field, any label, comment, and errors.</p>
<p><i>container_attributes</i></p>
<p>Attributes added to the container tag.</p>
<p>Is an attribute accessor.</p>
<p><i>auto_container_class</i></p>
<p>Default Value: '%t'</p>
<p>If set, then the container of each field will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_container_label_class</i></p>
<p>Default Value: 'label'</p>
<p>If set, and if the field has a label, the container will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_container_comment_class</i></p>
<p>Default Value: '%t'</p>
<p>If set, and if the field has a comment, the container will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_container_error_class</i></p>
<p>Default Value: 'error'</p>
<p>If set, then the container of each field with an error will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_container_per_error_class</i></p>
<p>Default Value: 'error_%s_%t'</p>
<p>If set, then the container of each field with an error will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n, %t, %s.</p>
<p>Is an inheriting accessor.</p> <h3>FORM FIELD</h3>
<p><i>auto_id</i></p>
<p>If set, then the field will be given an id attribute, if it doesn't have one already.</p>
<p>E.g., setting &quot;$form-&gt;auto_id('%n')&quot; will make each field have an ID the same as the field's name. This makes our form config simpler, and ensures we don't need to manually update IDs if any field names are changed.</p>
<p>Supports substitutions: %f, %n, %r.</p>
<p>Is an inheriting accessor.</p> <h3>LABEL</h3>
<p><i>label</i></p>
<p>Set a label to communicate the purpose of the form-field to the user.</p>
<p>Is an output accessor.</p>
<p><i>auto_label</i></p>
<p>If label isn't already set, the value of &quot;auto_label&quot; is passed through localize to generate a label.</p>
<p>Supports substitutions: %f, %n.</p>
<p>The generated string will be passed to &quot;localize&quot; to create the label.</p>
<p>Is an inheriting accessor.</p>
<p><i>label_tag</i></p>
<p>Default value: 'label' (except Checkboxgroup)</p>
<p>Default value: 'legend' (only Checkboxgroup)</p>
<p>Set which tag is used to wrap a label.</p>
<p>Is an inheriting accessor.</p>
<p><i>label_attributes</i></p>
<p>Attributes added to the label container.</p>
<p>Is an attribute accessor.</p> <h3>COMMENT</h3>
<p><i>comment</i></p>
<p>Set a comment to be displayed along with the form-field.</p>
<p>Is an output accessor.</p>
<p><i>comment_attributes</i></p>
<p>Attributes added to the comment container.</p>
<p>Is an attribute accessor.</p>
<p><i>auto_comment_class</i></p>
<p>Default Value: '%t'</p>
<p>If set, and if the field has a comment, the comment tag will be given a class-name based on the given pattern.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p> <h3>ERROR CONTAINER</h3>
<p><i>error_container_tag</i></p>
<p>If set, and if the field has any errors, a container of this type is wrapped around all of the field error messages.</p>

<pre>    # Example - this would wrap each individual error in a 'li' tag,
    # with a single 'ul' tag wrapped around all the errors.
    element:
      name: foo
      error_container_tag: ul
      error_tag: li
</pre>
<p>Is an inheriting accessor.</p>
<p><i>error_container_attributes</i></p>
<p>Set attributes on the container-tag, if &quot;error_container_tag&quot; is set.</p>
<p>Is an attribute accessor.</p>
<p><i>auto_error_container_class</i></p>
<p>Add a class-name to the error container.</p>
<p>Supports substitutions: %f, %n.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_error_container_per_error_class</i></p>
<p>Add a class-name to the error container for each error on that field.</p>
<p>Supports substitutions: %f, %n, %t, %s.</p>
<p>Is an inheriting accessor.</p> <h3>ERROR MESSAGES</h3>
<p><i>error_tag</i></p>
<p>Default value: 'span'</p>
<p>Sets the tag used to wrap each individual error message.</p>
<p>Defaults to &quot;span&quot;.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_error_message</i></p>
<p>Default Value: 'form_%s_%t'</p>
<p>If set, then each error will be given an auto-generated message, if it doesn't have one already.</p>
<p>The generated string will be passed to &quot;localize&quot; to create the message.</p>
<p>For example, a Required constraint will return the string &quot;form_constraint_required&quot;. Under the default localization behaviour, the appropriate message for &quot;form_constraint_required&quot; will be used from the default I18N package.</p>
<p>Supports substitutions: %f, %n, %t, %s.</p>
<p>Is an inheriting accessor.</p>
<p><i>error_attributes</i></p>
<p>Set attributes on the tag of each error message.</p>
<p>Is an attribute accessor.</p>
<p><i>auto_error_field_class</i></p>
<p>Upon error, add a class name firectly to the field tag (e.g. &quot;input&quot;, &quot;select&quot; tag).</p>
<p>Supports substitutions: %f, %n.</p>
<p><i>auto_error_class</i></p>
<p>Default Value: 'error_%s_%t'</p>
<p>Add a class-name to the tag of each error message.</p>
<p>Supports substitutions: %f, %n, %t, %s.</p>
<p>Is an inheriting accessor.</p> <h3>PROCESSOR CLASSES</h3>
<p><i>auto_constraint_class</i></p>
<p>Add a class-name to the container tag, for each constraint added to the field.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_inflator_class</i></p>
<p>Add a class-name to the container tag, for each inflator added to the field.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_validator_class</i></p>
<p>Add a class-name to the container tag, for each validator added to the field.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p>
<p><i>auto_transformer_class</i></p>
<p>Add a class-name to the container tag, for each transformer added to the field.</p>
<p>Supports substitutions: %f, %n, %t.</p>
<p>Is an inheriting accessor.</p> <h3>REORDERING FIELD COMPONENTS</h3> <h3>layout</h3>
<p>Specify the order that each sub-part of the element should appear in the rendered markup.</p>

<pre>    # Default Value
    $element-&gt;layout( [
        'errors',
        'label',
        'field',
        'comment',
        'javascript',
    ] );
</pre>
<p>Example: Move the form field (the input tag or equivalent) inside the label tag, after the label text. Remove the comment - this will now never be rendered.</p>

<pre>    # YAML config
    layout:
      - errors
      - label:
          - label_text
          - field
      - javascript
    # prettified example of rendered markup
    &lt;div&gt;
        &lt;span&gt;This field is required.&lt;/span&gt;
        &lt;label&gt;
            Foo
            &lt;input name=&quot;foo&quot; type=&quot;text&quot; /&gt;
        &lt;/label&gt;
    &lt;/div&gt;
</pre>
<p>Example: Don't wrap the label text inside it's usual tag. Insert the form field (the input tag or equivalent) inside an arbitrary extra tag.</p>

<pre>    # YAML config
    layout:
      - errors
      - label_text
      -
        div:
          attributes:
            class: xxx
          content: field
      - comment
      - javascript
    # prettified example of rendered markup
    &lt;div&gt;
        &lt;span&gt;This field is required.&lt;/span&gt;
        Foo
        &lt;div class=&quot;xxx&quot;&gt;
            &lt;input name=&quot;foo&quot; type=&quot;text&quot; /&gt;
        &lt;/div&gt;
    &lt;/div&gt;
</pre>
<p>The following elements override the default layout value:</p>
<dl> 
<dt>HTML::FormFu::Element::Checkboxgroup</dt> 
 
<dt>HTML::FormFu::Element::Hidden</dt> 

</dl>
<p><i>Specification</i></p>
<p>The layout method accepts an array-ref, hash-ref, or string argument.</p>
<p>The processing is recursive, so each item in an array-ref may be any value accepted by the layout method.</p>
<p>A hash-ref must contain a single key and value pair. If the hash key is the string &quot;label&quot;, it creates a &quot;label&quot; tag, using any previously defined LABEL customizations. This allows the label tag to contains other elements, such as the form field.</p>
<p>All other hash key values are asssumed to be an arbitrary block tag name. The value must be a hash-ref, and may contain one or both &quot;attributes&quot; or &quot;content&quot; keys.</p>
<p>Any &quot;attributes&quot; value must be a hash-ref, whose key/values are added to the block tag. No processing or expansion is done to the &quot;attributes&quot; hash-ref at all.</p>
<p>The &quot;content&quot; value may be anything accepted by the layout method.</p>
<p>The following strings are accepted:</p>
<dl> 
<dt>errors</dt> 
<dd>Renders the element error messages. <p>See ERROR CONTAINER and ERROR MESSAGES to customize the tags and attributes.</p> </dd> 
<dt>label</dt> 
<dd>Renders the element label. <p>See LABEL to customize the tag and attributes.</p> </dd> 
<dt>label_text</dt> 
<dd>Renders the element label text, without the usual label_tag.</dd> 
<dt>field</dt> 
<dd>Renders the form field control (an input tag, button, or other control).</dd> 
<dt>comment</dt> 
<dd>Renders the element comment. <p>See COMMENT to customize the tag and attributes.</p> </dd> 
<dt>javascript</dt> 
<dd>Renders a &quot;script&quot; tag containing any javascript.</dd>
</dl> <h3>multi_layout</h3>
<p>Specify the order that each sub-part of each element within a HTML::FormFu::Element::Multi should appear in the rendered markup.</p>

<pre>    # Default Value
    $element-&gt;multi_layout( [
        'label',
        'field',
    ] );
</pre>
<p>Example: Swap the label/field order. This is equivalent to the now-deprecated reverse_multi method.</p>

<pre>    # YAML config
    multi_layout:
      - field
      - label
</pre>
<p>The following elements override the default &quot;multi_layout&quot; value:</p>
<dl> 
<dt>HTML::FormFu::Element::Checkbox</dt> 

</dl> <h2>RENDERING</h2> <h3>field_filename</h3>
<p>The template filename to be used for just the form field - not including the display of any container, label, errors, etc.</p>
<p>Must be set by more specific field classes.</p> <h3>label_filename</h3>
<p>The template filename to be used to render the label.</p>
<p>Defaults to &quot;label&quot;.</p> <h2>ERROR HANDLING</h2> <h3>get_errors</h3>
<p>See &quot;get_errors&quot; in HTML::FormFu for details.</p> <h3>add_error</h3> <h3>clear_errors</h3>
<p>See &quot;clear_errors&quot; in HTML::FormFu for details.</p> <h2>INTROSPECTION</h2> <h3>get_deflators</h3>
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
<p>See &quot;clear_errors&quot; in HTML::FormFu for details.</p> <h2>DEPRECATED METHODS</h2>
<dl> 
<dt>reverse_single</dt> 
<dd>See layout instead.</dd> 
<dt>reverse_multi</dt> 
<dd>See multi_layout instead.</dd> 
<dt>errors_filename</dt> 
<dd>See layout_errors_filename instead.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Base-class for HTML::FormFu::Role::Element::Group, HTML::FormFu::Role::Element::Input, HTML::FormFu::Element::Multi, HTML::FormFu::Element::ContentButton, HTML::FormFu::Element::Textarea.</p>
<p>Is a sub-class of, and inherits methods from HTML::FormFu::Element</p>
<p>HTML::FormFu</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
