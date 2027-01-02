---
title: "Log::Report::Template(3)"
name: "log-report-template"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-template/"
description: "Log::Report::Template – Template Toolkit with translations"
---

<p>Log::Report::Template – Template Toolkit with translations</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Template
   is a Template
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Log::Report::Template;
  my $templater = Log::Report::Template-&gt;new(%config);
  $templater-&gt;addTextdomain(name =&gt; "Tic", lexicons =&gt; ...);
  $templater-&gt;process('template_file.tt', \%vars, \$output);</code></pre><h2>DESCRIPTION</h2>
<p>This module extends Template, which is the core of Template Toolkit. The main addition is support for translations via the translation framework offered by Log::Report.</p>
<p>You add translations to a template system, by adding calls to some translation function (by default called loc()) to your template text. That function will perform dark magic to collect the translation from translation tables, and fill in values. For instance:</p>

<pre>  [% price = 3.14 %]
  E&lt;lt&gt;divE&lt;gt&gt;Price: [% price %]E&lt;lt&gt;/divE&lt;gt&gt;          # no translation
  E&lt;lt&gt;divE&lt;gt&gt;[% loc(&quot;Price: {price}&quot;) %]E&lt;lt&gt;/divE&lt;gt&gt; # translation optional
</pre>
<p>It's quite a lot of work to make your templates translatable. Please read the &quot;DETAILS&quot; section before you start using this module.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new translator object. You may pass the %options as HASH or PAIRS. By convension, all basic Template Toolkit options are in capitals. Read Template::Config about what they mean. Extension options provided by this module are all in lower-case. <p>In a web-environment, you want to start this before your webserver starts forking.</p>  <pre> -Option           --Default
  modifiers          []
  processing_errors  'NATIVE'
  template_syntax    'HTML'
  textdomain_class   Log::Report::Template::Textdomain
  translate_to       undef
    </pre> </dd>
</dl> <dl> 
<dt>modifiers =&gt; \@modifiers</dt> 
<dd>Add @modifiers to the default set. Modifiers are part of the formatting process, when values get inserted in the translated string. Read &quot;Formatter value modifiers&quot;.</dd> 
<dt>processing_errors =&gt; 'NATIVE'|'EXCEPTION'</dt> 
<dd>The Template Toolkit infrastructure handles errors carefully: &quot;undef&quot; is returned and you need to call <b>error()</b> to collect it.</dd> 
<dt>template_syntax =&gt; 'UNKNOWN'|'HTML'</dt> 
<dd>Linked to String::Print::new(encode_for): the output of the translation is HTML encoded unless the inserted value name ends on &quot;_html&quot;. Read &quot;Translation into HTML&quot;</dd> 
<dt>textdomain_class =&gt; CLASS</dt> 
<dd>Use your own extension to Log::Report::Template::Textdomain.</dd> 
<dt>translate_to =&gt; LANGUAGE</dt> 
<dd>Globally set the output language of template processing. Usually, this is derived from the logged-in user setting or browser setting. See <b>translateTo()</b>.</dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>formatter</b>()</dt> 
<dd>Get the &quot;String::Print&quot; object which formats the messages.</dd> 
<dt>$obj-&gt;<b>translateTo</b>( [$language] )</dt> 

</dl> <h3>Handling text domains</h3>
<dl> 
<dt>$obj-&gt;<b>addTextdomain</b>(%options)</dt> 
<dd>Create a new Log::Report::Template::Textdomain object. See its new() method for the options. <p>Additional facts about the options: you may specify &quot;only_in_directory&quot; as a path. Those directories must be in the INCLUDE_PATH as well. The (domain) &quot;name&quot; must be unique, and the &quot;function&quot; not yet in use.</p> <p>When the code also uses this textdomain, then that configuration will get extended with this configuration.</p> <p>» example:</p>  <pre>  my $domain = $templater-&gt;addTextdomain(
    name     =&gt; 'my-project',
    function =&gt; 'loc',   # default
  );
    </pre> </dd> 
<dt>$obj-&gt;<b>domain</b>($name)</dt> 
<dd>Returns the textdomain with the specified $name.</dd> 
<dt>$obj-&gt;<b>domains</b>()</dt> 
<dd>Returns a LIST with all defined textdomains, unsorted.</dd> 
<dt>$obj-&gt;<b>extract</b>(%options)</dt> 
<dd>Extract message ids from the templates, and register them to the lexicon. Read section &quot;Extracting PO-files&quot; how to use this method. <p>Show statistics will be show when the Log::Report more is VERBOSE or DEBUG.</p>  <pre> -Option        --Default
  charset         'UTF-8'
  filename_match  qr/\.tt2?$/
  filenames       undef
  write_tables    &lt;C&lt;true&gt;&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; CHARSET</dt> 
 
<dt>filename_match =&gt; RegEx</dt> 
<dd>Process all files from the INCLUDE_PATH directories which match this regular expression.</dd> 
<dt>filenames =&gt; $file|\@files</dt> 
<dd>By default, all filenames from the INCLUDE_PATH directories which match the &quot;filename_match&quot; are processed, but you may explicitly create a subset by hand.</dd> 
<dt>write_tables =&gt; BOOLEAN</dt> 
<dd>When &quot;false&quot;, the po-files will not get updated.</dd>
</dl>  <h3>Template filters</h3>
<p>Some common activities in templates are harder when translation is needed. A few TT filters are provided to easy the process.</p>
<dl> 
<dt>Filter: cols</dt> 
<dd>A typical example of an HTML component which needs translation is  <pre>  E&lt;lt&gt;trE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;Price:E&lt;lt&gt;/tdE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;20 £E&lt;lt&gt;/tdE&lt;gt&gt;E&lt;lt&gt;/trE&lt;gt&gt;
    </pre> <p>Both the price text as value need to be translated. In plain perl (with Log::Report) you would write</p>  <pre>  __x&quot;Price: {price £}&quot;, price =&gt; $product-&gt;price   # or
  __x&quot;Price: {p.price £}&quot;, p =&gt; $product;
    </pre> <p>In HTML, there seems to be the need for two separate translations, may in the program code. This module (actually String::Print) can be trained to convert money during translation, because '£' is a modifier. The translation for Dutch (via a PO table) could be</p>  <pre>  &quot;Prijs: {p.price €}&quot;
    </pre> <p>SO: we want to get both table fields in one translation. Try this:</p>  <pre>  E&lt;lt&gt;trE&lt;gt&gt;[% loc(&quot;Price:\t{p.price £}&quot; | cols %]E&lt;lt&gt;/trE&lt;gt&gt;
    </pre> <p>In the translation table, you have to place the tabs (backslash-t) as well.</p> <p>There are two main forms of &quot;cols&quot;. The first form is the containerizer: pass 'cols' a list of container names. The fields in the input string (as separated by tabs) are wrapped in the named container. The last container name will be reused for all remaining columns. By default, everything is wrapped in 'td' containers.</p>  <pre>  &quot;a\tb\tc&quot; | cols             E&lt;lt&gt;tdE&lt;gt&gt;aE&lt;lt&gt;/tdE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;bE&lt;lt&gt;/tdE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;cE&lt;lt&gt;/tdE&lt;gt&gt;
  &quot;a\tb\tc&quot; | cols('td')       same
  &quot;a\tb\tc&quot; | cols('th', 'td') E&lt;lt&gt;thE&lt;gt&gt;aE&lt;lt&gt;/thE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;bE&lt;lt&gt;/tdE&lt;gt&gt;E&lt;lt&gt;tdE&lt;gt&gt;cE&lt;lt&gt;/tdE&lt;gt&gt;
  &quot;a&quot;       | cols('div')      E&lt;lt&gt;divE&lt;gt&gt;aE&lt;lt&gt;/divE&lt;gt&gt;
  loc(&quot;a&quot;)  | cols('div')      E&lt;lt&gt;divE&lt;gt&gt;xxxxE&lt;lt&gt;/divE&lt;gt&gt;
    </pre> <p>The second form has one pattern, which contains (at least one) $1 replacement positions. Missing columns for positional parameters will be left blank.</p>  <pre>  &quot;a\tb\tc&quot; | cols('#$3#$1#')  #c#a#
  &quot;a&quot;       | cols('#$3#$1#')  ##a#
  loc(&quot;a&quot;)  | cols('#$3#$1#')  #mies#aap#
    </pre> </dd> 
<dt>Filter: br</dt> 
<dd>Some translations will produce more than one line of text. Add '&lt;br&gt;' after each of them.  <pre>  [% loc('intro-text') | br %]
  [% | br %][% intro_text %][% END %]
  [% FILTER br %][% intro_text %][% END %]
    </pre> </dd>
</dl> <h3>Formatter value modifiers</h3>
<p>Modifiers simplify the display of values. Read the section about modifiers in String::Print. Here, only some examples are shown.</p>
<p>You can achieve the same transformation with TT vmethods, or with the perl code which drives your website. The advantange is that you can translate them. And they are quite readible.</p>
<dl> 
<dt>POSIX format &quot;%-10s&quot;, &quot;%2.4f&quot;, etc</dt> 
<dd>Exactly like format of the perl's internal printf() (which is actually being called to do the formatting) <p>Examples:</p>  <pre>  # pi in two decimals
  [% loc(&quot;π = {pi %.2f}&quot;, pi =&gt; 3.14157) %]
  # show int, no fraction. filesize is a template variable
  [% loc(&quot;file size {size %d}&quot;, size =&gt; filesize + 0.5) %]
    </pre> </dd> 
<dt>BYTES</dt> 
<dd>Convert a file size into a nice human readible format. <p>Examples:</p>  <pre>  # filesize and fn are passed as variables to the templater
  [% loc(&quot;downloaded {size BYTES} {fn}\n&quot;, size =&gt; fs, fn =&gt; fn) %]
  # may produce:   &quot;  0 B&quot;, &quot;25 MB&quot;, &quot;1.5 GB&quot;, etc
    </pre> </dd> 
<dt>Time-formatting YEAR, DATE, TIME, DT</dt> 
<dd>Accept various time syntaxes as value, and translate them into standard formats: year only, date in &quot;YYYY-MM-DD&quot;, time as &quot;HH::MM::SS&quot;, and various DateTime formats: <p>Examples:</p>  <pre>  # shows 'Copyright 2017'
  [% loc(&quot;Copyright {today YEAR}&quot;, today =&gt; '2017-06-26') %]
  # shows 'Created: 2017-06-26'
  [% loc(&quot;Created: {now DATE}&quot;, now =&gt; '2017-06-26 00:24:15') %]
  # shows 'Night: 00:24:15'
  [% loc(&quot;Night: {now TIME}&quot;, now =&gt; '2017-06-26 00:24:15') %]
  # shows 'Mon Jun 26 00:28:50 CEST 2017'
  [% loc(&quot;Stamp: {now DT(ASC)}&quot;, now =&gt; 1498429696) %]
    </pre> </dd> 
<dt>Default //&quot;string&quot;, //'string', or //word</dt> 
<dd>When a parameter has no value or is an empty string, the word or string will take its place.  <pre>  [% loc(&quot;visitors: {count //0}&quot;, count =&gt; 3) %]
  [% loc(&quot;published: {date DT//'not yet'}&quot;, date =&gt; '') %]
  [% loc(&quot;copyright: {year//2017 YEAR}&quot;, year =&gt; '2018') %]
  [% loc(&quot;price: {price//5 EUR}&quot;, price =&gt; product.price %]
  [% loc(&quot;price: {price EUR//unknown}&quot;, price =&gt; 3 %]
    </pre> </dd>
</dl> <h3>Template (Toolkit) base-class</h3>
<p>The details of the following functions can be found in the Template manual page. They are included here for reference only.</p>
<dl> 
<dt>$obj-&gt;<b>error</b>()</dt> 
<dd>If the 'processing_errors' option is 'NATIVE' (default), you have to collect the error like this:  <pre>  $tt-&gt;process($template_fn, $vars, ...)
     or die $tt-&gt;error;
    </pre> <p>When the 'procesing_errors' option is set to 'EXCEPTION', the error is translated into a Log::Report::Exception:</p>  <pre>  use Log::Report;
  try { $tt-&gt;process($template_fn, $vars, ...) };
  print $@-&gt;wasFatal if $@;
    </pre> <p>In the latter solution, the <b>try()</b> is probably only on the level of the highest level: the request handler which catches all kinds of serious errors at once.</p> </dd> 
<dt>$obj-&gt;<b>process</b>( $template, [\%vars, $output, \%options] )</dt> 
<dd>Process the $template into $output, filling in the %vars.</dd>
</dl> <h2>DETAILS</h2> <h3>Textdomains</h3>
<p>This module uses standard gettext PO-translation tables via the Log::Report::Lexicon distribution. An important role here is for the 'textdomain': the name of the set of translation tables.</p>
<p>For code, you say &quot;use Log::Report '&lt;textdomain&gt;;&quot; in each related module (pm file). We cannot do achieve comparible syntax with Template Toolkit: you must specify the textdomain before the templates get processed.</p>
<p>Your website may contain multiple separate sets of templates. For instance, a standard website implementation with some local extensions. The only way to get that to work, is by using different translation functions: one textdomain may use '<b>loc()</b>', where an other uses '<b>trans()</b>'.</p>
<p><i>Integration with Template::Toolkit</i></p>
<p>Instead of Template, from Template::Toolkit, you use its extension Log::Report::Template.</p>

<pre>  # during initiation of the webserver, once in your script (before fork)
  my $lexicons   = 'some-directory-for-translation-tables';
  my $pots = Log::Report::Translator::POT-&gt;new(lexicons =&gt; $lexicons);
  my $templater  = Log::Report::Template-&gt;new(...);
  my $domain     = $templater-&gt;addTextdomain(
      name     =&gt; $domainname,
      function =&gt; 'loc',
  );
  $domain-&gt;configure(translator =&gt; $pots);
  # part of the processing per page
  $vars{translate_to} = 'nl_NL.utf8';
  $templater-&gt;process($template, \%vars, \$output);
</pre>
<p>When you use the same domain for both templates as source code, then be aware that there is only one place where you can configure the domain. This may be in the code. When you use a separate domain for the templates, then you configure as shown above.</p>
<p><i>Template::Toolkit in Dancer2</i></p>
<p>When you use Dancer2, you need to connect the text domain with</p>

<pre>  my $domain = (engine 'template')-&gt;addTextdomain(
      name       =&gt; 'isaas',
      function   =&gt; 'loc',
  );
</pre>
<p>And in file &quot;config.ini&quot;:</p>

<pre>  template: &quot;TTLogReport&quot;
  engines:
    template:
      TTLogReport:
</pre>
<p>This &quot;TTLogReport&quot; refers to module Dancer2::Template::TTLogReport, which is part of distribution &quot;Log-Report&quot;.</p> <h3>Supported syntax</h3>
<p><i>Translation syntax</i></p>
<p>Let say that your translation function is called 'loc', which is the default name. Then, you can use that name as simple function.</p>
<p>In these examples, &quot;PAIRS&quot; is a list of values to be inserted in the &quot;msgid&quot; string. When the &quot;msgid&quot; is specified with a &quot;plural&quot; alternative, then a &quot;COUNTER&quot; value is required to indicate which alternative is required.</p>

<pre>  [% loc(&quot;msgid&quot;, PAIRS) %]
  [% loc('msgid', PAIRS) %]
  [% loc(&quot;msgid|plural&quot;, COUNTER, PAIRS) %]
  [% loc(&quot;msgid|plural&quot;, _count =&gt; COUNTER, PAIRS) %]
  [% INCLUDE
       title = loc('something')
   %]
</pre>
<p>But also as filter. Although filters and functions work differently internally in Template Toolkit, it is convenient to permit both syntaxes.</p>

<pre>  [% | loc(PAIRS) %]msgid[% END %]
  [% 'msgid' | loc(PAIRS) %]
  [% &quot;msgid&quot; | loc(PAIRS) %]
  [% &quot;msgid|plural&quot; | loc(COUNTER, PAIRS) %]
  [% &quot;msgid|plural&quot; | loc(_count =&gt; COUNTER, PAIRS) %]
  [% FILTER loc %]msgid[% END %]
  [% FILTER loc(COUNTER, PAIRS) %]msgid|plural[% END %]
</pre>
<p>As examples</p>

<pre>  [% loc(&quot;hi {n}&quot;, n =&gt; name) %]
  [% | loc(n =&gt; name) %]hi {n}[% END %]
  [% &quot;hi {n}&quot; | loc(n =&gt; name) %]
  [% loc(&quot;one person|{_count} people&quot;, size) %]
  [% | loc(size) %]one person|{_count} people[% END %]
  [% 'one person|{_count} people' | loc(size) %]
</pre>
<p>These syntaxes work exacly like translations with Log::Report for your Perl programs. Compare this with:</p>

<pre>  __x&quot;hi {n}&quot;, n =&gt; name;    # equivalent to
  __x(&quot;hi {n}&quot;, n =&gt; name);  # replace __x() by loc()
</pre>
<p><i>Translation syntax, more magic</i></p>
<p>With TT, we can add a simplificition which we cannot offer for Perl translations: TT variables are dynamic and stored in the stash which we can access. Therefore, we can lookup &quot;accidentally&quot; missed parameters.</p>

<pre>  [% SET name = 'John Doe' %]
  [% loc(&quot;Hi {name}&quot;, name =&gt; name) %]  # looks silly
  [% loc(&quot;Hi {name}&quot;) %]                # uses TT stash directly
</pre>
<p>Sometimes, computation of objects is expensive: you never know. So, you may try to avoid repeated computation. In the follow example, &quot;soldOn&quot; is collected/computed twice:</p>

<pre>  [% IF product.soldOn %]
  E&lt;lt&gt;tdE&lt;gt&gt;[% loc(&quot;Sold on {product.soldOn DATE}&quot;)E&lt;lt&gt;/tdE&lt;gt&gt;
  [% END %]
</pre>
<p>The performance is predictable optimal with:</p>

<pre>  [% sold_on = product.soldOn; IF sold_on %]
  E&lt;lt&gt;tdE&lt;gt&gt;[% loc(&quot;Sold on {sold_on DATE}&quot;)E&lt;lt&gt;/tdE&lt;gt&gt;
  [% END %]
</pre>
<p><i>Translation into HTML</i></p>
<p>Usually, when data is passed from the program's internal to the template, it should get encoded into HTML to escape some characters. Typical TT code:</p>

<pre>  Title: [% title | html %]
</pre>
<p>When your insert is produced by the localizer, you can do this as well (set &quot;template_syntax&quot; to 'UNKNOWN' first)</p>

<pre>  [% loc(&quot;Title: {t}&quot;, t =&gt; title) | html %]
</pre>
<p>The default TT syntax is 'HTML', which will circumvent the need to use the html filter. In that default case, you only say:</p>

<pre>  [% loc(&quot;Title: {t}&quot;, t =&gt; title) %]
  [% loc(&quot;Title: {title}&quot;) %]  # short form, see previous section
</pre>
<p>When the title is already escaped for HTML, you can circumvent that by using tags which end on 'html':</p>

<pre>  [% loc(&quot;Title: {t_html}&quot;, t_html =&gt; title) %]
  [% SET title_html = html(title) %]
  [% loc(&quot;Title: {title_html}&quot;) %]
</pre> <h3>Extracting PO-files</h3>
<p>You may define a textdomain without doing any translations (yet) However, when you start translating, you will need to maintain translation tables which are in PO-format. PO-files can be maintained with a wide variety of tools, for instance poedit, Pootle, virtaal, GTranslator, Lokalize, or Webtranslateit.</p>
<p><i>Setting-up translations</i></p>
<p>Start with desiging a domain structure. Probably, you want to create a separate domain for the templates (external texts in many languages) and your Perl program (internal texts with few languages).</p>
<p>Pick a lexicon directory, which is also inside your version control setup, for instance your GIT repository. Some po-editors can work together with various version control systems.</p>
<p>Now, start using this module. There are two ways: either by creating it as object, or by extension.</p>

<pre>  ### As object
  # Somewhere in your code
  use Log::Report::Template;
  my $templater = Log::Report::Template-&gt;new(%config);
  $templater-&gt;addTextdomain(...);
  $templater-&gt;process('template_file.tt', \%vars); # runtime
  $templater-&gt;extract(...);    # rarely, &quot;off-line&quot;
</pre>
<p>Some way or another, you want to be able to share the creation of the templater and configuration of the textdomain between the run-time use and the irregular (off-line) extraction of msgids.</p>
<p>The alternative is via extension:</p>

<pre>  ### By extension
  # Somewhere in your code:
  use My::Template;
  my $templater = My::Template-&gt;new;
  $templater-&gt;process('template_file.tt', \%vars);
  # File lib/My/Template.pm
  package My::Template;
  use parent 'Log::Report::Template';
  sub init($) {
     my ($self, $args) = @_;
     # add %config into %$args
     $self-&gt;SUPER::init($args);
     $self-&gt;addTextdomain(...);
     $self;
  }
  1;
</pre>
<p>The second solution requires a little bit of experience with OO, but is easier to maintain and to share.</p>
<p><i>adding a new language</i></p>
<p>The first time you run <b>extract()</b>, you will see a file being created in &quot;$lexicon/$textdomain-$charset.po&quot;. That file will be left empty: copy it to start a new translation.</p>
<p>There are many ways to structure PO-files. Which structure used, is detected automatically by Log::Report::Lexicon. My personal preference is &quot;$lexicon/$textdomain/$language-$charset.po&quot;. On Unix-like systems, you would do:</p>

<pre>  # Start a new language
  mkdir mylexicon/mydomain
  cp mylexicon/mydomain-utf8.po mylexicon/mydomain/nl_NL-utf8.po
  # fill the nl_NL-utf8.po file with the translation
  poedit mylexicon/mydomain/nl_NL-utf8.po
  # add the file to your version control system
  git add mylexicon/mydomain/nl_NL-utf8.po
</pre>
<p>Now, when your program sets the locale to 'nl-NL', it should start translating to Dutch. If it doesn't, it is not always easy to figure-out what is wrong...</p>
<p><i>Keeping translations up to date</i></p>
<p>You have to call <b>extract()</b> when msgids have changed or added, to have the PO-tables updated. The language specific tables will get updated automatically... look for msgids which are 'fuzzy' (need update)</p>
<p>You may also use the external program &quot;xgettext-perl&quot;, which is shipped with the Log::Report::Lexicon distribution.</p>
<p><i>More performance via MO-files</i></p>
<p>PO-files are quite large. You can reduce the translation table size by creating a binary &quot;MO&quot;-file for each of them. Log::Report::Lexicon will prefer mo files, if it encounters them, but generation is not (yet) organized via Log::Report components. Search for &quot;msgfmt&quot; as separate tool or CPAN module.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: directory $dir not in INCLUDE_PATH, used by $option</dt> 
<dd>Cast by addTextdomain()</dd> 
<dt>Error: illegal value '$value' for 'processing_errors' option</dt> 
<dd>Cast by new()</dd> 
<dt>Error: translation function '$func' already in use by textdomain '$name'</dt> 
<dd>Cast by addTextdomain()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Template version 1.04, built on November 04, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2017-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
