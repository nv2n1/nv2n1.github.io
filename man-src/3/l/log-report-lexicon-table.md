---
title: "Log::Report::Lexicon::Table(3)"
name: "log-report-lexicon-table"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-table/"
description: "Log::Report::Lexicon::Table – generic interface to translation tables"
---

<p>Log::Report::Lexicon::Table – generic interface to translation tables</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Lexicon::Table is extended by
   Log::Report::Lexicon::MOTcompact
   Log::Report::Lexicon::POT
   Log::Report::Lexicon::POTcompact
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # use one of the extensions, for instance:
  my $pot = Log::Report::Lexicon::POT-&gt;read('po/nl.po', charset =&gt; 'utf-8')
         or panic;</code></pre><h2>DESCRIPTION</h2>
<p>This base class defines the generic interface for translation tables.</p>
<p>Currently, there are three extensions:</p>
<ul> <li>Log::Report::Lexicon::POT <p>This is a relatively heavy implementation, used to read but also to write PO files. It is used by <i>xgettext-perl</i>, for instance, to administer the collection of discovered msgid's.</p> </li> <li>Log::Report::Lexicon::POTcompact <p>Light-weighted read-only access to PO-file information.</p> </li> <li>Log::Report::Lexicon::MOTcompact <p>Read-only access to MO-file information. These binary MO-files are super efficient.</p> </li>
</ul> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 

</dl> <h3>Attributes</h3> <h3>Managing PO's</h3>
<p><i>Translation</i></p>
<dl> 
<dt>$obj-&gt;<b>msgid</b>( STRING, [$msgctxt] )</dt> 
<dd>Lookup the Log::Report::Lexicon::PO with the &quot;STRING&quot;. Returns &quot;undef&quot; when not defined.</dd> 
<dt>$obj-&gt;<b>msgstr</b>( $msgid, [$count, $msgctxt] )</dt> 
<dd>Returns the translated string for $msgid. When not specified, $count is 1.</dd>
</dl>
<p><i>Administration</i></p>
<dl> 
<dt>$obj-&gt;<b>add</b>($po)</dt> 
<dd>Add the information from a $po into this POT. If the msgid of the $po is already known, that is an error.</dd> 
<dt>$obj-&gt;<b>header</b>($field)</dt> 
<dd>The translation of a blank MSGID is used to store a MIME header, which contains some meta-data. The $field value is looked-up (case-insensitive) and returned.</dd> 
<dt>$obj-&gt;<b>nrPlurals</b>()</dt> 
<dd>Returns the number of plurals, when not known then '2'.</dd> 
<dt>$obj-&gt;<b>pluralIndex</b>($count)</dt> 
<dd>Returns the msgstr index used to translate a value of $count.</dd> 
<dt>$obj-&gt;<b>setupPluralAlgorithm</b>()</dt> 
<dd>This method needs to be called after setting (reading or creating) a new table header, to interpret the plural algorithm as specified in the &quot;Plural-Forms&quot; header field. [1.09] The header field is not required when not used. <p>A full list of plural forms per language can be found at &lt;https://docs.translatehouse.org/projects/localization-guide/en/latest/l10n/pluralforms.html&gt;</p> </dd> 
<dt>$obj-&gt;<b>translations</b>( [$active] )</dt> 
<dd>Returns a list with all defined Log::Report::Lexicon::PO objects. When the string $active is given as parameter, only objects which have references are returned.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: invalid plural-form algorithm '$alg'</dt> 
<dd>Cast by setupPluralAlgorithm()</dd> 
<dt>Error: only acceptable parameter is 'ACTIVE'</dt> 
<dd>Cast by translations()</dd> 
<dt>Error: there is no Plural-Forms field in the header, but needed</dt> 
<dd>Cast by pluralIndex()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
