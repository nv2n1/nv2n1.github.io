---
title: "Log::Report::Translator::Gettext(3)"
name: "log-report-translator-gettext"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-translator-gettext/"
description: "Log::Report::Translator::Gettext – the GNU gettext infrastructure"
---

<p>Log::Report::Translator::Gettext – the GNU gettext infrastructure</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Translator::Gettext
   is a Log::Report::Translator
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # normal use (end-users view)
  textdomain 'my-domain',
    translator =&gt; Log::Report::Translator::Gettext-&gt;new;
  print __"Hello World\n";  # language determined by environment
  # internal use
  my $msg = Log::Report::Message-&gt;new(
    _msgid      =&gt; "Hello World\n",
    _textdomain =&gt; 'my-domain',
  );
  print Log::Report::Translator::Gettext-&gt;new
      -&gt;translate($msg, 'nl-BE');</code></pre><h2>DESCRIPTION</h2>
<p>UNTESTED!!! PLEASE CONTRIBUTE!!! Translate a message using the GNU gettext infrastructure.</p>
<p>Guido Flohr reports: be aware that Locale::gettext is only a binding for the C library libintl and depends on its features. That means that your module will effectively only run on GNU systems and maybe on Solaris (depending on the exact version), because only these systems provide the plural handling functions <b>ngettext()</b>, <b>dngettext()</b> and <b>dcngettext()</b>. Sooner or later you will probably also need <b>bind_textdomain_codeset()</b> which is also only available on certain systems.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Translator.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Translator.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Translator.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Translator</dd>
</dl> <h3>Accessors</h3>
<p>Extends &quot;Accessors&quot; in Log::Report::Translator.</p> <h3>Translating</h3>
<p>Extends &quot;Translating&quot; in Log::Report::Translator.</p>
<dl> 
<dt>$obj-&gt;<b>load</b>($domain, $locale)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Translator</dd> 
<dt>$obj-&gt;<b>translate</b>($msg, $lang, $ctxt)</dt> 
<dd>Inherited, see &quot;Translating&quot; in Log::Report::Translator</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
