---
title: "Log::Report::Template::Textdomain(3)"
name: "log-report-template-textdomain"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-template-textdomain/"
description: "Log::Report::Template::Textdomain – template translation with one domain"
---

<p>Log::Report::Template::Textdomain – template translation with one domain</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Template::Textdomain
   is a Log::Report::Domain
   is a Log::Report::Minimal::Domain
</pre> <h2>SYNOPSIS</h2>
<pre><code>  my $templater = Log::Report::Template-&gt;new(...);
  my $domain    = $templater-&gt;addTextdomain(%options);</code></pre><h2>DESCRIPTION</h2>
<p>Manage one translation domain for Log::Report::Template.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Domain.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Domain.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Domain.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Domain  <pre> -Option              --Defined in                  --Default
  lang                                                undef
  lexicon                                             undef
  name                  Log::Report::Minimal::Domain  &lt;required&gt;
  only_in_directory                                   undef
  templater                                           &lt;required&gt;
  translation_function                                'loc'
    </pre> </dd>
</dl> <dl> 
<dt>lang =&gt; LANGUAGES</dt> 
<dd>[1.01] Initial language to translate to. Usually, this language which change for each user connection via <b>translateTo()</b>.</dd> 
<dt>lexicon =&gt; DIRECTORY</dt> 
 
<dt>name =&gt; STRING</dt> 
 
<dt>only_in_directory =&gt; DIRECTORY|ARRAY</dt> 
<dd>The textdomain can only be used in the indicated directories: if found anywhere else, it's an error. When not specified, the function is allowed everywhere.</dd> 
<dt>templater =&gt; Log::Report::Template-object</dt> 
 
<dt>translation_function =&gt; STRING</dt> 
<dd>The name of the function as used in the template to call for translation. See <b>function()</b>. It must be unique over all text-domains used.</dd>
</dl> 
<dl> 
<dt>$class-&gt;<b>upgrade</b>($domain, %options)</dt> 
<dd>Upgrade a base class Log::Report::Domain-object into an Template domain. <p>This is a bit akward process, needed when one of the code packages uses the same domain as the templating system uses. The generic domain configuration stays intact.</p> </dd>
</dl> <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Domain.</p>
<dl> 
<dt>$obj-&gt;<b>configure</b>(%options)</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>contextRules</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>expectedIn</b>($filename)</dt> 
<dd>Return &quot;true&quot; when the function name which relates to this domain is allowed to be used for the indicated file. The msgid extractor will warn when there is no match.</dd> 
<dt>$obj-&gt;<b>function</b>()</dt> 
<dd>Returns the name of the function which is used for translations.</dd> 
<dt>$obj-&gt;<b>isConfigured</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>lang</b>()</dt> 
<dd>The language we are going to translate to. Change this with <b>translateTo()</b> for this domain, or better <b>Log::Report::Template::translateTo()</b>.</dd> 
<dt>$obj-&gt;<b>lexicon</b>()</dt> 
<dd>Directory where the translation tables are kept.</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>nativeLanguage</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Domain</dd> 
<dt>$any-&gt;<b>readConfig</b>($filename)</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>templater</b>()</dt> 
<dd>The Log::Report::Template object which is using this textdomain.</dd> 
<dt>$obj-&gt;<b>translator</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Domain</dd>
</dl> <h3>Translating</h3>
<p>Extends &quot;Translating&quot; in Log::Report::Domain.</p>
<dl> 
<dt>$obj-&gt;<b>defaultContext</b>()</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>interpolate</b>( $msgid, [$args] )</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>setContext</b>(STRING|HASH|ARRAY|PAIRS)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>translate</b>($message, $language)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Domain</dd> 
<dt>$obj-&gt;<b>translateTo</b>($lang)</dt> 
<dd>Set the language to translate to for $lang, for this domain only. This may be useful when various text domains do not support the same destination languages. But in general, you can best use <b>Log::Report::Template::translateTo()</b>.</dd> 
<dt>$obj-&gt;<b>translationFunction</b>()</dt> 
<dd>This method returns a CODE which is able to handle a call for translation by Template Toolkit.</dd> 
<dt>$obj-&gt;<b>updateContext</b>(STRING|HASH|ARRAY|PAIRS)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Domain</dd>
</dl> <h2>DETAILS</h2>
<p>Extends &quot;DETAILS&quot; in Log::Report::Domain.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Missing key '$key' in format '$format', file $use</dt> 
<dd>Cast by configure()</dd> 
<dt>Warning: Missing key '$key' in format '$format', in $use //template</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Fault: cannot open JSON file for context at $fn: $!</dt> 
<dd>Cast by readConfig()</dd> 
<dt>Error: extension to domain '$name' already exists</dt> 
<dd>Cast by upgrade()</dd> 
<dt>Error: message does not contain counting alternatives in '$msgid'</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Error: no counting positional for '$msgid'</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Error: no counting positional for '$msgid'</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Error: superfluous positional parameters for '$msgid'</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Error: superfluous positional parameters for '$msgid'</dt> 
<dd>Cast by translationFunction()</dd> 
<dt>Error: the native_language '$locale' is not a valid locale</dt> 
<dd>Cast by configure()</dd> 
<dt>Error: unsupported context file type for $fn</dt> 
<dd>Cast by readConfig()</dd> 
<dt>Error: you need to configure context_rules before setContext</dt> 
<dd>Cast by setContext()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Template version 1.04, built on November 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2017-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
