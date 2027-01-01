---
title: "HTML::FormHandler::Manual::Rendering(3)"
name: "html-formhandler-manual-rendering"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-rendering/"
description: "HTML::FormHandler::Manual::Rendering – how to render with FormHandler"
---

<p>HTML::FormHandler::Manual::Rendering – how to render with FormHandler</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Rendering can be done in many different ways, from forms rendered entirely in templates with no information from FormHandler (except possibly the fill-in-the-form values) to forms that are completely rendered by FormHandler.</p><h2>DESCRIPTION</h2>
<p>For most situations, something in between hand-built and completely generated will probably be the best solution. For admin forms that don't need a lot of styling or special HTML, FormHandler's automatic rendering may be appropriate. FormHandler rendering may also be a good solution if you have enough forms that putting time into creating rendering widgets and themes is worthwhile.</p>
<p>The automatic rendering is also useful when developing a new form. You can get an idea of what it looks like, and then customize it.</p>
<p>Another situation in which FormHandler rendering may be useful is when the form is complex enough that working in Perl is a better idea than putting lots of logic into templates.</p>
<p>All of the rendering is designed to be easily replaced with elements of your own, or to be replaced entirely. You can create your own rendering 'widgets' and load them into the fields by designating the directory in the 'widget_name_space'. You could also create a completely separate renderer that's a separate object or class that takes a form object, or a role that is applied to your form.</p>
<p>Note that unless you set 'no_widgets' in the form, the rendering roles are automatically applied. You don't need to include anything else, unless you want to use a different renderer.</p> <h3>Mostly templates</h3>
<p>The names of your fields must match the names of your FormHandler fields. If you use compound fields, you must use the FormHandler naming convention.</p>
<p>Form used in examples:</p>

<pre>    package MyApp::Form::Example;
    use HTML::FormHandler::Moose;
    extends 'HTML::FormHandler';
    has_field 'foo';
    has_field 'bar';
    has_field 'save' =&gt; ( type =&gt; 'Submit' );
</pre>
<p>If you have existing forms in templates or just prefer them, you can use the 'fill-in-form' values provided with the form's 'fif' function.</p>

<pre>    my $form = MyApp::Form::Example-&gt;new;
    $form-&gt;process( params =&gt; $params );
    $c-&gt;stash( fif =&gt; $form-&gt;fif );
    ...
    &lt;form id=&quot;myform&quot; action=&quot;/edit/example&quot; method=&quot;post&quot;&gt;
    &lt;label&gt;Foo&lt;/label&gt;
    &lt;input id=&quot;foo&quot; name=&quot;foo&quot; value=&quot;[% fif.foo %]&quot;&gt;
    &lt;label&gt;Bar&lt;/label&gt;
    &lt;input id=&quot;bar&quot; name=&quot;bar&quot; value=&quot;[% fif.bar %]&quot;&gt;
    &lt;input type=&quot;submit&quot; name=&quot;submit&quot; value=&quot;Save&quot;&gt;
    &lt;/form&gt;
</pre>
<p>If you are looking for an easy way to get your fields to line up in an evenly spaced manner, all uniformly aligned, and to do so without using templates or tables, you can externally style the default FormHandler output with the following CSS rule (not supported in internet explorer 6).</p>
<p>*<i>This above is useful for simple forms. Complex forms with fieldsets and other extra features</i> *<i>will require further styling of the HTML. The following rule is also HTML 5 compatible.</i></p>

<pre>   form#id_of_your_form div div label, form#id_of_your_form div div input {
      float: left;
      display: inline-block;
      width: 40%
   } /* make sure the parent element is sized appropriately.  700px is a good width */
</pre>
<p>Going a little bit farther in using FormHandler rendering, you can render each of the fields individually, using 'render' or 'renderx':</p>

<pre>     &lt;form id=&quot;myform&quot; action=&quot;/edit/example&quot; method=&quot;post&quot;&gt;
     &lt;fieldset&gt;&lt;legend&gt;My Foo&lt;/legend&gt;
     [% form.field('foo').render %]
     &lt;/fieldset&gt;
     [% form.field('bar').renderx(element_class =&gt; 'cb33')  %]
     [% form.field('save').render %]
     &lt;/form&gt;
</pre>
<p>If you don't want the wrappers, use a widget_wrapper of 'None'.</p>

<pre>    has '+widget_wrapper' =&gt; ( default =&gt; 'None' );
</pre>
<p>Then you can provide the HTML in which the form elements are embedded:</p>

<pre>    &lt;div class=&quot;my_class&quot;&gt;
    [% form.field('foo').render %]
    &lt;/div&gt;
    &lt;div class=&quot;another_class&quot;&gt;
    [% form.field('bar').renderx(element_class =&gt; 'cb33')  %]
    &lt;/div&gt;
</pre>
<p>You can also use the 'render_element' or 'render_elementx' methodx, if you want to leave the wrapper in place, but sometimes render 'bare' html elements:</p>

<pre>    &lt;div class=&quot;my_class&quot;&gt;
    [% form.field('foo').render_element %]
    &lt;/div&gt;
    &lt;div class=&quot;my_class&quot;&gt;
    [% form.field('foo').render_elementx(element_class =&gt; 'cb33') %]
    &lt;/div&gt;
</pre>
<p>If you wish to loop through the fields yourself, use the 'sorted_fields' method, since it skips inactive fields and handles the 'order' attribute.</p>
<p>A set of Template Toolkit templates is also provided in the 'share' directory. There are individual templates for each 'widget', such as a checkbox, and there is also an all-in-one template that includes blocks for the various 'widgets'. If you want to use these templates you can just copy them to your template directory and specify the form template in your controller.</p>
<p>See also HTML::FormHandler::Manual::Templates.</p> <h3>Automatic rendering</h3>
<p>If you take all the defaults, you can simply render a form with &quot;$form-&gt;render&quot;.</p>

<pre>    [% form.render %]
    or
    [% form.renderx( form_element_class =&gt; ['xxx'] ) %]
</pre>
<p>This uses the HTML::FormHandler::Widget::Form::Simple role, which is applied to the form by default. You can use a different form rendering role by including it using 'with':</p>

<pre>    with 'HTML::FormHandler::Widget::Form::Table';
    has '+widget_wrapper' =&gt; ( default =&gt; 'Table' );
</pre>
<p>For the 'Table' form widget, you will also need to set the matching Table widget_wrapper.</p>
<p>A widget role, providing the 'render' method, and a widget wrapper role, providing the 'wrap_field' method, are applied to each field when the form is built. Each field has a default widget, but you can change that by setting 'widget' to a different widget role:</p>

<pre>    has_field 'foxy' =&gt; ( widget =&gt; 'MyWidget', widget_wrapper =&gt; 'MyWrapper' );
</pre>
<p>Often if you need custom rendering what you need to provide is a custom widget_wrapper. The 'widgets' render only the input elements, and that often doesn't need to be changed. If you have standard HTML that is used when rendering forms, making custom widget_wrappers is often the way to go.</p>
<p>Default widget roles are found in the HTML::FormHandler::Widget directory, in the 'Field', 'Form', and 'Wrapper subdirectories. The name space used to look for the widget roles can be specified on a form or field basis by setting 'widget_name_space' to an arrayref of name spaces:</p>

<pre>   has '+widget_name_space' =&gt; ( default =&gt; sub { ['MyApp::Form::Widget' ] } );
</pre>
<p>For the above widget ('MyWidget') and widget_name_space, you need to have a package named 'MyApp::Form::Widget::Field::MyWidget'.</p>
<p>The HTML::FormHandler::Widget name space is always searched as the last name space. This means that you can set up an application or form specific set of widgets. Widgets in a widget directory (specified in widget_name_space) are located in either a 'Field', 'Wrapper', or 'Form' subdirectory. (Blocks are in a 'Blocks' subdirectory.)</p>
<p>You can also create an 'all-in-one' type rendering role, using HTML::FormHandler::Render::Simple as a basis. It used the method name 'render_field' on the form ( &quot;$form-&gt;render_field('field_name')&quot; ) instead of the 'render' method on the field.</p>
<p>In addition to the 'Simple' wrapper, there is a 'Bootstrap' wrapper which creates HTML formatted to use the Twitter Bootstrap 2.0 CSS. There's also a sample &quot;theme&quot;, HTML::FormHandler::Widget::Theme::Bootstrap, which is a role that sets the widget_wrapper to 'Bootstrap', and provides Bootstrap-type formatting of the form error message.</p>
<p>There are a lot of different settings that control the rendering. Some of them are attributes in the form or field, and some of them are set using the 'tags' hashref in the field or the 'form_tags' hashref in the form.</p>
<p>You can make your own copy of an existing wrapper and add features to it. However, there are so many different ways to render the HTML around a field, that it's very difficult to handle more than a short list of standard presentations in one 'wrapper'. It may be better to make a number of more atomic widget wrappers and use those rather than complicate the already fairly complicated &quot;Simple&quot; and &quot;Bootstrap&quot; wrappers more.</p> <h3>HTML attributes</h3>
<p>Arbitrary HTML attributes on form elements (such as 'input' elements) can be specified with 'element_attr' on the field. You can also set attributes for the label with 'label_attr' and attributes for the wrapper with 'wrapper_attr'. The 'class' attributes are handled separately, and are arrayrefs (element_class, wrapper_class, label_class):</p>

<pre>    has_field 'foo' =&gt; ( wrapper_class =&gt; ['form', 'special' ] );
</pre>
<p>See the documentation on &quot;Attributes_for_creating_HTML&quot; in HTML::FormHandler::Field.</p> <h3>Form settings</h3>
<dl> 
<dt>widget_wrapper</dt> 
<dd>The short name of the rendering wrapper widget to be applied to the fields. When the fields are constructed this is merged into fields that do not already set a widget wrapper.</dd> 
<dt>do_form_wrapper</dt> 
<dd>Flag set with 'sub build_do_form_wrapper{ 1 }'. Default is no form wrapper.</dd> 
<dt>form_tags</dt> 
<dd>Hashref of various tags used in rendering code. See the documentation for HTML::FormHandler::Widget::Form::Simple.</dd> 
<dt>form_element_attr</dt> 
<dd>Hashref of arbitrary HTML attributes to be included in the form element.  <pre>   sub build_form_element_attr { [ ... ] }
    </pre> </dd> 
<dt>form_element_class</dt> 
<dd>Arrayref of classes to be included in the form element.  <pre>   form_element_class =&gt; ['hfh', 'admin']
   -- or in your class --
   sub build_form_element_class { ['hfh', 'admin'] }
    </pre> <p>The above class would produce a form element:</p>  <pre>   &lt;form id=&quot;myform&quot; method=&quot;post&quot; class=&quot;hfh admin&quot;&gt;
    </pre> </dd> 
<dt>form_wrapper_attr</dt> 
<dd>Hashref of arbitrary HTML attributes to be included in the form wrapper  <pre>   sub build_form_wrapper_attr { { name =&gt; 'formname' } }
    </pre> </dd>
</dl> <h3>Form messages</h3>
<p>Some messages are rendered at the top of the form (inside the form tag) by the 'render_form_messages' method, which is implemented in HTML::FormHandler::Widget::Form::Simple and HTML::FormHandler::Widget::Theme::BootstrapFormMessages (which is included by the Bootstrap theme).</p>
<p>There are three types of form messages: 'error_message', 'success_message', and 'info_message'. The 'error_message' and 'success_message' are set inside the form:</p>

<pre>    has '+success_message' =&gt; ( default =&gt; 'Form successfully submitted' );
    has '+error_message' =&gt; ( default =&gt; 'There were errors in your form.' );
</pre>
<p>And then are displayed after the form is validated.</p>
<p>The 'info_message' is cleared out when a form is re-processed, and so would normally be set on the process call, or between new &amp; process.</p>

<pre>    $form-&gt;process( params =&gt; {}, info_message =&gt; 'Fill in the form' );
</pre> <h3>Field settings</h3>
<pre>    has_field 'foo' =&gt; ( widget =&gt; 'MyWidget', widget_wrapper =&gt; 'SpecialWrapper',
        element_attr =&gt; { placeholder =&gt; 'enter a foo' }, element_class =&gt; 'important',
        wrapper_class =&gt; ['label'], label_class =&gt; ['major'],
        tags =&gt; { wrapper_tag =&gt; 'fieldset' } );
</pre>
<dl> 
<dt>widget</dt> 
<dd>Short name of the rendering widget for this field.</dd> 
<dt>widget_wrapper</dt> 
<dd>Short name of the wrapping widget for this field.</dd> 
<dt>do_wrapper</dt> 
<dd>Flag that indicates whether or not the 'wrapper' should be rendered.</dd> 
<dt>do_label</dt> 
<dd>Flag that indicates whether or not a label should be rendered.</dd> 
<dt>element_attr</dt> 
<dd>Hashref of arbitrary HTML attributes to include in the element. Note that this does not include the 'id' and 'type' attributes, which are handled separately. The 'id' can be changed with the field's 'id' attribute.</dd> 
<dt>element_class</dt> 
<dd>Arrayref of classes to include in the element.</dd> 
<dt>wrapper_attr</dt> 
<dd>Hashref of arbitrary HTML attributes to include in the wrapper.</dd> 
<dt>wrapper_class</dt> 
<dd>Arrayref of classes to include in the wrapper.</dd> 
<dt>label_attr</dt> 
<dd>Hashref of arbitrary HTML attributes to include in the label.</dd> 
<dt>label_class</dt> 
<dd>Arrayref of classes to include in the label.</dd> 
<dt>build_id_method</dt> 
<dd>Coderef to construct the 'id'. Useful if your javascript needs a different format for the 'id'.</dd> 
<dt>build_label_method</dt> 
<dd>Coderef to construct the label.</dd> 
<dt>wrap_label_method</dt> 
<dd>Coderef to wrap the label. Used by the Simple and Bootstrap wrappers. Useful if your label contains HTML or a link. You must do your own localization and filtering if you use a 'wrap_label' method.</dd>
</dl> <h3>html_attributes callback</h3>
<p>The form has an 'html_attributes' callback which can be used to customize, localize, or modify the various attributes when used. Types: element, wrapper, label, form_element, form_wrapper, checkbox_label</p>

<pre>   sub html_attributes {
       my ( $self, $obj, $type, $attrs, $result ) = @_;
       # obj is either form or field
       $attrs-&gt;{class} = 'label' if $type eq 'label';
       $attrs-&gt;{placeholder} = $self-&gt;_localize($attrs-&gt;{placeholder})
           if exists $attrs-&gt;{placeholder};
       return $attrs;
   }
</pre>
<p>This callback is called in the methods that wrap the various '_attr' attributes, i.e. element_attributes, label_attributes, wrapper_attributes, form_element_attributes, form_wrapper_attributes.</p> <h3>Field tags</h3>
<p>The 'tags' are settings and strings which may vary by the particular widget that implements them. The best place to look for documentation on them is in the field widget, field wrapper, and form widgets that you are using. The 'tags' allow customizing rendering behavior on a per-field basis. FormHandler has a number of flags/settings that it uses; you can add your own for your custom rendering code.</p>

<pre>    wrapper_tag    -- the tag to use in the wrapper, default 'div'
    label_tag      -- tag to use for label (default 'label')
    label_after    -- string to append to label, for example ': ' to append a colon
</pre>
<p>Tags can be used to switch the Simple wrapper from divs to using paragraphs instead, or to add a colon in label formatting:</p>

<pre>   has_field 'my_field' =&gt; (
       tags =&gt; {wrapper_tag =&gt; 'p', label_after =&gt; ': '  } );
</pre>
<p>Most of the tags are implemented by the 'wrapper' widget, so see that documentation for more details: HTML::FormHandler::Widget::Wrapper::Simple, HTML::FormHandler::Widget::Wrapper::Bootstrap.</p>
<p><i>Tag types</i></p>
<p>The 'get_tag' method will check for these three types of tags and perform the appropriate action.</p>
<dl> 
<dt>String</dt> 
<dd>Standard, most common type of value for a tag.  <pre>    has_field 'bar' =&gt; ( tags =&gt; { before_element =&gt; '&lt;span&gt;...&lt;/span&gt;' } );
    </pre> <p>Some tags are true/false also:</p>  <pre>    has_field 'foo' =&gt; ( type =&gt; 'CheckBox',
        tags =&gt; { no_wrapped_label =&gt; 1 } );
    </pre> </dd> 
<dt>CodeRef</dt> 
<dd>You can supply a coderef to a tag, and it will be executed as a method on the field. This is useful for localization or other sorts of runtime changes.  <pre>    has_field 'bar' =&gt; ( tags =&gt; { before_element =&gt; \&amp;bar_element } );
    sub bar_element {
        my $self = shift; # $self is the 'bar' field
        return '&lt;div&gt;In a Sub&lt;/div&gt;';
    }
    </pre> </dd> 
<dt>Block</dt> 
<dd>You can supply a block by giving a string that consists of a '%' followed by the block name:  <pre>    has_block 'comment' =&gt; ( tag =&gt; 'a', content =&gt; 'This is a comment from a block',
        class =&gt; ['comment' ] );
    has_field 'foo' =&gt; ( tags =&gt; { before_element =&gt; '%comment' } );
    </pre> </dd>
</dl>
<p><i>Tags and other settings for all fields</i></p>
<p>Tags can be set for all fields in the form by using a 'build_update_subfields' sub, or 'widget_tags'. The 'update_subfields' hashref takes general-purpose keys 'all', 'by_flag' (compound, repeatable, contains), and 'by_type'. You can also set specific field attributes by using the field name as a key. For example, if you don't want errors to be displayed next to the fields, you need to set the 'no_errors' tag:</p>

<pre>   sub build_update_subfields {{
       all =&gt; { tags =&gt; { no_errors =&gt; 1 }, wrapper_class =&gt; ['myapp'] },
       by_type =&gt; { Text =&gt; { element_class =&gt; ['text'] } },
       by_flag =&gt; { compound =&gt; { do_wrapper =&gt; 1 } },
       foo =&gt; { label =&gt; 'My Foo' },
   }}
   -- or --
   '+widget_tags' =&gt; ( default =&gt; sub { { no_errors =&gt; 1 } } );
</pre>
<p>The 'widget_tags' attribute only handles the 'tags' hashref, so if you also want to set classes or attributes, then build_update_subfields is more useful. You can also use 'build_update_subfields' in a custom compound field class.</p>
<p>If you have defaults that are set in 'build_update_subfields' in a base class, in order to use hashrefs from both base and current classes, you will need to merge the hashes:</p>

<pre>    use HTML::FormHandler::Merge ('merge');
    sub build_update_subfields {
        my $self = shift;
        my $new = { all =&gt; { tags =&gt; { wrapper_tag =&gt; 'p' } } };
        return merge( $new, $self-&gt;next::method(@_) );
    }
</pre>
<p>In a role you would have to do the equivalent with an 'around' method modifier.</p>
<p><i>Repeatable field instances</i></p>
<p>The repeatable field instances are constructed internally, so it's trickier to set things like wrapper tags. There are two ways to do it, using the 'init_contains' attribute on the repeatable field, and using the 'update_subfields' builder:</p>

<pre>    has_field 'records' =&gt; ( type =&gt; 'Repeatable', num_when_empty =&gt; 2,
        init_contains =&gt; { tags =&gt; { wrapper_tag =&gt; 'fieldset' } } );
    -- or --
    sub build_update_subfields { { by_flag =&gt; {
        contains =&gt; { tags =&gt; { wrapper_tag =&gt; 'fieldset' }}}}}
</pre>
<p>The 'build_update_subfields' option is mainly useful if you have multiple repeatable fields that you want to set, or if you want defaults in a base class.</p>
<p><i>widget and widget_wrapper set to 'None'</i></p>
<p>If you want to implement the 'render' method in a custom field, you can set 'widget' to 'None' and no widget will be applied. Setting the 'widget_wrapper' to 'None' will apply the 'None' wrapper, which simply returns the widget rendering.</p>
<p><i>Error messages</i></p>
<p>The default is currently to display error messages next to the rendered fields, if you're doing &quot;$form-&gt;render&quot;. If you don't want messages next to fields, you can set the 'no_errors' tag, as discussed in the section on 'Tags and other settings...'.</p>
<p>Note that the 'None' widget wrapper, since it doesn't render anything except the form element (input, select, etc), will not render errors next to the field. Setting the 'do_wrapper' and 'do_label' flags to 0 will still render errors.</p> <h3>Blocks</h3>
<p>When rendering, FormHandler loops through the sorted fields in the form and executes the 'render' method on each field. Fields in FormHandler forms, particularly those that interface with a database, are usually structured in a way that matches the data structure. This doesn't always fit with the way that you want to display the form.</p>
<p>'Blocks' provide an alternative way of structuring the display. A 'block' is a fairly basic object that contains a 'render' method. The standard block class, HTML::FormHandler::Widget::Block, has Moose attributes to set the HTML tag, the label, the classes, etc, plus a 'render_list' which contains the names of a list of fields or other blocks to render.</p>
<p>Here is the definition of a fieldset block that contains two fields:</p>

<pre>   has_field 'foo';
   has_field 'bar';
   has_block 'first_fset' =&gt; ( tag =&gt; 'fieldset, label =&gt; 'Two Fields',
       render_list =&gt; ['foo', 'bar'] );
</pre>
<p>The 'first_fset' block will render like this:</p>

<pre>    &lt;fieldset&gt;&lt;legend&gt;Two Fields&lt;/legend&gt;
        &lt;div&gt;
           &lt;label&gt;Foo&lt;/label&gt;
           &lt;input type=&quot;text&quot; name=&quot;foo&quot; id=&quot;foo&quot; value=&quot;&quot; /&gt;
        &lt;div&gt;
        &lt;div&gt;
           &lt;label&gt;Bar&lt;/label&gt;
           &lt;input type=&quot;text&quot; name=&quot;bar&quot; id=&quot;bar&quot; value=&quot;&quot; /&gt;
        &lt;div&gt;
    &lt;/fieldset&gt;
</pre>
<p>You can also provide a method to 'build' the block's render list</p>

<pre>   has_block 'first_fset' =&gt; ( tag =&gt; 'fieldset, label =&gt; 'Two Fields',
       build_render_list_method =&gt; \&amp;build_render_list_first_fset );
   sub build_render_list_first_fset { ['foo', 'bar'] }
</pre>
<p>In order to actually get this block to be used when you render with &quot;$form-&gt;render&quot;, you need to supply a 'render_list' on the form level:</p>

<pre>   sub build_render_list { ['first_fset', 'submit_btn'] }
</pre>
<p>You could also render it with &quot;$form-&gt;block('first_fset')-&gt;render&quot;.</p>
<p>Blocks should be located in a widget name space, in a 'Block' directory, or else the name should be prefixed with a '+'.</p>

<pre>    has '+widget_name_space' =&gt; ( default =&gt; sub { ['MyApp::Form::Widget'] };
    has_block 'first' =&gt; ( type =&gt; 'MyBlock', ... );
</pre>
<p>The 'MyBlock' above will be found in 'MyApp::Form::Widget::Block::MyBlock'.</p>

<pre>    has_block 'intro' =&gt; ( type =&gt; '+MyApp::Form::Component::Intro' );
</pre>
<p>A block can inherit from HTML::FormHandler::Widget::Block, but it doesn't have to. At a minimum it must provide 'new' and 'render' methods. If no 'type' is specified, the block is created from the HTML::FormHandler::Widget::Block package.</p>
<p>The following package provides a functional block:</p>

<pre>    package MyApp::Component::Section;
    sub new {
        my ( $class, %args ) = @_;
        return bless \%args, $class;
    }
    sub form {
        my $self = shift;
        return $self-&gt;{form};
    }
    sub render {
        return
        '&lt;div class=&quot;intro&quot;&gt;
          &lt;h3&gt;Please enter the relevant details&lt;/h3&gt;
        &lt;/div&gt;';
    }
    1;
</pre>
<p>When a form is rendered, it will either loop through all of the sorted_fields OR loop through the fields and blocks listed in the 'render_list'. A render_list can contain a mix of fields and blocks.</p>
<p>Note that you must be rendering with widgets to use block rendering.</p> <h3>Twitter Bootstrap 2.0 rendering</h3>
<p>The main component of Bootstrap rendering is HTML::FormHandler::Widget::Wrapper::Bootstrap. It produces the standard Bootstrap-style HTML such as:</p>

<pre>    &lt;div class=&quot;control-group&quot;&gt;
      &lt;label class=&quot;control-label&quot; for=&quot;input01&quot;&gt;Text input&lt;/label&gt;
      &lt;div class=&quot;controls&quot;&gt;
        &lt;input type=&quot;text&quot; class=&quot;input-xlarge&quot; id=&quot;input01&quot; name=&quot;input01&quot; value=&quot;&quot; /&gt;
      &lt;/div&gt;
    &lt;/div&gt;
</pre>
<p>These are the standard 'control' blocks for Bootstrap vertical and horizontal forms. You can apply this wrapper to all of your fields by setting the widget_wrapper in the form:</p>

<pre>   has '+widget_wrapper' =&gt; ( default =&gt; 'Bootstrap' );
</pre>
<p>There is also a sample &quot;theme&quot;: HTML::FormHandler::Widget::Theme::Bootstrap. It sets the widget_wrapper for you and provides a 'render_form_messages' method to render a success/error messages section.</p>
<p>There are a couple of examples in the t/bootstrap directory of Bootstrap inline and search forms, which don't use exactly the same kind of control HTML.</p>
<p>You can always copy the existing wrapper and add your own features, with settings provided by the 'tags' hashref.</p> <h3>Rendering themes</h3>
<p>Many of the flags and settings necessary for rendering can now be moved out into a role. Whether you want to do that or not is a matter of style and preference. The advantage is that it leaves the form class itself cleaner and easier to read. The disadvantage is that your settings come from more different places.</p>
<p>Here's an example of a form rendering 'theme', taken from the t/bootstrap/basic.t test:</p>

<pre>    package MyApp::Form::Basic::Theme;
    use Moose::Role;
    # make a wrapper around the form
    sub build_do_form_wrapper {1}
    # set the class for the form wrapper
    sub build_form_wrapper_class { ['span9'] }
    # set the class for the form element
    sub build_form_element_class { ['well'] }
    # set various rendering tags
    sub build_form_tags {
        {   wrapper_tag =&gt; 'div',
            before =&gt; qq{&lt;div class=&quot;row&quot;&gt;&lt;div class=&quot;span3&quot;&gt;&lt;p&gt;With v2.0, we have
               lighter and smarter defaults for form styles. No extra markup, just
               form controls.&lt;/p&gt;&lt;/div&gt;\n},
            after =&gt; '&lt;/div&gt;',
        }
    }
    # the settings in 'build_update_subfields' are merged with the field
    # definitions before they are constructed
    sub build_update_subfields {{
       # all fields have a label but no wrapper
       all =&gt; { do_wrapper =&gt; 0, do_label =&gt; 1 },
       # set the element class, a placeholder in element_attr
       foo =&gt; { element_class =&gt; ['span3'],
           element_attr =&gt; { placeholder =&gt; 'Type something…' },
           tags =&gt; { after_element =&gt;
              qq{\n&lt;span class=&quot;help-inline&quot;&gt;Associated help text!&lt;/span&gt;} } },
       bar =&gt; { option_label =&gt; 'Check me out',
          label_class =&gt; ['checkbox'], do_label =&gt; 0 },
       submit_btn =&gt; { element_class =&gt; ['btn'] },
    }}
</pre>
<p>Note that the value 'all' key in the update_subfields hashref will be merged into the attributes used when building all of the fields.</p> <h3>Rendering fields</h3>
<p>The default for most fields is a 'div' wrapper and a label. If you don't want the wrapper, set &quot;do_wrapper =&gt; 0&quot;. If you don't want the label, set &quot;do_label =&gt; 0&quot;.</p>
<p>Checkboxes are most complicated, in that the default is to have two labels. The outer label, the one that's in the same place as the label for other input elements, is set with &quot;label =&gt; '...'&quot;. The inner label, which is the equivalent of the &quot;label =&gt; '...'&quot; in the options array used for selects and checkbox groups, is set with &quot;option_label =&gt; '...'&quot;. There are a number of other 'tags' to control the presentation. See HTML::FormHandler::Widget::Field::Checkbox for more information, and t/render/checkbox.t for examples.</p>
<p>Some fields by default do not render a label: Button, Submit, Reset, ButtonTag. If you do want a label with these fields, you must set the 'do_label' flag to 1:</p>

<pre>   has_field 'foo' ( type =&gt; 'Button', do_label =&gt; 1 );
</pre>
<p>Select fields are also fairly complicated. They can be rendered with the 'Select', 'RadioGroup', and 'CheckboxGroup' widgets. Option groups are also supported. See HTML::FormHandler::Field::Select;</p> <h3>Rendering labels</h3>
<p>A 'standard' label is built in the field if you don't supply one. The label can be provided in the field definition:</p>

<pre>    has_field 'foo' =&gt; ( label =&gt; 'My Foo' );
</pre>
<p>You can also provide a method to 'build' the label:</p>

<pre>    has_field 'foo' =&gt; ( build_label_method =&gt; \&amp;build_label );
    sub build_label {
        my $self = shift; # field method
        return '...';
    }
</pre>
<p>And a method to 'wrap' the label (used by the Simple and Bootstrap wrappers):</p>

<pre>    has_field 'foo' =&gt; ( label =&gt; 'My Foo', wrap_label_method =&gt; \&amp;wrap_label );
    sub wrap_label {
        my ( $self, $label ) = @_;
        # or: my $label = $self-&gt;label;
        return qq{&lt;a href=&quot;...&quot;&gt;$label&lt;/a&gt;};
    }
</pre>
<p>This is particularly useful for creating labels that have links or other HTML. The 'wrap_label_method' does no filtering or localization, so you must do that yourself in the method if you need it.</p> <h3>Rendering filter</h3>
<p>The base field class has a 'render_filter' attribute which is a coderef used to clean the values used to fill in the form for Render::Simple and the Widgets, and for some of the labels.. The default filter changes quote, ampersand, &lt;, and &gt; to the equivalent html entities. If you wish to use some other sort of filtering, you can use the 'render_filter' method in your form, or set a coderef on individual field objects. A 'render_filter' function in your form will be used by all fields. Setting it for a field will just be for that field.</p>

<pre>    sub render_filter {
        my $string = shift;
        $string =~ s/my/MY/g; # perform some kind of transformation
        return $string;
    }
    -- or --
    has_field 'foo' =&gt; ( render_filter =&gt; sub { ... } );
</pre>
<p>The filter is called in Render::Simple and in the widgets with &quot;$self-&gt;html_filter( $fif )&quot; or &quot;$field-&gt;html_filter( $fif )&quot;.</p>
<p>If you want to turn off the filter for a particular field, you can set it to a sub that just returns the value:</p>

<pre>    has_field 'bar' =&gt; ( render_filter =&gt; sub { shift } );
</pre>
<p>If you want a label that is unfiltered, see 'wrap_label_method'.</p> <h2>Special rendering pseudo-fields</h2>
<p>Also see HTML::FormHandler::Widget::Block. Blocks may be a better solution than pseudo-fields (i.e. fields that aren't actual form elements).</p>
<p>Various 'tags' used for rendering can also be used for similar purposes.</p> <h3>NonEditable</h3>
<p>Like a Bootstrap 'non_editable' field. Displays the field's value as a span.</p>

<pre>    has_field 'non_edit' =&gt; ( type =&gt; 'NonEditable', value =&gt; 'This is a Test' );
</pre> <h3>Display</h3>
<p>HTML::FormHandler::Field::Display</p>
<p>You can supply an HTML string to this field, to be displayed directly. There is no 'value' associated with this field; it's a field for rendering only. The HTML string can be built with a form or field method.</p>
<p>Blocks or tags will often be a better solution.</p> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
