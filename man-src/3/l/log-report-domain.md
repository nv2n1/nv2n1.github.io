---
title: "Log::Report::Domain(3)"
name: "log-report-domain"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-domain/"
description: "Log::Report::Domain – administer one text-domain"
---

<p>Log::Report::Domain – administer one text-domain</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Domain
   is a Log::Report::Minimal::Domain
 Log::Report::Domain is extended by
   Log::Report::Template::Textdomain
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # internal usage
  use Log::Report::Domain;
  my $domain = Log::Report::Domain-&gt;new(name =&gt; $name);
  # find a ::Domain object
  use Log::Report 'my-domain';
  my $domain = textdomain 'my-domain'; # find domain config
  my $domain = textdomain;             # config of this package
  # explicit domain configuration
  package My::Package;
  use Log::Report 'my-domain';         # set textdomain for package
  textdomain $name, %configure;        # set config, once per program
  (textdomain $name)-&gt;configure(%configure); # same
  textdomain-&gt;configure(%configure);   # same if current package in $name
  # implicit domain configuration
  package My::Package;
  use Log::Report 'my-domain', %configure;
  # external file for configuration (perl or json format)
  use Log::Report 'my-domain', config =&gt; $filename;
  use Log::Report 'my-domain';
  textdomain-&gt;configure(config =&gt; $filename);</code></pre><h2>DESCRIPTION</h2>
<p>Log::Report can handle multiple sets of packages used by your program at the same time. In the common case, your program consists of more than one imported software distribution, each containing a number of packages. So separate the Log::Report configuration for each distribution, you should explicitly assign each package to a set, to a namespace. This is (in translation lingo) a <i>domain</i> or <i>text domain</i>. The default domain has name &quot;default&quot;.</p>
<p>For &quot;Log::Report&quot;, those package sets are selected with the text-domain value in the &quot;use&quot; statement:</p>

<pre>  use Log::Report 'my-domain';
</pre>
<p>There are many things you can configure per (text)domain. This is not only related to translations, but also -for instance- for text formatting configuration (String::Print options). The administration for the configuration is managed in this package.</p>
<p>This class extends Log::Report::Minimal::Domain, which can be used when your program does not want any overhead from the powerful Log::Report features. In that case, your program invokes Log::Report::Optional.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Minimal::Domain.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Minimal::Domain.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Minimal::Domain.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new Domain object.  <pre> -Option--Defined in                  --Default
  name    Log::Report::Minimal::Domain  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>name =&gt; STRING</dt> 

</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Minimal::Domain.</p>
<dl> 
<dt>$obj-&gt;<b>configure</b>(%options)</dt> 
<dd>The import is automatically called when the package is compiled. For all but one packages in your distribution, it will only contain the name of the DOMAIN. For one package, it will contain configuration information. These %options are used for all packages which use the same DOMAIN. See chapter &quot;Configuring&quot; below. Improves base, see &quot;Attributes&quot; in Log::Report::Minimal::Domain  <pre> -Option         --Defined in                  --Default
  config                                         undef
  context_rules                                  undef
  formatter        Log::Report::Minimal::Domain  PRINTI
  native_language                                'en_US'
  translator                                     created internally
  where            Log::Report::Minimal::Domain  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>config =&gt; $file</dt> 
<dd>Read the settings from the $file. The parameters found in the file are used as default for the parameters above. This parameter is especially useful for the &quot;context_rules&quot;, which need to be shared between the running application and <i>xgettext-perl</i>. See <b>readConfig()</b></dd> 
<dt>context_rules =&gt; \%rules|OBJECT</dt> 
<dd>When %rules are provided, the translator will use the &quot;msgctxt&quot; fields as provided by PO-files (gettext). This parameter is used to initialize a Log::Report::Translator::Context helper object.</dd> 
<dt>formatter =&gt; CODE|\%config|'PRINTI'</dt> 
 
<dt>native_language =&gt; CODESET</dt> 
<dd>This is the language which you have used to write the translatable and the non-translatable messages in. In case no translation is needed, you still wish the system error messages to be in the same language as the report. Of course, each textdomain can define its own.</dd> 
<dt>translator =&gt; Log::Report::Translator|\%config</dt> 
<dd>Set the object which will do the translations for this domain.</dd> 
<dt>where =&gt; ARRAY</dt> 

</dl> 
<dl> 
<dt>$obj-&gt;<b>contextRules</b>()</dt> 
 
<dt>$obj-&gt;<b>format</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>isConfigured</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>name</b>()</dt> 
<dd>Inherited, see &quot;Attributes&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>nativeLanguage</b>()</dt> 
 
<dt>$any-&gt;<b>readConfig</b>($filename)</dt> 
<dd>Helper method, which simply parses the content $filename into a HASH to be used as parameters to <b>configure()</b>. The filename must end on '.pl', to indicate that it uses perl syntax (can be processed with Perl's &quot;do&quot; command) or end on '.json'. See also chapter &quot;Configuring&quot; below. <p>Currently, this file can be in Perl native format (when ending on &quot;.pl&quot;) or JSON (when it ends with &quot;.json&quot;). Various modules may explain parts of what can be found in these files, for instance Log::Report::Translator::Context.</p> </dd> 
<dt>$obj-&gt;<b>translator</b>()</dt> 

</dl> <h3>Translating</h3>
<p>Extends &quot;Translating&quot; in Log::Report::Minimal::Domain.</p>
<dl> 
<dt>$obj-&gt;<b>defaultContext</b>()</dt> 
<dd>Returns the current default translation context settings as HASH. You should not modify the content of that HASH: change it by called <b>setContext()</b> or <b>updateContext()</b>.</dd> 
<dt>$obj-&gt;<b>interpolate</b>( $msgid, [$args] )</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Minimal::Domain</dd> 
<dt>$obj-&gt;<b>setContext</b>(STRING|HASH|ARRAY|PAIRS)</dt> 
<dd>Temporary set the default translation context for messages. This is used when the message is created without a &quot;_context&quot; parameter. The context can be retrieved with <b>defaultContext()</b>. <p>Contexts are totally ignored then there are no &quot;context_rules&quot;. When you do not wish to change settings, you may simply provide an empty &quot;HASH&quot;.</p> <p>» example:</p>  <pre>  use Log::Report 'my-domain', context_rules =&gt; {};
    </pre> </dd> 
<dt>$obj-&gt;<b>translate</b>($message, $language)</dt> 
<dd>Translate the $message into the $language.</dd> 
<dt>$obj-&gt;<b>updateContext</b>(STRING|HASH|ARRAY|PAIRS)</dt> 
<dd>[1.10] Make changes and additions to the active context (see <b>setContext()</b>).</dd>
</dl> <h2>DETAILS</h2> <h3>Configuring</h3>
<p>Configuration of a domain can happen in many ways: either explicitly or implicitly. The explicit form:</p>

<pre>  package My::Package;
  use Log::Report 'my-domain';
  textdomain 'my-domain', %configuration;
  textdomain-&gt;configure(%configuration);
  textdomain-&gt;configure(\%configuration);
  textdomain-&gt;configure(conf =&gt; $filename);
</pre>
<p>The implicit form is (no variables possible, only constants!)</p>

<pre>  package My::Package;
  use Log::Report 'my-domain', %configuration;
  use Log::Report 'my-domain', conf =&gt; '/filename';
</pre>
<p>You can only configure your domain in one place in your program. The textdomain setup is then used for all packages in the same domain.</p>
<p>This also works for Log::Report::Optional, which is a dressed-down version of Log::Report.</p>
<p><i>configuring your own formatter</i></p>
<p>[0.91] The &quot;PRINTI&quot; is a special constants for configure(formatter), and will use String::Print function printi(), with the standard tricks.</p>

<pre>  textdomain 'some-domain',
    formatter =&gt; {
       class     =&gt; 'String::Print',    # default
       method    =&gt; 'sprinti',          # default
       %options,   # constructor options for String::Print
    );
</pre>
<p>When you want your own formatter, or configuration of &quot;String::Print&quot;, you need to pass a CODE. Be aware that you may loose magic added by Log::Report and other layers, like Log::Report::Template:</p>

<pre>  textdomain 'some-domain', formatter =&gt; \&amp;my_formatter;
</pre>
<p><i>configuring global values</i></p>
<p>Say, you log for a (Dancer) webserver, where you wish to include the website name in some of the log lines. For this, (ab)use the translation context:</p>

<pre>  ### first, enable translation contexts
  use Log::Report 'my-domain', context_rules =&gt; { ... };
  # or
  use Log::Report 'my-domain';
  textdomain-&gt;configure(context_rules =&gt; { ... });
  # or
  textdomain 'my-domain', content_rules =&gt; { ... };
  ### every time you start working for a different virtual host
  (textdomain 'my-domain')-&gt;setContext(host =&gt; $host);
  ### now you can use that in your code
  package My::Package;
  use Log::Report 'my-domain';
  error __x&quot;in {_context.host} not logged-in {user}&quot;, user =&gt; $username;
</pre> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: Missing key '$key' in format '$format', file $use</dt> 
<dd>Cast by configure()</dd> 
<dt>Fault: cannot open JSON file for context at $fn: $!</dt> 
<dd>Cast by readConfig()</dd> 
<dt>Error: the native_language '$locale' is not a valid locale</dt> 
<dd>Cast by configure()</dd> 
<dt>Error: unsupported context file type for $fn</dt> 
<dd>Cast by readConfig()</dd> 
<dt>Error: you need to configure context_rules before setContext</dt> 
<dd>Cast by setContext()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
