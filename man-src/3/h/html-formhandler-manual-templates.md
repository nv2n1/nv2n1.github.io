---
title: "HTML::FormHandler::Manual::Templates(3)"
name: "html-formhandler-manual-templates"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-manual-templates/"
description: "HTML::FormHandler::Manual::Templates – using templates"
---

<p>HTML::FormHandler::Manual::Templates – using templates</p> <h2>VERSION</h2>
<p>version 0.40068</p> <h2>SYNOPSIS</h2>
<p>Manual Index</p><p>Documentation on templates to use with HTML::FormHandler</p><h2>Using templates</h2>
<p>There is a FormHandler Template Toolkit rendering role at HTML::FormHandler::Render::WithTT, with a testcase in t/render_withtt.t. Normally, however, it probably won't make much sense to use both a TT parser in FormHandler, and a separate one for the &quot;complete&quot; templates, so the TT renderer is mainly useful for tests, or as an example of how to do TT rendering with HFH. You should create a template to render your form and then pass the template name and a template variable containing your form object to your templating or view engine, in whatever way you normally do that. If you want to use the 'process_attrs' function, you need to set that in your template variables too.</p>
<p>A common way of using FormHandler with templates is to use the template for layout, specifying the divs and spans and wrappers, and then use the form object to render just the input fields.</p>
<p>In your form:</p>

<pre>    has '+widget_wrapper' =&gt; ( default =&gt; 'None' );
</pre>
<p>In your Catalyst controller:</p>

<pre>    $c-&gt;stash( form =&gt; $form, template =&gt; 'form.tt' );
</pre>
<p>..or do the equivalent for your web framework/view.</p>
<p>In a form template (form.tt in the previous controller example):</p>

<pre>    &lt;form id=&quot;myform&quot; action=&quot;/myaction&quot; method=&quot;post&quot;&gt;
        &lt;div class=&quot;span9&quot;&gt;
            &lt;span class=&quot;label&quot;&gt;My Foo&lt;/span&gt;
            [% form.field('foo').render %]
        &lt;/div&gt;
        &lt;div class=&quot;span7&quot;&gt;[% form.field('bar').render %]&lt;/div&gt;
        [% form.field('save').render %]
    &lt;/form&gt;
</pre>
<p>However, you can also render entirely with templates. There are lots of different ways to set up templates. There are sample templates installed in FormHandler's 'share' directory. These templates are now organized more-or-less similarly to the widget roles, with 'field', 'wrapper', and 'form' directories, but many other organizations are possible.</p>
<p>There is also a template which combines the template rendering code into one file, 'share/templates/form/form_in_one.tt'. You can copy this template into your own TT directories, perhaps as form.tt, and then specify it as the template for your Catalyst actions. You can customize it by adding additional widget and widget_wrapper blocks, and then setting those in your field definitions.</p>
<p>Note that widget names usually are camelcased, like the Moose roles that implement them in the Widget directory. You may want to use the non-camelcased widget/wrapper names in your TT templates, using the &quot;$field-&gt;uwidget&quot; (un-camelcased widget name) and &quot;$field-&gt;twidget&quot; (un-camelcased widget name + '.tt') convenience methods. ('MySpecialWidget' is the equivalent of 'my_special_widget')</p>

<pre>   has_field 'my_field' =&gt; ( widget =&gt; 'MySpecialWidget' );
   has_field 'another_field' =&gt; ( widget =&gt; 'YetAnotherWidget' );
</pre>
<p>And include them in a generic template:</p>

<pre>   [% PROCESS widget/form_start.tt %]
   [% FOREACH f IN form.sorted_fields %]
      [% PROCESS widget/${f.twidget} %]
   [% END %]
   [% PROCESS widget/form_end.tt %]
</pre> <h2>Field attributes</h2>
<p>If you want to use the 'process_attrs' function to pull in HTML attributes for the input elements, wrappers, and labels, you would need to pass that function into your TT setup. See HTML::FormHandler::Render::WithTT for an example:</p>

<pre>    use HTML::FormHandler::Render::Util ('process_attrs');
    $c-&gt;stash( process_attrs =&gt; &amp;process_attrs ); # or add to TT vars in your view
    &lt;label [% process_attrs(f.label_attributes) %]for=&quot;[% f.html_name %]&quot;&gt;
    [% f.label %]: &lt;/label&gt;
    &lt;input type=&quot;[% f.input_type %]&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
    [% process_attrs(f.attributes) %] value=&quot;[% f.fif %]&quot;&gt;
</pre> <h2>Sample templates</h2>
<p>The following is copied from the provided share/templates/form/form_in_one.tt file, as an example. Note that some fields, like form actions of 'submit' &amp; 'reset', don't use the 'fif' value, but just the plain field value.</p>

<pre>    [% PROCESS form_start -%]
    &lt;div class=&quot;form_messages&quot;&gt;
    [% FOREACH err IN form.form_errors -%]
      &lt;span class=&quot;error_message&quot;&gt;[% err %]&lt;/span&gt;
    [% END -%]
    &lt;/div&gt;
    [% FOREACH f IN form.sorted_fields -%]
      [% WRAPPER &quot;wrapper_${f.uwrapper}&quot; -%][% PROCESS &quot;${f.uwidget}&quot; -%][% END -%]
    [% END -%]
    [% PROCESS form_end -%]
    [% BLOCK form_start -%]
    &lt;form[% process_attrs(form.attributes) %]&gt;
    [% END -%]
    [% BLOCK form_end -%]
    &lt;/form&gt;
    [% END -%]
    [% BLOCK button -%]
    &lt;input type=&quot;button&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
        [% process_attrs(f.attributes) %] value=&quot;[% f.value %]&quot; /&gt;
    [% END -%]
    [% BLOCK checkbox -%]
    &lt;input type=&quot;checkbox&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
       [% process_attrs(f.attributes) %] value=&quot;[% f.checkbox_value -%]&quot;
       [% IF f.fif == f.checkbox_value -%] checked=&quot;checked&quot;[% END ~%] /&gt;[%~ ~%]
    [% END -%]
    [% BLOCK checkbox_group -%]
    [% FOR option IN f.options -%]
      &lt;label class=&quot;checkbox&quot; for=&quot;[% f.name %].[% loop.index %]&quot;&gt;
      &lt;input type=&quot;checkbox&quot; value=&quot;[% option.value %]&quot; name=&quot;[% f.name %]&quot;
         id=&quot;[% f.name %].[% loop.index %]&quot;
         [% FOREACH selval IN f.fif -%]
           [% IF selval == option.value %] checked=&quot;checked&quot;[% END -%]
         [% END -%]&gt;
      [% option.label | html %]
      &lt;/label&gt;
    [% END -%]
    [% END -%]
    [% BLOCK compound -%]
    [% FOREACH sf IN f.sorted_fields -%]
      [% outerf = f; f = sf; -%]
      [% WRAPPER &quot;wrapper_${f.uwrapper}&quot; %][% PROCESS &quot;${f.uwidget}&quot; -%][% END -%]
      [% f = outerf -%]
    [% END -%]
    [% END -%]
    [% BLOCK hidden -%]
    &lt;input type=&quot;hidden&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
        [% process_attrs(f.attributes) %] value=&quot;[% f.fif %]&quot; /&gt;
    [% END -%]
    [% BLOCK password -%]
    &lt;input type=&quot;password&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
        [% process_attrs(f.attributes) %] value=&quot;[% f.fif %]&quot; /&gt;
    [% END -%]
    [% BLOCK radio_group -%]
    [% FOR option IN f.options -%]
      &lt;label for=&quot;[% f.id %].[% loop.index %]&quot;&gt;
      &lt;input type=&quot;radio&quot; value=&quot;[% option.value %]&quot; name=&quot;[% f.name %]&quot;
        id=&quot;[% f.id %].[% loop.index %]&quot;
        [% IF option.value == f.fif %] checked=&quot;checked&quot;[% END %] /&gt;
      [% option.label %]
      &lt;/label&gt;
    [% END -%]
    [% END -%]
    [% BLOCK repeatable -%]
    [% FOREACH rf IN f.sorted_fields -%]
      [% outerrf = f; f = rf; -%]
      [% WRAPPER &quot;wrapper_${f.uwrapper}&quot; %][% PROCESS &quot;${f.uwidget}&quot; -%][% END -%]
      [% f = outerrf -%]
    [% END -%]
    [% END -%]
    [% BLOCK reset -%]
    &lt;input type=&quot;reset&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
        [% process_attrs(f.attributes) %] value=&quot;[% f.value %]&quot; /&gt;
    [% END -%]
    [% BLOCK select -%]
    &lt;select name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;[% process_attrs(f.attributes) %]
      [% IF f.multiple %] multiple=&quot;multiple&quot; size=&quot;[% f.size %]&quot; [% END -%]&gt;
      [% FOR option IN f.options -%]
      &lt;option id=&quot;[% f.id %].[% loop.index %]&quot; value=&quot;[% option.value -%]&quot;
          [% FOREACH selval IN f.fif -%]
            [% IF selval == option.value %] selected=&quot;selected&quot;[% END -%]
          [% END -%]&gt;
          [% option.label | html %]
      &lt;/option&gt;
      [% END -%]
    &lt;/select&gt;
    [% END -%]
    [% BLOCK submit -%]
    &lt;input type=&quot;submit&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
        [% process_attrs(f.attributes) %] value=&quot;[% f.value %]&quot; /&gt;
    [% END -%]
    [% BLOCK text -%]
    &lt;input type=&quot;[% f.input_type %]&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot;
       [% process_attrs(f.attributes) %] value=&quot;[% f.fif %]&quot; /&gt;
    [% END -%]
    [% BLOCK textarea -%]
    &lt;textarea name=&quot;[% f.html_name %]&quot; id=&quot;[% f.id %]&quot; rows=&quot;[% f.rows %]&quot;
       cols=&quot;[% f.cols %]&quot; [% process_attrs(f.attributes) %]&gt;[% f.fif %]&lt;/textarea&gt;
    [% END -%]
    [% BLOCK upload -%]
    &lt;input type=&quot;file&quot; name=&quot;[% f.html_name %]&quot; id=&quot;[% f.html_name %]&quot;
        [% process_attrs(f.attributes) %] /&gt;
    [% END -%]
    [% BLOCK wrapper_simple -%]
    &lt;div[% process_attrs(f.wrapper_attributes) -%]&gt;
      [% IF f.do_label %][% PROCESS label %][% END -%]
      [% content -%]
    &lt;/div&gt;
    [% END -%]
    [% BLOCK label -%]
    &lt;label [% process_attrs(f.label_attributes) %]for=&quot;[% f.html_name %]&quot;&gt;[% f.label %]&lt;/label&gt;
    [% END -%]
    [% BLOCK wrapper_wrap_label -%]
    &lt;div[% process_attrs(f.wrapper_attributes) %]&gt;
        &lt;label[% process_attrs(f.label_attributes) %] for=&quot;[% f.html_name %]&quot;&gt;
           [%~ content ~%][%~ f.label %]
        &lt;/label&gt;
    &lt;/div&gt;
    [% END -%]
    [% BLOCK wrapper_none -%]
    [% content %]
    [% END -%]
    [% BLOCK wrapper_fieldset -%]
    &lt;fieldset[% process_attrs(f.wrapper_attributes)%]&gt;&lt;legend&gt;[% f.label %]&lt;/legend&gt;
    [% content -%]
    &lt;/fieldset&gt;
    [% END -%]
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
