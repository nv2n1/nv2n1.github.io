---
title: "Catalyst::Plugin::I18N(3)"
name: "catalyst-plugin-i18n"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-i18n/"
description: "Catalyst::Plugin::I18N – I18N for Catalyst"
---

<p>Catalyst::Plugin::I18N – I18N for Catalyst</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catalyst 'I18N';
    print join ' ', @{ $c-&gt;languages };
    $c-&gt;languages( ['de'] );
    print $c-&gt;localize('Hello Catalyst');</code></pre><p>Use a macro if you're lazy:</p><pre><code>   [% MACRO l(text, args) BLOCK;
       c.localize(text, args);
   END; %]
   [% l('Hello Catalyst') %]
   [% l('Hello [_1]', 'Catalyst') %]
   [% l('lalala[_1]lalala[_2]', ['test', 'foo']) %]
   [% l('messages.hello.catalyst') %]</code></pre><h2>DESCRIPTION</h2>
<p>Supports mo/po files and Maketext classes under your application's I18N namespace.</p>

<pre>   # MyApp/I18N/de.po
   msgid &quot;Hello Catalyst&quot;
   msgstr &quot;Hallo Katalysator&quot;
   # MyApp/I18N/i_default.po
   msgid &quot;messages.hello.catalyst&quot;
   msgstr &quot;Hello Catalyst - fallback translation&quot;
   # MyApp/I18N/de.pm
   package MyApp::I18N::de;
   use base 'MyApp::I18N';
   our %Lexicon = ( 'Hello Catalyst' =&gt; 'Hallo Katalysator' );
   1;
</pre> <h3>CONFIGURATION</h3>
<p>You can override any parameter sent to Locale::Maketext::Simple by specifying a &quot;maketext_options&quot; hashref to the &quot;Plugin::I18N&quot; config section. For example, the following configuration will override the &quot;Decode&quot; parameter which normally defaults to 1:</p>

<pre>    __PACKAGE__-&gt;config(
        'Plugin::I18N' =&gt;
            maketext_options =&gt; {
                Decode =&gt; 0
            }
    );
</pre>
<p>All languages fallback to MyApp::I18N which is mapped onto the i-default language tag. If you use arbitrary message keys, use i_default.po to translate into English, otherwise the message key itself is returned.</p> <h3>EXTENDED METHODS</h3>
<p><i>setup</i></p> <h3>METHODS</h3>
<p><i>languages</i></p>
<p>Contains languages.</p>

<pre>   $c-&gt;languages(['de_DE']);
   print join '', @{ $c-&gt;languages };
</pre>
<p><i>language</i></p>
<p>return selected locale in your locales list.</p>
<p><i>language_tag</i></p>
<p>return language tag for current locale. The most notable difference from this method in comparison to &quot;language()&quot; is typically that languages and regions are joined with a dash and not an underscore.</p>

<pre>    $c-&gt;language(); # en_us
    $c-&gt;language_tag(); # en-us
</pre>
<p><i>installed_languages</i></p>
<p>Returns a hash of { langtag =&gt; &quot;descriptive name for language&quot; } based on language files in your application's I18N directory. The descriptive name is based on I18N::LangTags::List information. If the descriptive name is not available, will be undef.</p>
<p><i>loc</i></p>
<p><i>localize</i></p>
<p>Localize text.</p>

<pre>    print $c-&gt;localize( 'Welcome to Catalyst, [_1]', 'sri' );
</pre> <h2>SEE ALSO</h2>
<p>Catalyst</p> <h2>AUTHORS</h2>
<p>Sebastian Riedel &lt;sri@cpan.org&gt;</p>
<p>Brian Cassidy &lt;bricas@cpan.org&gt;</p>
<p>Christian Hansen &lt;chansen@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2005 - 2009 the Catalyst::Plugin::I18N &quot;AUTHORS&quot; as listed above.</p>
<p>This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p>
