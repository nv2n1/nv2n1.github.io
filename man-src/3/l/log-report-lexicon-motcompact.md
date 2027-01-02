---
title: "Log::Report::Lexicon::MOTcompact(3)"
name: "log-report-lexicon-motcompact"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-motcompact/"
description: "Log::Report::Lexicon::MOTcompact – use translations from an MO file"
---

<p>Log::Report::Lexicon::MOTcompact – use translations from an MO file</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Lexicon::MOTcompact
   is a Log::Report::Lexicon::Table
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # using a MO table efficiently
  my $mot = Log::Report::Lexicon::MOTcompact-&gt;read('mo/nl.mo')
     or die;
  my $header = $mot-&gt;msgid('');
  print $mot-&gt;msgstr($msgid, 3);</code></pre><h2>DESCRIPTION</h2>
<p>This module is translating, based on MO files (binary versions of the PO files, the &quot;Machine Object&quot; format)</p>
<p>Actually, this module is not &quot;compact&quot; anymore: not trading off speed for memory. That may change again in the future.</p>
<p>To get a MO file, you first need a PO file. Then run <i>msgfmt</i>, which is part of the gnu gettext package.</p>

<pre>  msgfmt -cv -o $domain.mo $domain.po
  # -c = --check-format &amp; --check-header &amp; --check-domain
  # -v = --verbose
  # -o = --output-file
</pre>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Lexicon::Table.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Lexicon::Table.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Inherited, see &quot;Constructors&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$class-&gt;<b>read</b>($filename, %options)</dt> 
<dd>Read the MOT table information from $filename.  <pre> -Option --Default
  charset  &lt;from header&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The character-set which is used for the file. When not specified, it is taken from the &quot;Content-Type&quot; field in the PO-file.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the name of the source file for this data.</dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>Returns a HASH of all defined PO objects, organized by msgid. Please try to avoid using this: use <b>msgid()</b> for lookup.</dd> 
<dt>$obj-&gt;<b>originalCharset</b>()</dt> 
<dd>Returns the character-set as found in the PO-file. The strings are converted into utf8 before you use them in the program.</dd>
</dl> <h3>Managing PO's</h3>
<p>Extends &quot;Managing PO's&quot; in Log::Report::Lexicon::Table.</p>
<p><i>Translation</i></p>
<p>Extends &quot;Translation&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>msgid</b>( STRING, [$msgctxt] )</dt> 
<dd>Lookup the translations with the &quot;STRING&quot;. Returns a SCALAR, when only one translation is known, and an ARRAY when we have plural forms. Returns &quot;undef&quot; when the translation is not defined. Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>msgstr</b>( $msgid, [$count, $msgctxt] )</dt> 
<dd>Returns the translated string for $msgid. When not specified, $count is 1 (the singular form). Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd>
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
<dt>Fault: cannot read magic from $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read mo from file $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read msgids from $fn, need $size at $loc: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read originals from $fn, need $size at $loc: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read superblock from $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read translations from $fn, need $size at $loc: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read translations from $fn, need $size at $loc: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot seek to $loc in $fn for msgid strings: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot seek to $loc in $fn for originals: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot seek to $loc in $fn for transl strings: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot seek to $loc in $fn for translations: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Error: invalid plural-form algorithm '$alg'</dt> 
<dd>Cast by setupPluralAlgorithm()</dd> 
<dt>Error: only acceptable parameter is 'ACTIVE'</dt> 
<dd>Cast by translations()</dd> 
<dt>Error: the header is not the first entry, needed for charset in $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Error: there is no Plural-Forms field in the header, but needed</dt> 
<dd>Cast by pluralIndex()</dd> 
<dt>Error: unsupported charset $charset in $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Error: unsupported explicit charset $charset for $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Error: unsupported file type (magic number is $magic)</dt> 
<dd>Cast by read()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
