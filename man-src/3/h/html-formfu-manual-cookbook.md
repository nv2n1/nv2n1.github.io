---
title: "HTML::FormFu::Manual::Cookbook(3)"
name: "html-formfu-manual-cookbook"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formfu-manual-cookbook/"
description: "HTML::FormFu::Manual::Cookbook – Cooking with HTML::FormFu"
---

<p>HTML::FormFu::Manual::Cookbook – Cooking with HTML::FormFu</p> <h2>VERSION</h2>
<p>version 2.07</p> <h2>DESCRIPTION</h2>
<p>Miscellaneous useful recipes for use with HTML::FormFu</p> <h2>GETTING STARTED</h2>
<p>Some useful info for beginners.</p> <h3>Default search paths for config files</h3>
<p>The current working directory (&quot;cwd&quot;) (see &quot;load_config_file&quot; in HTML::FormFu).</p>
<p>If you're using the &quot;FormConfig&quot; action attribute from Catalyst::Controller::HTML::FormFu, forms should be saved in &quot;root/forms&quot;. See &quot;SYNOPSIS&quot; in Catalyst::Controller::HTML::FormFu and &quot;config_file_path&quot; in Catalyst::Controller::HTML::FormFu for further details.</p> <h3>YAML</h3>
<p>Most examples given in the HTML::FormFu documentation use YAML syntax. You can use any configuration file type supported by Config::Any, but this author's preferred format is YAML.</p>
<p>A form can be populated by a config file by calling &quot;load_config_file&quot; in HTML::FormFu with the filename as an argument. The config file is converted to a perl data-structure, and then passed to &quot;populate&quot; in HTML::FormFu.</p>
<p>The config file must contain a hash-ref, with the keys corresponding to form method-names, and the values being the method arguments. For example, the following are equivalent:</p>

<pre>    ---
    auto_fieldset: 1
    elements:
      - name: foo
      - name: bar
    # the above YAML is equivalent to the following perl code
    $form-&gt;auto_fieldset(1);
    $form-&gt;elements([
        { name =&gt; 'foo' },
        { name =&gt; 'bar' },
    ]);
</pre>
<p>When writing your config file, remember that perl hashes are unordered and cannot have multiple keys with the same name.</p>
<p>See &quot;load_config_file&quot; in HTML::FormFu and &quot;populate&quot; in HTML::FormFu for more details.</p>
<p>See &lt;http://www.yaml.org/spec/&gt; for the YAML specification.</p> <h2>BUILDING A FORM</h2> <h3>Quick single-file prototypes</h3>
<p>You can run the following script to quickly view a form's markup - replace the contents of the &quot;__DATA__&quot; section with your own YAML config.</p>

<pre>    #!/usr/bin/perl
        use warnings;
    use HTML::FormFu;
    use YAML::XS qw( LoadFile );
    my $form = HTML::FormFu-&gt;new;
    my $data = LoadFile(\*DATA);
    $form-&gt;populate($data);
    print $form;
    __DATA__
    ---
    auto_fieldset: 1
    elements:
      - type: Text
        name: foo
</pre> <h3>Unsupported HTML tags</h3>
<p>You can use the HTML::FormFu::Element::Block element, and set the tag to create any arbitrary pair of tags.</p>

<pre>    ---
    elements:
      - type: Block
        tag: span
        content_xml: &quot;&lt;b&gt;Hi!&lt;/b&gt;&quot;
</pre>
<p>You can use &quot;content&quot; in HTML::FormFu::Element::Block, &quot;content_xml&quot; in HTML::FormFu::Element::Block or &quot;content_loc&quot; in HTML::FormFu::Element::Block to add any content you wish, or use &quot;element&quot; in HTML::FormFu::Element::Block to add elements.</p> <h2>Application-wide default values</h2>
<p>You can automatically set defaults using &quot;default_args&quot; in HTML::FormFu, and if you set this in a Catalyst application config file, it'll take effect throughout your entire application, for example:</p>

<pre>    myapp.yml
    ---
    'Controller::HTML::FormFu':
      constructor:
        default_args:
          elements:
            Textarea:
              rows: 10
</pre> <h2>MODIFYING A FORM</h2> <h3>Insert a new field before existing form fields</h3>
<p>See &quot;insert_before&quot; in HTML::FormFu and &quot;insert_after&quot; in HTML::FormFu.</p>

<pre>    my $fieldset = $form-&gt;get_element({ type =&gt; 'Fieldset' });
    $fieldset-&gt;insert_before(
        $form-&gt;element(\%specs),
        $form-&gt;get_field($name)
    );
</pre>
<p>Another way to approach the problem is to use multiple config files, and decide which to load at runtime:</p>

<pre>    # user_edit.yml
    ---
    elements:
      - type: Text
        name: email
    # user_username.yml
    ---
    elements:
      - type: Text
        name: username
     # user_register.yml
     ---
     load_config_file:
      - user_username.yml
      - user_edit.yml
    # create a user edit form, with only the email field
    $form-&gt;load_config_file( 'user_edit.yml' );
    # create a user registration form with username and email fields
    $form-&gt;load_config_file( 'user_register.yml' );
</pre> <h3>Form and Field attributes</h3>
<p>You can add any arbitrary attributes to a form with &quot;attributes&quot; in HTML::FormFu, or to any element with &quot;attributes&quot; in HTML::FormFu::Element.</p>

<pre>    ---
    attributes_xml:
      onsubmit: &quot;js_function()&quot;
    elements:
      - type: Text
        name: foo
        attributes_xml:
          onchange: &quot;js_function()&quot;
</pre> <h2>FORM VALIDATION</h2> <h3>Check valid dates</h3>
<p>Use HTML::FormFu::Inflator::DateTime. When the inflator is processed, it will try to create a DateTime object. An error will be returned if the supplied values do not make a valid date.</p> <h3>Check valid URI / URLs</h3>
<p>See HTML::FormFu::Element::URL or HTML::FormFu::Constraint::Regex.</p> <h3>Implement a custom constraint / validator</h3>
<p>If HTML::FormFu::Constraint::Callback or HTML::FormFu::Validator::Callback isn't sufficient for your needs, you can create your own class that inherits from HTML::FormFu::Constraint or HTML::FormFu::Validator, respectively.</p>
<p>It should implement a &quot;validate_value&quot; method, which returns true is the value is valid, or false otherwise.</p>

<pre>    package My::Custom::Validator;
    use Moose;
    extends 'HTML::FormFu::Validator';
    sub validate_value {
      my ( $self, $value, $params ) = @_;
      return 1 if value_is_valid( $value );
      return;
    }
    1;
</pre>
<p>Then add your custom validator to the form:</p>

<pre>    ---
    elements:
      - type: Text
        name: foo
        validators:
          - '+My::Custom::Validator'
</pre> <h3>Constrain one form field based on the value of another</h3>
<p>For example, you have a radiogroup and several text fields, with different text fields being required depending on the value of the radiogroup.</p>
<p>This is achieved using the &quot;when&quot; attribute of a constraint:</p>

<pre>    constraints:
      - type: Length
        min: 8
        when:
          field: bar
          values: [ 1, 3, 5 ]
</pre>
<p>In the above example, the Length constraint is only processed when the form field named &quot;bar&quot; has a value of either 1, 3 or 5.</p>
<p>You can also test for a negative condition using the &quot;not&quot; attribute:</p>

<pre>    constraints:
      - type: Length
        min: 8
        when:
          field: bar
          values: [ 1, 3, 5 ]
          not: 1
</pre>
<p>Now the constraint will be processed only if the value of field &quot;bar&quot; is NOT 1, 3 or 5.</p>
<p>Note: if you rely on the value of a checkbox for a when-restricted contraint, you might want to consider setting &quot;default_empty_value&quot; for that checkbox. Take a look at HTML::FormFu::Role::Element::Field to learn more.</p>
<p>Please read HTML::FormFu::Constraint for further information.</p> <h3>Constrain one form field based on the return value of a callback</h3>
<p>You can use the &quot;when&quot; attribute of a constraint also to decide using a callback if the constraint should be applied.</p>
<p>For instance, the following (code) example shows a constraint being applied only if the value of another field contains a pattern</p>

<pre>    my $apply_if_pattern = sub {
        my $params = shift;
        return 1 if $params-&gt;{other_field} =~ m/\A ice_cream \z/xms;
        return 0;
    };
    $field-&gt;{constraints} = {
        type    =&gt; 'Required',
        when    =&gt; {
            callback    =&gt; $apply_if_pattern,
        }
    }
</pre>
<p>Please read HTML::FormFu::Constraint for further information.</p> <h2>HTML MARKUP</h2> <h3>Indented HTML</h3>
<p>Use HTML::FormFu::OutputProcessor::Indent:</p>

<pre>    ---
    output_processors:
      - Indent
</pre> <h3>Add a blank div (e.g. for AJAX purposes)</h3>
<p>Simply add a Block element in the relevant place, it defaults to a &quot;DIV&quot; tag.</p>

<pre>    ---
    elements:
      - type: Text
        name: user
      - type: Block
        id: foo
      - type: Text
        name: email
</pre> <h2>DISPLAY</h2> <h3>Custom error messages</h3>
<p>If you want to display an error message due to an error in your own code, such as a database check; something which isn't implemented as a Constraint or Validator; you can use a Callback Constraint.</p>
<p>If you don't provide your own callback routine, the default callback will always pass, regardless of user input.</p>
<p>You can take advantage of this by setting force_errors, to display its error message when needed.</p>
<p>Example config:</p>

<pre>    ---
    elements:
      - type: Text
      - name: email
      - constraints:
        type: Callback
        message: 'Email address already in use'
</pre>
<p>Example usage:</p>

<pre>    if ( $@ =~ m/duplicate entry for key 'email'/i ) {
        $form-&gt;get_field('email')
             -&gt;get_constraint({ type =&gt; 'Callback' })
             -&gt;force_errors(1);
        $form-&gt;process;
        # then redisplay the form as normal
    }
</pre> <h3>Highlight required fields (or fields with certain types of constraint)</h3>
<p>This can be achieved using the form's &quot;auto_constraint_class&quot; method:</p>

<pre>    $form-&gt;auto_constraint_class( 'constraint_%t' );
</pre>
<p>The container divs around any form field with a constraint will then have extra CSS classes added, which indicate the type of constraint and allow you to apply appropriate styling with CSS:</p>

<pre>    /* change background of labels for fields with a Required constraint */
    fieldset .constraint_required label {
        background: #f00;
    }
</pre>
<p>This technique can also be used to add content before or after the fields in question (note this will not work in older browsers with more limited CSS support such as IE6):</p>

<pre>    /* add an asterisk at the end of the label for required fields */
    fieldset .constraint_required label:after {
        content: '*'
    }
</pre> <h3>Add a popup hint to a field</h3>
<p>Most display a tooltip when a user hovers their mouse pointer over an HTML element with a &quot;title&quot; tag. Aural browsers may try to turn the content into speech. You can take advantage of this behaviour to provide a hint to the user about how to complete a form field.</p>

<pre>    elements:
      - type: URL
        name: url
        label: Website
        title: 'Must start with http:// or https://'
</pre>
<p>The above will provide a hint when the &quot;url&quot; field receives focus. Or you could provide the hint for the container tag around both field and label:</p>

<pre>    elements:
      - type: URL
        name: url
        label: Website
        container_attributes:
            title: 'Must start with http:// or https://'
</pre> <h3>Display filtered values</h3>
<p>If you have a Filter on a field, such as HTML::FormFu::Filter::Whitespace to strip leading / trailing whitespace, then if you redisplay the form the field is normally populated with the value the user originally entered.</p>
<p>If you would like the field to contain the filtered value, use &quot;render_processed_value&quot; in HTML::FormFu.</p> <h3>Multiple forms using Catalyst::Controller::HTML::FormFu</h3>
<p>Sometimes you need to display multiple forms on a single page. If you try to use FormConfig on several actions in a chain, or similar, they all use &quot;$c-&gt;stash-&gt;{form}&quot; to store the form, hence you only get the last form.</p>
<p>One way to work around such problems is to do a little of the work yourself:</p>
<p>In this example we have a login_form that we want on every page</p>

<pre>    # root/forms/login.yml:
    ---
        indicator: username
        elements:
            -
                type: Text
                name: username
                constraints:
                    - Required
    ...
</pre>
<p>We also have an edit-form</p>

<pre>    # root/forms/foo/edit.yml
    ---
        indicator: foo
        elements:
        -
            type: Text
            name: foo
            constraints:
                - Required
    ...
</pre>
<p>In this example, we want the login form to appear on every page, so we load this in the top-most auto action:</p>

<pre>    package MyApp::Controller::Root;
    BEGIN { extends 'Catalyst::Controller::HTML::FormFu'; }
    sub auto : Private {
        my ($self, $c) = @_;
        # We want to utilize a lot of the magic that the controller
        # gives us, so therefore we call $self-&gt;form like this
        my $login_form = $self-&gt;form;
        $login_form-&gt;load_config_file('login.yml');
        # Notice how we put it into another stash var, not 'form'
        $c-&gt;stash-&gt;{login_form} = $login_form;
        unless ($c-&gt;user_exists) {
            $login_form-&gt;process();
            if ($login_form-&gt;submitted_and_valid) {
                # Since we set indicator, we should only end up here if we
                # have a username in the form
                $c-&gt;authenticate({
                    username =&gt; $login_form-&gt;param_value('username'),
                    password =&gt; $login_form-&gt;param_value('password'),
                });
            }
        }
    }
</pre>
<p>Any other page that wants to load another form, can now do so freely:</p>

<pre>    package MyApp::Controller::Foo;
    sub edit : Local FormConfig {
        my ( $self, $c ) = @_;
        my $form = $c-&gt;stash-&gt;{form};
        if ($form-&gt;submitted_and_valid) {
            # Do whatever you want with it :p
        }
    }
</pre>
<p>In the view we now have two stash-variables:</p>
<p>In <i>root/foo/edit.tt</i>: <br/> [% login_form %] <br/> &lt;h2&gt;edit&lt;/h2&gt; <br/> [% form %]</p> <h2>ADVANCED CUSTOMISATION</h2> <h3>Installing the TT templates</h3>
<p>It only makes sense to use the template files if you plan on customising them, as the default &quot;string&quot; render-method is faster.</p>
<p>As of &quot;HTML::FormFu v1.00&quot;, TT is no longer listed a required prerequisite - so you'll need to install it manually if you with to use the template files.</p>
<p>If you're using the Catalyst web framework, install Catalyst::Controller::HTML::FormFu and run the following command:</p>

<pre>    $ script/myapp_create.pl HTML::FormFu
</pre>
<p>This will create a directory, &quot;root/formfu&quot;, containing the HTML::FormFu template files.</p>
<p>If you extend Catalyst::Controller::HTML::FormFu and you don't set HTML::FormFu's INCLUDE_PATH yourself, it will automatically be set to &quot;root/formfu&quot; if that directory exists.</p>
<p>If you're not using Catalyst, you can create the template files by running the following command:</p>

<pre>      $ html_formfu_deploy.pl &lt;target-directory&gt;
</pre>
<p>Take note that if you choose to customise your own copy of HTML::FormFu's template files, you'll need to keep track of the &quot;Changes&quot; file, when updating HTML::FormFu, so that you can update your own templates if the core templates are updated.</p> <h2>PERFORMANCE</h2> <h3>Catalyst::Plugin::StackTrace</h3>
<p>If you're using Catalyst::Plugin::StackTrace, make sure you're using at least version 0.09 - earlier versions had performance problems with &quot;HTML::FormFu&quot;.</p> <h3>Template::Alloy</h3>
<p>You can also use Template::Alloy instead of Template::Toolkit, it's mostly compatible, and in many cases provides a reasonable speed increase. You can do this either by setting the &quot;HTML_FORMFU_TEMPLATE_ALLOY&quot; environment variable to a true value, or by passing &quot;TEMPLATE_ALLOY&quot; to &quot;tt_args&quot; in HTML::FormFu:</p>

<pre>    tt_args:
      TEMPLATE_ALLOY: 1
      COMPILE_DIR: /tmp
      COMPILE_PERL: 1
</pre>
<p>Template::Alloy's caching is off by default. Switch it on by setting either &quot;COMPILE_EXT&quot; or &quot;COMPILE_DIR&quot;. If you're running under a persistent environment such as modperl or fastcgi, you should also set &quot;COMPILE_PERL&quot; to compile the cached templates down to perl code.</p>
<p>Of cource, if you wish you can still use Template::Toolkit to process your own application templates, letting Template::Alloy process just the HTML::FormFu templates.</p> <h3>HTML:FormFu::Preload</h3>
<p>To reduce the runtime for each form that uses a previously unused element or processor - at the expense of greater memory usage - you can preload all FormFu modules - this is only recommended for persistent environments such as modperl or fastcgi:</p>

<pre>    use HTML::FormFu::Preload;
</pre> <h2>FAQs</h2> <h3>Force an element to always have a certain value</h3>
<p>See the following:</p>
<p>&quot;retain_default&quot; in HTML::FormFu::Role::Element::Field, &quot;force_default&quot; in HTML::FormFu::Role::Element::Field</p> <h2>AUTHORS</h2>
<p>Will Hawes &quot;wdhawes@gmail.com&quot;</p>
<p>Carl Franks &quot;cfranks@cpan.org&quot;</p> <h2>COPYRIGHT</h2>
<p>This document is free, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>Carl Franks &lt;cpan@fireartist.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2018 by Carl Franks.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
