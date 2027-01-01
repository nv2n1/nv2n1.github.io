---
title: "HTML::FormHandler::TraitFor::I18N(3)"
name: "html-formhandler-traitfor-i18n"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formhandler-traitfor-i18n/"
description: "HTML::FormHandler::TraitFor::I18N – localization"
---

<p>HTML::FormHandler::TraitFor::I18N – localization</p> <h2>VERSION</h2>
<p>version 0.40068</p>
<p><i>language_handle, _build_language_handle</i></p>
<p>Holds a Locale::Maketext (or other duck_type class with a 'maketext' method) language handle. The language handle is used to localize the error messages in the field's 'add_error' method. It's also used in various places in rendering to localize labels and button values, etc.</p>
<p>The builder for this attribute gets the Locale::Maketext language handle from the environment variable $ENV{LANGUAGE_HANDLE}:</p>

<pre>    $ENV{LANGUAGE_HANDLE} = 'en_en';
</pre>
<p>...or creates a default language handler using HTML::FormHandler::I18N. (Note that earlier versions required an actual object reference in ENV, which is a bad practice and no longer supported.) You can pass in an existing Locale::MakeText subclass instance or create one in a builder.</p>
<p>In a form class:</p>

<pre>    sub _build_language_handle { MyApp::I18N::abc_de-&gt;new }
</pre>
<p>Passed into new or process:</p>

<pre>    my $lh = MyApp::I18N::abc_de-&gt;new;
    my $form = MyApp::Form-&gt;new( language_handle =&gt; $lh );
</pre>
<p>If you do not set the language_handle, then Locale::Maketext and/or I18N::LangTags may guess, with unexpected results.</p>
<p>You can use non-Locale::Maketext language handles, such as Data::Localize. There's an example of building a Data::Localize language handle in t/xt/locale_data_localize.t in the distribution.</p>
<p>If you don't want a particular error message to go through localization, you can use 'push_errors' and 'push_form_errors' instead of 'add_error' and 'add_form_errors'.</p>
<p>Example of getting the language handle from the Catalyst context (where the Catalyst context is passed in with 'ctx'):</p>

<pre>    has '+language_handle' =&gt; ( builder =&gt; 'get_language_handle_from_ctx' );
    sub get_language_handle_from_ctx {
        my $self = shift;
        return MyApp::I18N-&gt;get_handle(
            @{ $self-&gt;ctx-&gt;languages } );
    }
</pre> <h2>AUTHOR</h2>
<p>FormHandler Contributors - see HTML::FormHandler</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2017 by Gerda Shank.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
