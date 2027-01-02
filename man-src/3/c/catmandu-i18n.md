---
title: "Catmandu::I18N(3)"
name: "catmandu-i18n"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-i18n/"
description: "Catmandu::I18N – tools for text localisation"
---

<p>Catmandu::I18N – tools for text localisation</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Sane;
    use Catmandu::I18N;
    my $i = Catmandu::I18N-&gt;new(
        config =&gt; {
            en =&gt; [
              "Gettext",
              "/path/to/en.po"
            ],
            nl =&gt; [
              "Gettext",
              "/path/to/nl.po"
            ]
        }
    );
    $i-&gt;t( "my-lang", "my-key" );
    $i-&gt;t( "my-lang", "my-key2", "arg-1", "arg-2" );</code></pre><h2>CONSTRUCTOR ARGUMENTS</h2>
<dl> 
<dt>config</dt> 
<dd>Configuration for Locale::Maketext. <p>Must be either:</p> <p>* hash reference</p> <p>* string (e.g. &quot;i18n&quot;)</p> <p>When the config is a string, it is interpreted as the path to the I18N configuration in Catmandu config.</p> <p>Required</p> </dd> 
<dt>on_failure</dt> 
<dd>What to do when a lookup does not give a result. <p>Possible values:</p> <p>* &quot;undef&quot; : return undef</p> <p>* &quot;auto&quot; : return key itself. Always a result.</p> <p>* &quot;die&quot; : die</p> <p>Default: &quot;undef&quot;</p> <p>Note: &quot;undef&quot; should be a string, as opposed to undef.</p> </dd> 
<dt>fallback_languages</dt> 
<dd>array of fallback language codes <p>* must be array reference</p> <p>* default is [ &quot;i-default&quot;,&quot;en&quot;,&quot;en-US&quot; ] as determined by Locale::Maketext</p> <p>When Locale::Maketext does not find the specified language in your config, it will fallback to one of these, and then load the handle for that.</p> <p>Only if that fallback language does not exist in the config, will it fail.</p> <p>Example 1:</p> <p>fallback_languages is [ &quot;en&quot; ]</p> <p>you have only language &quot;en&quot; in your config, but you request language &quot;nl&quot;, then you'll get the message in English.</p> <p>Example 2:</p> <p>fallback_languages is [ &quot;en&quot; ]</p> <p>you have only language &quot;nl&quot; in your config, but you request language &quot;fr&quot;, then the creation of the message will fail</p> <p>You can set this to an empty array for consistent behaviour.</p> </dd>
</dl> <h2>NOTES</h2>
<p>* the lexicon implementation determines the format of the message.</p>
<p>e.g. only Locale::Maketext::Lexicon::Gettext supports placeholders like %1.</p>
<p>For other implementations you need to use placeholders like [_1]</p> <h2>AUTHORS</h2>
<p>Nicolas Franck &quot;&lt;nicolas.franck at ugent.be&gt;&quot;</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::i18n, Locale::Maketext::Lexicon::CatmanduConfig, Catmandu, Locale::Maketext</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either: the GNU General Public License as published by the Free Software Foundation; or the Artistic License.</p>
<p>See &lt;http://dev.perl.org/licenses/&gt; for more information.</p>
