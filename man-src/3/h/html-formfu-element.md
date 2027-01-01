---
title: "HTML::FormFu::Element(3)"
name: "html-formfu-element"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-element/"
description: "HTML::FormFu::Element – Element Base Class"
---

<p>HTML::FormFu::Element – Element Base Class</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>SYNOPSIS</h2>
<pre><code>    ---
    elements:
      - type: Text
        name: username
        constraints:
          - type: Required
      - type: Password
        name: password
        constraints:
          - type: Required
          - type: Equal
            others: repeat-password
      - type: Password
        name: repeat-password
      - type: Submit</code></pre><h2>DESCRIPTION</h2>
<p>Elements are the basic building block of all forms. Elements may be logical form-fields, blocks such as &quot;div&quot;s and &quot;fieldset&quot;s, non-blocks such as &quot;hr&quot;s and other special elements such as tables.</p>
<p>For simple, automatic handling of fieldsets see the &quot;auto_fieldset&quot; in HTML::FormFu setting.</p>
<p>See &quot;deflators&quot; in HTML::FormFu for details of Deflators.</p>
<p>See &quot;FORM LOGIC AND VALIDATION&quot; in HTML::FormFu for details of Filters, Constraints, Inflators, Validators and Transformers.</p> <h2>METHODS</h2> <h3>name</h3>
<p>For field element, this value is used as the &quot;name&quot; attribute which the field's value is associated with.</p>
<p>For all elements, the &quot;name&quot; value can be useful for identifying and retrieving specific elements.</p> <h3>is_field</h3>
<p>Return Value: boolean</p>
<p>Returns &quot;true&quot; or &quot;false&quot; depending on whether the element is a logical form-field.</p>
<p>This is used by &quot;get_fields&quot; in HTML::FormFu.</p> <h2>BUILDING AN ELEMENT</h2> <h3>load_config_file</h3>
<p>Arguments: $filename</p>
<p>Arguments: \@filenames</p>
<p>Populate an element using a config file:</p>

<pre>    ---
    elements:
      - type: Block
        load_config_file: 'elements.yml'
</pre>
<p>See &quot;load_config_file&quot; in HTML::FormFu for further details.</p> <h3>load_config_filestem</h3>
<p>Arguments: $filestem</p>
<p>Arguments: \@filestems</p>
<p>Like &quot;load_config_file&quot;, but you shouldn't include the file extension in the passed string. This allows you to change your config-file type, without having to change the code that loads the files.</p> <h3>config_file_path</h3>
<p>Arguments: $directory_name</p>
<p>&quot;config_file_path&quot; defines where configuration files will be searched for, if an absolute path is not given to &quot;load_config_file&quot;.</p>
<p>Default Value: not defined</p>
<p>This method is a special 'inherited accessor', which means it can be set on the form, a block element or a single element. When the value is read, if no value is defined it automatically traverses the element's hierarchy of parents, through any block elements and up to the form, searching for a defined value.</p> <h3>config_callback</h3>
<p>See &quot;config_callback&quot; in HTML::FormFu for details.</p> <h3>populate</h3>
<p>See &quot;populate&quot; in HTML::FormFu for details.</p> <h3>stash</h3>
<p>See &quot;stash&quot; in HTML::FormFu for details.</p> <h3>type</h3>
<p>Returns the &quot;type&quot; argument originally used to create the element.</p> <h2>CHANGING DEFAULT BEHAVIOUR</h2> <h3>render_processed_value</h3>
<p>See &quot;render_processed_value&quot; in HTML::FormFu for details.</p> <h3>force_errors</h3>
<p>See &quot;force_errors&quot; in HTML::FormFu for details.</p> <h2>ELEMENT ATTRIBUTES</h2>
<p>See specific element types for which tag attributes are added to.</p> <h3>attributes</h3> <h3>attrs</h3>
<p>Arguments: [%attributes]</p>
<p>Arguments: [\%attributes]</p>
<p>Return Value: $form</p>
<p>See &quot;attributes&quot; in HTML::FormFu for details.</p>
<p>&quot;attrs&quot; is an alias for &quot;attributes&quot;.</p> <h3>attributes_xml</h3> <h3>attrs_xml</h3>
<p>See &quot;attributes_xml&quot; in HTML::FormFu for details.</p>
<p>&quot;attrs_xml&quot; is an alias for &quot;attributes_xml&quot;.</p> <h3>add_attributes</h3> <h3>add_attrs</h3>
<p>Arguments: [%attributes]</p>
<p>Arguments: [\%attributes]</p>
<p>Return Value: $form</p>
<p>See &quot;add_attributes&quot; in HTML::FormFu for details.</p>
<p>&quot;add_attrs&quot; is an alias for &quot;add_attributes&quot;.</p> <h3>add_attributes_xml</h3> <h3>add_attrs_xml</h3>
<p>See &quot;add_attributes_xml&quot; in HTML::FormFu for details.</p>
<p>&quot;add_attrs_xml&quot; is an alias for &quot;add_attributes_xml&quot;.</p> <h3>del_attributes</h3> <h3>del_attrs</h3>
<p>Arguments: [%attributes]</p>
<p>Arguments: [\%attributes]</p>
<p>Return Value: $form</p>
<p>See &quot;del_attributes&quot; in HTML::FormFu for details.</p>
<p>&quot;del_attrs&quot; is an alias for &quot;del_attributes&quot;.</p> <h3>del_attributes_xml</h3> <h3>del_attrs_xml</h3>
<p>See &quot;del_attributes_xml&quot; in HTML::FormFu for details.</p>
<p>&quot;del_attrs_xml&quot; is an alias for &quot;del_attributes_xml&quot;.</p>
<p>The following methods are shortcuts for accessing &quot;attributes&quot; keys.</p> <h3>id</h3>
<p>Arguments: [$id]</p>
<p>Return Value: $id</p>
<p>Get or set the element's DOM id.</p>
<p>Default Value: none</p> <h2>MODEL / DATABASE INTERACTION</h2>
<p>See HTML::FormFu::Model for further details and available models.</p> <h3>model_config</h3>
<p>Arguments: \%config</p> <h2>RENDERING</h2> <h3>filename</h3>
<p>This value identifies which template file should be used by &quot;render&quot; to render the element.</p> <h3>prepare_id</h3>
<p>Arguments: $render</p>
<p>See &quot;prepare_id&quot; in HTML::FormFu::Role::Element::Field for details.</p> <h3>prepare_attrs</h3>
<p>Arguments: $render</p>
<p>See &quot;prepare_attrs&quot; in HTML::FormFu::Role::Element::Field for details.</p> <h3>render</h3>
<p>Return Value: $string</p> <h2>INTROSPECTION</h2> <h3>parent</h3>
<p>Returns the block element or form object that this element is attached to.</p> <h3>get_parent</h3>
<p>Arguments: \%options</p>

<pre>    my $repeatable = $field-&gt;get_parent({ type =&gt; 'Repeatable' });
</pre>
<p>Traverses the parent hierarchy, returning the first parent that matches the supplied options.</p> <h3>form</h3>
<p>Returns the HTML::FormFu object that the constraint's field is attached to.</p> <h3>clone</h3>
<p>See &quot;clone&quot; in HTML::FormFu for details.</p> <h2>ADVANCED CUSTOMISATION</h2> <h3>tt_args</h3>
<p>See &quot;tt_args&quot; in HTML::FormFu for details.</p> <h3>render_method</h3>
<p>See &quot;render_method&quot; in HTML::FormFu for details.</p> <h2>CORE FORM FIELDS</h2>
<dl> 
<dt>HTML::FormFu::Element::Button</dt> 
 
<dt>HTML::FormFu::Element::Checkbox</dt> 
 
<dt>HTML::FormFu::Element::Checkboxgroup</dt> 
 
<dt>HTML::FormFu::Element::ComboBox</dt> 
 
<dt>HTML::FormFu::Element::ContentButton</dt> 
 
<dt>HTML::FormFu::Element::Date</dt> 
 
<dt>HTML::FormFu::Element::Email</dt> 
 
<dt>HTML::FormFu::Element::File</dt> 
 
<dt>HTML::FormFu::Element::Hidden</dt> 
 
<dt>HTML::FormFu::Element::Image</dt> 
 
<dt>HTML::FormFu::Element::Number</dt> 
 
<dt>HTML::FormFu::Element::Password</dt> 
 
<dt>HTML::FormFu::Element::Radio</dt> 
 
<dt>HTML::FormFu::Element::Radiogroup</dt> 
 
<dt>HTML::FormFu::Element::Reset</dt> 
 
<dt>HTML::FormFu::Element::Select</dt> 
 
<dt>HTML::FormFu::Element::Submit</dt> 
 
<dt>HTML::FormFu::Element::Textarea</dt> 
 
<dt>HTML::FormFu::Element::Text</dt> 
 
<dt>HTML::FormFu::Element::URL</dt> 

</dl> <h2>OTHER CORE ELEMENTS</h2>
<dl> 
<dt>HTML::FormFu::Element::Blank</dt> 
 
<dt>HTML::FormFu::Element::Block</dt> 
 
<dt>HTML::FormFu::Element::Fieldset</dt> 
 
<dt>HTML::FormFu::Element::Hr</dt> 
 
<dt>HTML::FormFu::Element::Label</dt> 
 
<dt>HTML::FormFu::Element::Multi</dt> 
 
<dt>HTML::FormFu::Element::Repeatable</dt> 
 
<dt>HTML::FormFu::Element::SimpleTable</dt> 
 
<dt>HTML::FormFu::Element::Src</dt> 

</dl> <h2>ELEMENT BASE CLASSES</h2>
<p>The following are base classes for other elements, and generally needn't be used directly.</p>
<dl> 
<dt>HTML::FormFu::Role::Element::Field</dt> 
 
<dt>HTML::FormFu::Role::Element::Group</dt> 
 
<dt>HTML::FormFu::Role::Element::Input</dt> 
 
<dt>HTML::FormFu::Element::_MultiElement</dt> 
 
<dt>HTML::FormFu::Element::_MultiSelect</dt> 
 
<dt>HTML::FormFu::Element::_MultiText</dt> 
 
<dt>HTML::FormFu::Role::Element::NonBlock</dt> 

</dl> <h2>REMOVED METHODS</h2> <h3>db</h3>
<p>Has been removed; use &quot;default_args&quot; instead.</p> <h2>AUTHOR</h2>
<p>Carl Franks, &quot;cfranks@cpan.org&quot;</p> <h2>LICENSE</h2>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
