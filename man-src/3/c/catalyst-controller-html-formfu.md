---
title: "Catalyst::Controller::HTML::FormFu(3)"
name: "catalyst-controller-html-formfu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-controller-html-formfu/"
description: "Catalyst::Controller::HTML::FormFu – Catalyst integration for HTML::FormFu"
---

<p>Catalyst::Controller::HTML::FormFu – Catalyst integration for HTML::FormFu</p> <h2>VERSION</h2>
<p>version 2.04</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::Controller::My::Controller;
    use Moose;
    use namespace::autoclean;
    BEGIN { extends 'Catalyst::Controller::HTML::FormFu'; }
    sub index : Local {
        my ( $self, $c ) = @_;
        # doesn't use an Attribute to make a form
        # can get an empty form from $self-&gt;form()
        my $form = $self-&gt;form();
    }
    sub foo : Local : Form {
        my ( $self, $c ) = @_;
        # using the Form attribute is equivalent to:
        #
        # my $form = $self-&gt;form;
        #
        # $form-&gt;process;
        #
        # $c-&gt;stash-&gt;{form} = $form;
    }
    sub bar : Local : FormConfig {
        my ( $self, $c ) = @_;
        # using the FormConfig attribute is equivalent to:
        #
        # my $form = $self-&gt;form;
        #
        # $form-&gt;load_config_filestem('root/forms/my/controller/bar');
        #
        # $form-&gt;process;
        #
        # $c-&gt;stash-&gt;{form} = $form;
        #
        # so you only need to do the following...
        my $form = $c-&gt;stash-&gt;{form};
        if ( $form-&gt;submitted_and_valid ) {
            do_something();
        }
    }
    sub baz : Local : FormConfig('my_config') {
        my ( $self, $c ) = @_;
        # using the FormConfig attribute with an argument is equivalent to:
        #
        # my $form = $self-&gt;form;
        #
        # $form-&gt;load_config_filestem('root/forms/my_config');
        #
        # $form-&gt;process;
        #
        # $c-&gt;stash-&gt;{form} = $form;
        #
        # so you only need to do the following...
        my $form = $c-&gt;stash-&gt;{form};
        if ( $form-&gt;submitted_and_valid ) {
            do_something();
        }
    }
    sub quux : Local : FormMethod('load_form') {
        my ( $self, $c ) = @_;
        # using the FormMethod attribute with an argument is equivalent to:
        #
        # my $form = $self-&gt;form;
        #
        # $form-&gt;populate( $c-&gt;load_form );
        #
        # $form-&gt;process;
        #
        # $c-&gt;stash-&gt;{form} = $form;
        #
        # so you only need to do the following...
        my $form = $c-&gt;stash-&gt;{form};
        if ( $form-&gt;submitted_and_valid ) {
            do_something();
        }
    }
    sub load_form {
        my ( $self, $c ) = @_;
        # Automatically called by the above FormMethod('load_form') action.
        # Called as a method on the controller object, with the context
        # object as an argument.
        # Must return a hash-ref suitable to be fed to $form-&gt;populate()
    }</code></pre><p>You can also use specially-named actions that will only be called under certain circumstances.</p><pre><code>    sub edit : Chained('group') : PathPart : Args(0) : FormConfig { }
    sub edit_FORM_VALID {
        my ( $self, $c ) = @_;
        my $form  = $c-&gt;stash-&gt;{form};
        my $group = $c-&gt;stash-&gt;{group};
        $form-&gt;model-&gt;update( $group );
        $c-&gt;response-&gt;redirect( $c-&gt;uri_for( '/group', $group-&gt;id ) );
    }
    sub edit_FORM_NOT_SUBMITTED {
        my ( $self, $c ) = @_;
        my $form  = $c-&gt;stash-&gt;{form};
        my $group = $c-&gt;stash-&gt;{group};
        $form-&gt;model-&gt;default_values( $group );
    }</code></pre><h2>METHODS</h2> <h3>form</h3>
<p>This creates a new HTML::FormFu object, passing as it's argument the contents of the &quot;constructor&quot; config value.</p>
<p>This is useful when using the <b>ConfigForm()</b> or <b>MethodForm()</b> action attributes, to create a 2nd form which isn't populated using a config-file or method return value.</p>

<pre>    sub foo : Local {
        my ( $self, $c ) = @_;
        my $form = $self-&gt;form;
    }
</pre>
<p>Note that when using this method, the form's query method is not populated with the Catalyst request object.</p> <h2>SPECIAL ACTION NAMES</h2>
<p>An example showing how a complicated action method can be broken down into smaller sections, making it clearer which code will be run, and when.</p>

<pre>    sub edit : Local : FormConfig {
        my ( $self, $c ) = @_;
        my $form  = $c-&gt;stash-&gt;{form};
        my $group = $c-&gt;stash-&gt;{group};
        $c-&gt;detach('/unauthorised') unless $c-&gt;user-&gt;can_edit( $group );
        if ( $form-&gt;submitted_and_valid ) {
            $form-&gt;model-&gt;update( $group );
            $c-&gt;response-&gt;redirect( $c-&gt;uri_for('/group', $group-&gt;id ) );
            return;
        }
        elsif ( !$form-&gt;submitted ) {
            $form-&gt;model-&gt;default_values( $group );
        }
        $self-&gt;_add_breadcrumbs_nav( $c, $group );
    }
</pre>
<p>Instead becomes...</p>

<pre>    sub edit : Local : FormConfig {
        my ( $self, $c ) = @_;
        $c-&gt;detach('/unauthorised') unless $c-&gt;user-&gt;can_edit(
            $c-&gt;stash-&gt;{group}
        );
    }
    sub edit_FORM_VALID {
        my ( $self, $c ) = @_;
        my $group = $c-&gt;stash-&gt;{group};
        $c-&gt;stash-&gt;{form}-&gt;model-&gt;update( $group );
        $c-&gt;response-&gt;redirect( $c-&gt;uri_for('/group', $group-&gt;id ) );
    }
    sub edit_FORM_NOT_SUBMITTED {
        my ( $self, $c ) = @_;
        $c-&gt;stash-&gt;{form}-&gt;model-&gt;default_values(
            $c-&gt;stash-&gt;{group}
        );
    }
    sub edit_FORM_RENDER {
        my ( $self, $c ) = @_;
        $self-&gt;_add_breadcrumbs_nav( $c, $c-&gt;stash-&gt;{group} );
    }
</pre>
<p>For any action method that uses a &quot;Form&quot;, &quot;FormConfig&quot; or &quot;FormMethod&quot; attribute, you can add extra methods that use the naming conventions below.</p>
<p>These methods will be called after the original, plainly named action method.</p> <h3>_FORM_VALID</h3>
<p>Run when the form has been submitted and has no errors.</p> <h3>_FORM_SUBMITTED</h3>
<p>Run when the form has been submitted, regardless of whether or not there was errors.</p> <h3>_FORM_COMPLETE</h3>
<p>For MultiForms, is run if the MultiForm is completed.</p> <h3>_FORM_NOT_VALID</h3>
<p>Run when the form has been submitted and there were errors.</p> <h3>_FORM_NOT_SUBMITTED</h3>
<p>Run when the form has not been submitted.</p> <h3>_FORM_NOT_COMPLETE</h3>
<p>For MultiForms, is run if the MultiForm is not completed.</p> <h3>_FORM_RENDER</h3>
<p>For normal &quot;Form&quot; base classes, this subroutine is run after any of the other special methods, unless &quot;$form-&gt;submitted_and_valid&quot; is true.</p>
<p>For &quot;MultiForm&quot; base classes, this subroutine is run after any of the other special methods, unless &quot;$multi-&gt;complete&quot; is true.</p> <h2>CUSTOMIZATION</h2>
<p>You can set your own config settings, using either your controller config or your application config.</p>

<pre>    $c-&gt;config( 'Controller::HTML::FormFu' =&gt; \%my_values );
    # or
    MyApp-&gt;config( 'Controller::HTML::FormFu' =&gt; \%my_values );
    # or, in myapp.conf
    &lt;Controller::HTML::FormFu&gt;
        default_action_use_path 1
    &lt;/Controller::HTML::FormFu&gt;
</pre> <h3>form_method</h3>
<p>Override the method-name used to create a new form object.</p>
<p>See &quot;form&quot;.</p>
<p>Default value: &quot;form&quot;.</p> <h3>form_stash</h3>
<p>Sets the stash key name used to store the form object.</p>
<p>Default value: &quot;form&quot;.</p> <h3>form_attr</h3>
<p>Sets the attribute name used to load the Catalyst::Controller::HTML::FormFu::Action::Form action.</p>
<p>Default value: &quot;Form&quot;.</p> <h3>config_attr</h3>
<p>Sets the attribute name used to load the Catalyst::Controller::HTML::FormFu::Action::Config action.</p>
<p>Default value: &quot;FormConfig&quot;.</p> <h3>method_attr</h3>
<p>Sets the attribute name used to load the Catalyst::Controller::HTML::FormFu::Action::Method action.</p>
<p>Default value: &quot;FormMethod&quot;.</p> <h3>form_action</h3>
<p>Sets which package will be used by the <b>Form()</b> action.</p>
<p>Probably only useful if you want to create a sub-class which provides custom behaviour.</p>
<p>Default value: &quot;Catalyst::Controller::HTML::FormFu::Action::Form&quot;.</p> <h3>config_action</h3>
<p>Sets which package will be used by the <b>Config()</b> action.</p>
<p>Probably only useful if you want to create a sub-class which provides custom behaviour.</p>
<p>Default value: &quot;Catalyst::Controller::HTML::FormFu::Action::Config&quot;.</p> <h3>method_action</h3>
<p>Sets which package will be used by the <b>Method()</b> action.</p>
<p>Probably only useful if you want to create a sub-class which provides custom behaviour.</p>
<p>Default value: &quot;Catalyst::Controller::HTML::FormFu::Action::Method&quot;.</p> <h3>constructor</h3>
<p>Pass common defaults to the HTML::FormFu constructor.</p>
<p>These values are used by all of the action attributes, and by the &quot;$self-&gt;form&quot; method.</p>
<p>Default value: &quot;{}&quot;.</p> <h3>config_callback</h3>
<p>Arguments: bool</p>
<p>If true, a coderef is passed to &quot;$form-&gt;config_callback-&gt;{plain_value}&quot; which replaces any instance of &quot;__uri_for(URI)__&quot; found in form config files with the result of passing the &quot;URI&quot; argument to &quot;uri_for&quot; in Catalyst.</p>
<p>The form &quot;__uri_for(URI, PATH, PARTS)__&quot; is also supported, which is equivalent to &quot;$c-&gt;uri_for( 'URI', \@ARGS )&quot;. At this time, there is no way to pass query values equivalent to &quot;$c-&gt;uri_for( 'URI', \@ARGS, \%QUERY_VALUES )&quot;.</p>
<p>The second codeword that is being replaced is &quot;__path_to( @DIRS )__&quot;. Any instance is replaced with the result of passing the &quot;DIRS&quot; arguments to &quot;path_to&quot; in Catalyst. Don't use qoutationmarks as they would become part of the path.</p>
<p>Default value: 1</p> <h3>default_action_use_name</h3>
<p>If set to a true value the action for the form will be set to the currently called action name.</p>
<p>Default value: &quot;false&quot;.</p> <h3>default_action_use_path</h3>
<p>If set to a true value the action for the form will be set to the currently called action path. The action path includes concurrent to action name additioal parameters which were code inside the path.</p>
<p>Default value: &quot;false&quot;.</p>
<p>Example:</p>

<pre>    action: /foo/bar
    called uri contains: /foo/bar/1
    # default_action_use_name =&gt; 1 leads to:
    $form-&gt;action = /foo/bar
    # default_action_use_path =&gt; 1 leads to:
    $form-&gt;action = /foo/bar/1
</pre> <h3>model_stash</h3>
<p>Arguments: \%stash_keys_to_model_names</p>
<p>Used to place Catalyst models on the form stash.</p>
<p>If it's being used to make a DBIx::Class schema available for &quot;options_from_model&quot; in HTML::FormFu::Model::DBIC, for &quot;Select&quot; and other Group-type elements - then the hash-key must be &quot;schema&quot;. For example, if your schema model class is &quot;MyApp::Model::MySchema&quot;, you would set &quot;model_stash&quot; like so:</p>

<pre>    &lt;Controller::HTML::FormFu&gt;
        &lt;model_stash&gt;
            schema MySchema
        &lt;/model_stash&gt;
    &lt;/Controller::HTML::FormFu&gt;
</pre> <h3>context_stash</h3>
<p>To allow your form validation packages, etc, access to the catalyst context, a weakened reference of the context is copied into the form's stash.</p>

<pre>    $form-&gt;stash-&gt;{context};
</pre>
<p>This setting allows you to change the key name used in the form stash.</p>
<p>Default value: &quot;context&quot;</p> <h3>languages_from_context</h3>
<p>If you're using a L10N / I18N plugin such as Catalyst::Plugin::I18N which provides a &quot;languages&quot; method that returns a list of valid languages to use for the currect request - and you want to use formfu's built-in I18N packages, then setting &quot;languages_from_context&quot;</p> <h3>localize_from_context</h3>
<p>If you're using a L10N / I18N plugin such as Catalyst::Plugin::I18N which provides it's own &quot;localize&quot; method, you can set localize_from_context to use that method for formfu's localization.</p> <h3>request_token_enable</h3>
<p>If true, adds an instance of HTML::FormFu::Plugin::RequestToken to every form, to stop accidental double-submissions of data and to prevent CSRF attacks.</p> <h3>request_token_field_name</h3>
<p>Defaults to &quot;_token&quot;.</p> <h3>request_token_session_key</h3>
<p>Defaults to &quot;__token&quot;.</p> <h3>request_token_expiration_time</h3>
<p>Defaults to 3600.</p> <h2>DISCONTINUED CONFIG SETTINGS</h2> <h3>config_file_ext</h3>
<p>Support for this has now been removed. Config files are now searched for, with any file extension supported by Config::Any.</p> <h3>config_file_path</h3>
<p>Support for this has now been removed. Use &quot;{constructor}{config_file_path}&quot; instead.</p> <h2>CAVEATS</h2>
<p>When using the &quot;Form&quot; action attribute to create an empty form, you must call $form-&gt;process after populating the form. However, you don't need to pass any arguments to &quot;process&quot;, as the Catalyst request object will have automatically been set in $form-&gt;query.</p>
<p>When using the &quot;FormConfig&quot; and &quot;FormMethod&quot; action attributes, if you make any modifications to the form, such as adding or changing it's elements, you must call $form-&gt;process before rendering the form.</p> <h2>AUTHORS</h2>
<ul> <li>Carl Franks &lt;cpan@fireartist.com&gt;</li> <li>Nigel Metheringham &lt;nigelm@cpan.org&gt;</li> <li>Dean Hamstead &lt;dean@bytefoundry.com.au&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2007-2018 by Carl Franks / Nigel Metheringham / Dean Hamstead.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SUPPORT</h2> <h3>Perldoc</h3>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>  perldoc Catalyst::Controller::HTML::FormFu
</pre> <h3>Websites</h3>
<p>The following websites have more information about this module, and may be of help to you. As always, in addition to those websites please use your favorite search engine to discover more resources.</p>
<ul> <li>MetaCPAN <p>A modern, open-source CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://metacpan.org/release/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>Search CPAN <p>The default CPAN search engine, useful to view POD in HTML format.</p> <p>&lt;http://search.cpan.org/dist/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>RT: CPAN's Bug Tracker <p>The RT ( Request Tracker ) website is the default bug/issue tracking system for CPAN.</p> <p>&lt;https://rt.cpan.org/Public/Dist/Display.html?Name=Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>AnnoCPAN <p>The AnnoCPAN is a website that allows community annotations of Perl module documentation.</p> <p>&lt;http://annocpan.org/dist/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPAN Ratings <p>The CPAN Ratings is a website that allows community ratings and reviews of Perl modules.</p> <p>&lt;http://cpanratings.perl.org/d/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPAN Forum <p>The CPAN Forum is a web forum for discussing Perl modules.</p> <p>&lt;http://cpanforum.com/dist/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPANTS <p>The CPANTS is a website that analyzes the Kwalitee ( code metrics ) of a distribution.</p> <p>&lt;http://cpants.cpanauthors.org/dist/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPAN Testers <p>The CPAN Testers is a network of smokers who run automated tests on uploaded CPAN distributions.</p> <p>&lt;http://www.cpantesters.org/distro/C/Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPAN Testers Matrix <p>The CPAN Testers Matrix is a website that provides a visual overview of the test results for a distribution on various Perls/platforms.</p> <p>&lt;http://matrix.cpantesters.org/?dist=Catalyst-Controller-HTML-FormFu&gt;</p> </li> <li>CPAN Testers Dependencies <p>The CPAN Testers Dependencies is a website that shows a chart of the test results of all dependencies for a distribution.</p> <p>&lt;http://deps.cpantesters.org/?module=Catalyst::Controller::HTML::FormFu&gt;</p> </li>
</ul> <h3>Bugs / Feature Requests</h3>
<p>Please report any bugs or feature requests by email to &quot;bug-catalyst-controller-html-formfu at rt.cpan.org&quot;, or through the web interface at &lt;https://rt.cpan.org/Public/Bug/Report.html?Queue=Catalyst-Controller-HTML-FormFu&gt;. You will be automatically notified of any progress on the request by the system.</p> <h3>Source Code</h3>
<p>The code is open to the world, and available for you to hack on. Please feel free to browse it and play with it, or whatever. If you want to contribute patches, please send me a diff or prod me to pull from your repository :)</p>
<p>&lt;https://github.com/FormFu/Catalyst-Controller-HTML-FormFu&gt;</p>

<pre>  git clone https://github.com/FormFu/Catalyst-Controller-HTML-FormFu.git
</pre> <h2>CONTRIBUTORS</h2>
<ul> <li>Aran Deltac &lt;aran@ziprecruiter.com&gt;</li> <li>bricas &lt;brian.cassidy@gmail.com&gt;</li> <li>dandv &lt;ddascalescu@gmail.com&gt;</li> <li>fireartist &lt;fireartist@gmail.com&gt;</li> <li>lestrrat &lt;lestrrat+github@gmail.com&gt;</li> <li>marcusramberg &lt;marcus.ramberg@gmail.com&gt;</li> <li>mariominati &lt;mario.minati@googlemail.com&gt;</li> <li>Moritz Onken &lt;1nd@gmx.de&gt;</li> <li>Moritz Onken &lt;onken@netcubed.de&gt;</li> <li>Nigel Metheringham &lt;nm9762github@muesli.org.uk&gt;</li> <li>omega &lt;andreas.marienborg@gmail.com&gt;</li> <li>Petr Písař &lt;ppisar@redhat.com&gt;</li>
</ul>
