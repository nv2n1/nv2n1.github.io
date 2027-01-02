---
title: "Log::Report::Lexicon::POTcompact(3)"
name: "log-report-lexicon-potcompact"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-potcompact/"
description: "Log::Report::Lexicon::POTcompact – use translations from a POT file"
---

<p>Log::Report::Lexicon::POTcompact – use translations from a POT file</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Lexicon::POTcompact
   is a Log::Report::Lexicon::Table
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # using a PO table efficiently
  my $pot = Log::Report::Lexicon::POTcompact-&gt;read('po/nl.po')
     or die;
  my $header = $pot-&gt;msgid('');
  print $pot-&gt;msgstr('msgid', 3);</code></pre><h2>DESCRIPTION</h2>
<p>This module is translating, based on PO files. PO files are used to store translations in humanly readable format for most of existing translation frameworks, like GNU gettext and Perl's Maketext.</p>
<p>Internally, this module tries to be as efficient as possible: high speed and low memory foot-print. You will not be able to sub-class this class cleanly.</p>
<p>If you like to change the content of PO files, then use Log::Report::Lexicon::POT.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Lexicon::Table.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Lexicon::Table.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$class-&gt;<b>read</b>($filename, %options)</dt> 
<dd>Read the POT table information from $filename, as compact as possible. Comments, plural-form, and such are lost on purpose: they are not needed for translations.  <pre> -Option --Default
  charset  undef
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>When the charset is not specified, it will be taken from the content-type field in the po-file header.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the name of the source file for this data.</dd> 
<dt>$obj-&gt;<b>originalCharset</b>()</dt> 
<dd>[1.09] Returns the character-set of the strings found in the file. They will get translated into utf8 before being used in Perl.</dd>
</dl> <h3>Managing PO's</h3>
<p>Extends &quot;Managing PO's&quot; in Log::Report::Lexicon::Table.</p>
<p><i>Translation</i></p>
<p>Extends &quot;Translation&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>msgid</b>( STRING, [$msgctxt] )</dt> 
<dd>Lookup the translations with the &quot;STRING&quot;. Returns a SCALAR, when only one translation is known, and an ARRAY wherein there are multiple. Returns &quot;undef&quot; when the translation is not defined. Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>msgstr</b>( $msgid, [$count, [$msgctxt] )</dt> 
<dd>Returns the translated string for $msgid. When not specified, $count is 1 (the single form). Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd>
</dl>
<p><i>Administration</i></p>
<p>Extends &quot;Administration&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>($po)</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>header</b>($field)</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>nrPlurals</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>pluralIndex</b>($count)</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>setupPluralAlgorithm</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>translations</b>( [$active] )</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot detect charset in $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read from file $fn (unknown charset): $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read in $charset from file $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Error: header not found for charset in $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Error: invalid plural-form algorithm '$alg'</dt> 
<dd>Cast by setupPluralAlgorithm()</dd> 
<dt>Error: only acceptable parameter is 'ACTIVE'</dt> 
<dd>Cast by translations()</dd> 
<dt>Warning: string '$text' not between quotes at $location</dt> 
<dd>Cast by msgstr()</dd> 
<dt>Error: there is no Plural-Forms field in the header, but needed</dt> 
<dd>Cast by pluralIndex()</dd> 
<dt>Error: unsupported charset $charset in $fn</dt> 
<dd>Cast by read()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
