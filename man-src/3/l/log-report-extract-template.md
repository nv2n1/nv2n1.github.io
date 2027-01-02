---
title: "Log::Report::Extract::Template(3)"
name: "log-report-extract-template"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-extract-template/"
description: "Log::Report::Extract::Template – collect translatable strings from template files"
---

<p>Log::Report::Extract::Template – collect translatable strings from template files</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Extract::Template
   is a Log::Report::Extract
</pre> <h2>SYNOPSIS</h2>
<pre><code> # First use of this module: extract msgids from various kinds
 # of text-files, usually web templates.
 # See script "xgettext-perl" for standard wrapper script
 my $extr = Log::Report::Extract::Template-&gt;new
   ( lexicon =&gt; '/usr/share/locale'
   , domain  =&gt; 'my-web-site'
   , pattern =&gt; 'TT2-loc'
   );
 $extr-&gt;process('website/page.html');  # many times
 $extr-&gt;showStats;
 $extr-&gt;write;
 # Second use: connect to Template::Toolkit
 # See DETAILS chapter below
 [% loc("Greetings {name},", name =&gt; client.name) %]
 [% | loc(name =&gt; client.name) %]Greetings {name}[% END %]
 [% 'Greetings {name}' | loc(name =&gt; client.name) %]</code></pre><h2>DESCRIPTION</h2>
<p>This module helps maintaining the POT files which list translatable strings from template files (or other flat text files) by updating the list of message-ids which are kept in them.</p>
<p>After initiation, the <b>process()</b> method needs to be called for each file in the domain and the existing PO files will get updated accordingly.</p>
<p>If no translations exist yet, one &quot;$textdomain.po&quot; file will be created as point to start. Copy that file into &quot;$textdomain/$lang.po&quot;</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Extract.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Extract.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>Log::Report::Extract::Template-&gt;<b>new</b>(%options)</dt> 
<dd> <pre> -Option --Defined in          --Default
  charset  Log::Report::Extract  'utf-8'
  domain                         &lt;required&gt;
  lexicon  Log::Report::Extract  &lt;required&gt;
  pattern                        &lt;undef&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
 
<dt>domain =&gt; DOMAIN</dt> 
<dd>There is no syntax for specifying domains in templates (yet), so you must be explicit about the collection we are making now.</dd> 
<dt>lexicon =&gt; DIRECTORY</dt> 
 
<dt>pattern =&gt; PREDEFINED|CODE</dt> 
<dd>See the DETAILS section below for a detailed explenation.</dd>
</dl>  <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>$obj-&gt;<b>addPot</b>($domain, $pot, %options)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>domain</b>()</dt> 
 
<dt>$obj-&gt;<b>domains</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>pattern</b>()</dt> 
 
<dt>$obj-&gt;<b>pots</b>($domain)</dt> 
<dd>Inherited, see &quot;Accessors&quot; in Log::Report::Extract</dd>
</dl> <h3>Processors</h3>
<p>Extends &quot;Processors&quot; in Log::Report::Extract.</p>
<dl> 
<dt>$obj-&gt;<b>cleanup</b>(%options)</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>process</b>($filename, %options)</dt> 
<dd>Update the domains mentioned in the $filename. All textdomains defined in the file will get updated automatically, but not written before all files where processed.  <pre> -Option --Default
  charset  'utf-8'
  pattern  &lt;from new(pattern)&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The character encoding used in this template file.</dd> 
<dt>pattern =&gt; PREDEFINED|CODE</dt> 
<dd>Read the DETAILS section about this.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>showStats</b>( [$domains] )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>store</b>( $domain, $filename, $linenr, $context, $msg, [$msg_plural] )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd> 
<dt>$obj-&gt;<b>write</b>( [$domain] )</dt> 
<dd>Inherited, see &quot;Processors&quot; in Log::Report::Extract</dd>
</dl> <h2>DETAILS</h2> <h3>Scan Patterns</h3>
<p>Various template systems use different conventions for denoting strings to be translated.</p>
<p><i>Predefined for Template-Toolkit</i></p>
<p>There is not a single convention for translations in &quot;Template-Toolkit&quot; (see Template), so you need to specify which version TT you use and which function name you want to use. In extreme cases, you may even build separate translation tables by simply providing using functions.</p>
<p>For instance</p>

<pre>   pattern =&gt; 'TT2-loc'
</pre>
<p>will scan for</p>

<pre>  [% loc(&quot;msgid&quot;, key =&gt; value, ...) %]
  [% loc('msgid', key =&gt; value, ...) %]
  [% loc(&quot;msgid|plural&quot;, count, key =&gt; value, ...) %]
 
  [% INCLUDE
       title = loc('something')
   %]
 
  [% | loc(n =&gt; name) %]hi {n}[% END %]
  [% 'hi {n}' | loc(n =&gt; name) %]
</pre>
<p>For TT1, the brackets can either be '[%...%]' or '%%...%%'. The function name is treated case-sensitive. Some people prefer 'l()' or 'L()'.</p>
<p>The code needed</p>

<pre>  # during initiation of the webserver, once in your script (before fork)
  my $lexicons   = 'some-directory-for-translation-tables';
  my $translator = Log::Report::Translator::POT-&gt;new(lexicons =&gt; $lexicons);
  my $domain     = textdomain $textdomain;
  $domain-&gt;configure(translator =&gt; $translator);
  # your standard template driver
  sub handler {
     ...
     my $vars      = { ...all kinds of values... };
     $vars-&gt;{loc}  = \&amp;translate;           # &lt;--- this is extra
     my $output    = '';
     my $templater = Template-&gt;new(...);
     $templater-&gt;process($template_fn, $vars, \$output);
     print $output;
  }
  # anywhere in the same file
  sub translate {
    my $textdomain = ...;   # your choice when running xgettext-perl
    my $lang       = ...;   # how do you figure that out?
    my $msg = Log::Report::Message-&gt;fromTemplateToolkit($textdomain, @_);
    $msg-&gt;toString($lang);
  }
</pre>
<p>To generate the pod tables, run in the shell something like</p>

<pre>  xgettext-perl -p $lexicons --template TT2-loc \
      --domain $textdomain  $templates_dir
</pre>
<p>If you want to implement your own extractor --to avoid &quot;xgettext-perl&quot;-- you need to run something like this:</p>

<pre>  my $extr = Log::Report::Extract::Template-&gt;new
    ( lexicon =&gt; $output
    , charset =&gt; 'utf-8'
    , domain  =&gt; $domain
    , pattern =&gt; 'TT2-loc'
    );
  $extr-&gt;process($_) for @filenames;
  $extr-&gt;write;
</pre> <h3>Use in combination with contexts</h3>
<p>This example extends the previous with using context sensitive translations, as implemented by Log::Report::Translator::Context.</p>
<p>Let's say that the translation of some of the sentences on the website depend on the gender of the addressed person. An example of the use in a TT2 template:</p>

<pre>  [% loc(&quot;{name&lt;gender} forgot his key&quot;, name =&gt; person.name) %]
</pre>
<p>The extraction script <i>xgettext-perl</i> will expand this into two records in the PO file, respectively with msgctxt attribute 'gender=male' and 'gender=female'.</p>
<p>When your PO-files are not generated by 'xgettext-perl', you do not need a separate domain configuration file:</p>

<pre>  $domain-&gt;configure
    ( context_rules =&gt; +{gender =&gt; ['male','female']}
    , translator    =&gt; $translator
    );
</pre>
<p>When your PO-files are generated by 'xgettext-perl', you need to share the context-rules between that msgid extractor and your runtime code. That same file needs to be passed with the 'domain' parameter to the script.</p>

<pre>  # add context_rules either explicit or via 'config' filename
  $domain-&gt;configure
    ( config     =&gt; 'my/own/$domain.conf'
    , translator =&gt; $translator
    );
</pre>
<p>Now, when you generate the pages, you need to set-up the right context. In this case, we set-up the gender of the person who gets addressed. (The name 'gender' is good for examples, but quite non-descriptive. Maybe 'user_gender' is more maintainable)</p>

<pre>  $domain-&gt;setContext( +{gender =&gt; 'male'} );  # or ('gender=male')
  $domain-&gt;setContext( &quot;gender=male&quot; );        # same
</pre> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon distribution version 1.12, built on April 18, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>Copyrights 2007-2025 by [Mark Overmeer &lt;markov@cpan.org&gt;]. For other contributors see ChangeLog.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself. See <i>http://dev.perl.org/licenses/</i></p>
