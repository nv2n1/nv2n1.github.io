---
title: "Log::Report::Translator::POT(3)"
name: "log-report-translator-pot"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-translator-pot/"
description: "Log::Report::Translator::POT – translation based on POT files"
---

<p>Log::Report::Translator::POT – translation based on POT files</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Translator::POT
   is a Log::Report::Translator
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # internal use
  my $msg = Log::Report::Message-&gt;new(
        _msgid  =&gt; "Hello World\n",
    _domain =&gt; 'my-domain',
  );
  print Log::Report::Translator::POT
     -&gt;new(lexicons =&gt; $dir)
     -&gt;translate($msg, 'nl-BE');
  # normal use (end-users view in the program's ::main)
  textdomain 'my-domain',
    translator =&gt;  Log::Report::Translator::POT-&gt;new(lexicon =&gt; $dir);
  print __"Hello World\n";</code></pre><h2>DESCRIPTION</h2>
<p>Translate a message by directly accessing POT files. The files will load lazily (unless forced). This module accesses the PO's in a compact way, using Log::Report::Lexicon::POTcompact, which is much more efficient than Log::Report::Lexicon::PO.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Translator.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Translator.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Translator.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>   <pre> -Option  --Default
  charset   &lt;C&lt;undef&gt;&gt;
  lexicons  &lt;see text&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>Enforce character set for files. We default to reading the character-set as defined in the header of each PO file.</dd> 
<dt>lexicons =&gt; DIRECTORY</dt> 
<dd>The DIRECTORY where the translations can be found. See Log::Report::Lexicon::Index for the expected structure of such DIRECTORY. <p>The default is based on the location of the module which instantiates this translator. The filename of the module is stripped from its &quot;.pm&quot; extension, and used as directory name. Within that directory, there must be a directory named &quot;messages&quot;, which will be the root directory of a Log::Report::Lexicon::Index.</p> </dd>
</dl> <p>» example: default lexicon directory</p>

<pre>  # file xxx/perl5.8.8/My/Module.pm
  use Log::Report 'my-domain',
    translator =&gt; Log::Report::Translator::POT-&gt;new;
  # lexicon now in xxx/perl5.8.8/My/Module/messages/
</pre> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Log::Report::Translator.</p>
<dl> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>Returns the default charset, which can be overrule by the locale.</dd> 
<dt>$obj-&gt;<b>lexicons</b>()</dt> 
<dd>Returns a list of Log::Report::Lexicon::Index objects, where the translation files may be located.</dd>
</dl> <h3>Translating</h3>
<p>Extends &quot;Translating&quot; in Log::Report::Translator.</p>
<dl> 
<dt>$obj-&gt;<b>load</b>($domain, $locale)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Translator</dd> 
<dt>$obj-&gt;<b>translate</b>($msg, $lang, $context)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Translator</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: You have to upgrade Log::Report::Lexicon to at least 1.00</dt> 
<dd>Cast by new()</dd> 
<dt>Info: read table $filename as $class for $dname in $locale</dt> 
<dd>Cast by translate()</dd> 
<dt>Error: unknown translation table extension '$ext' in $filename</dt> 
<dd>Cast by translate()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
