---
title: "Log::Report::Translator(3)"
name: "log-report-translator"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-translator/"
description: "Log::Report::Translator – base implementation for translating messages"
---

<p>Log::Report::Translator – base implementation for translating messages</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Translator is extended by
   Log::Report::Translator::Gettext
   Log::Report::Translator::POT
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # internal infrastructure
  my $msg = Log::Report::Message-&gt;new(_msgid =&gt; "Hello World\n");
  print Log::Report::Translator-&gt;new(...)-&gt;translate($msg);
  # normal use
  textdomain 'my-domain',
    translator =&gt; Log::Report::Translator-&gt;new;  # default
  print __"Hello World\n";</code></pre><h2>DESCRIPTION</h2>
<p>A module (or distribution) has a certain way of translating messages, usually &quot;gettext&quot;. The translator is based on some &quot;textdomain&quot; for the message, which can be specified as option per text element, but usually is package scoped.</p>
<p>This base class does not translate at all: it will use the MSGID (and MSGID_PLURAL if available). It's a nice fallback if the language packs are not installed.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 

</dl> <h3>Attributes</h3> <h3>Translating</h3>
<dl> 
<dt>$obj-&gt;<b>load</b>($domain, $locale)</dt> 
<dd>Load the translation information in the text $domain for the indicated $locale. Multiple calls to <b>load()</b> should not cost significant performance: the data must be cached.</dd> 
<dt>$obj-&gt;<b>translate</b>( $message, [$language, $ctxt] )</dt> 
<dd>Returns the translation of the $message, a Log::Report::Message object, based on the current locale. <p>Translators are permitted to peek into the internal HASH of the message object, for performance reasons.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report version 1.46, built on June 16, 2026. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2026 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
