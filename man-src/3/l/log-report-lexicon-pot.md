---
title: "Log::Report::Lexicon::POT(3)"
name: "log-report-lexicon-pot"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-pot/"
description: "Log::Report::Lexicon::POT – manage PO files"
---

<p>Log::Report::Lexicon::POT – manage PO files</p> <h2>INHERITANCE</h2>
<pre> Log::Report::Lexicon::POT
   is a Log::Report::Lexicon::Table
</pre> <h2>SYNOPSIS</h2>
<pre><code>  # this is usually not for end-users, See ::Extract::PerlPPI
  # using a PO table
  my $pot = Log::Report::Lexicon::POT-&gt;read('po/nl.po', charset =&gt; 'utf-8')
     or die;
  my $po = $pot-&gt;msgid('msgid');
  my $po = $pot-&gt;msgid($msgid, $msgctxt);
  print $pot-&gt;nrPlurals;
  print $pot-&gt;msgstr('msgid', 3);
  print $pot-&gt;msgstr($msgid, 3, $msgctxt);
  $pot-&gt;write;  # update the file
  # fill the table, by calling the next a lot
  my $po  = Log::Report::Lexicon::PO-&gt;new(...);
  $pot-&gt;add($po);
  # creating a PO table
  $pot-&gt;write('po/nl.po')
      or die;</code></pre><h2>DESCRIPTION</h2>
<p>This module is reading, extending, and writing POT files. POT files are used to store translations in humanly readable format for most of existing translation frameworks, like GNU gettext and Perl's Maketext. If you only wish to access the translation, then you may use the much more efficient Log::Report::Lexicon::POTcompact.</p>
<p>The code is loosely based on Locale::PO, by Alan Schwartz. The coding style is a bit off the rest of &quot;Log::Report&quot;, and there was a need to sincere simplification. Each PO record will be represented by a Log::Report::Lexicon::PO.</p>
<p>Extends &quot;DESCRIPTION&quot; in Log::Report::Lexicon::Table.</p> <h2>METHODS</h2>
<p>Extends &quot;METHODS&quot; in Log::Report::Lexicon::Table.</p> <h3>Constructors</h3>
<p>Extends &quot;Constructors&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>Create a new POT file. The initial header is generated for you, but it can be changed using the <b>header()</b> method.  <pre> -Option      --Default
  charset       'UTF-8'
  date          now
  filename      undef
  index         {}
  nr_plurals    2
  plural_alg    n!=1
  plural_forms  &lt;constructed from nr_plurals and plural_alg&gt;
  textdomain    &lt;required&gt;
  version       undef
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The charset to be used for the createed file. It is unwise to use anything else than 'UTF-8', but allowed. Before [1.09] this option was required.</dd> 
<dt>date =&gt; STRING</dt> 
<dd>Overrule the date which is included in the generated header.</dd> 
<dt>filename =&gt; STRING</dt> 
<dd>Specify an output filename. The name can also be specified when <b>write()</b> is called.</dd> 
<dt>index =&gt; HASH</dt> 
<dd>A set of translations (Log::Report::Lexicon::PO objects), with msgid as key.</dd> 
<dt>nr_plurals =&gt; INTEGER</dt> 
<dd>The number of translations each of the translation with plural form need to have.</dd> 
<dt>plural_alg =&gt; EXPRESSION</dt> 
<dd>The algorithm to be used to calculate which translated msgstr to use.</dd> 
<dt>plural_forms =&gt; RULE</dt> 
<dd>[0.992] When this option is used, it overrules &quot;nr_plurals&quot; and &quot;plural_alg&quot;. The RULE should be a full &quot;Plural-Forms&quot; field.</dd> 
<dt>textdomain =&gt; STRING</dt> 
<dd>The package name, used in the directory structure to store the PO files.</dd> 
<dt>version =&gt; STRING</dt> 

</dl> 
<dl> 
<dt>$class-&gt;<b>read</b>($filename, %options)</dt> 
<dd>Read the POT information from $filename.  <pre> -Option --Default
  charset  &lt;required&gt;
    </pre> </dd>
</dl> <dl> 
<dt>charset =&gt; STRING</dt> 
<dd>The character-set which is used for the file. You must specify this explicitly.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>write</b>( [$filename|$fh], %options )</dt> 
<dd>When you pass an open $fh, you are yourself responsible that the correct character-encoding (binmode) is set. When the write followed a <b>read()</b> or the filename was explicitly set with <b>filename()</b>, then you may omit the first parameter.  <pre> -Option     --Default
  only_active  false
    </pre> </dd>
</dl> <dl> 
<dt>only_active =&gt; BOOLEAN</dt> 
<dd>[1.02] Do not write records which do have a translation, but where the msgid has disappeared from the sources. By default, these records are commented out (marked with '#~') but left in the file.</dd>
</dl>  <h3>Attributes</h3>
<p>Extends &quot;Attributes&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>charset</b>()</dt> 
<dd>The character-set to be used for reading and writing. You do not need to be aware of Perl's internal encoding for the characters.</dd> 
<dt>$obj-&gt;<b>filename</b>()</dt> 
<dd>Returns the filename, as derived from <b>read()</b> or specified during initiation with new(filename).</dd> 
<dt>$obj-&gt;<b>index</b>()</dt> 
<dd>Returns a HASH of all defined PO objects, organized by msgid. Please try to avoid using this: use <b>msgid()</b> for lookup and <b>add()</b> for adding translations.</dd> 
<dt>$obj-&gt;<b>language</b>()</dt> 
<dd>Returns the language code, which is derived from the filename.</dd>
</dl> <h3>Managing PO's</h3>
<p>Extends &quot;Managing PO's&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>keepReferencesTo</b>($table)</dt> 
<dd>Remove all references which are not found as key in the hash $table. Returns the number of references left.</dd> 
<dt>$obj-&gt;<b>removeReferencesTo</b>($filename)</dt> 
<dd>Remove all the references to the indicate $filename from all defined translations. Returns the number of refs left.</dd> 
<dt>$obj-&gt;<b>stats</b>()</dt> 
<dd>Returns a HASH with some statistics about this POT table.</dd> 
<dt>$obj-&gt;<b>updated</b>( [$date] )</dt> 
<dd>Replace the &quot;PO-Revision-Date&quot; with the specified $date, or the current moment.</dd>
</dl>
<p><i>Translation</i></p>
<p>Extends &quot;Translation&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>msgid</b>( STRING, [$msgctxt] )</dt> 
<dd>Lookup the Log::Report::Lexicon::PO with the &quot;STRING&quot;. If you want to add a new translation, use <b>add()</b>. Returns &quot;undef&quot; when not defined. Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>msgstr</b>( $msgid, [$count, [$msgctxt]] )</dt> 
<dd>Returns the translated string for $msgid. When $count is not specified or &quot;undef&quot;, the translation string related to &quot;1&quot; is returned. Improves base, see &quot;Translation&quot; in Log::Report::Lexicon::Table</dd>
</dl>
<p><i>Administration</i></p>
<p>Extends &quot;Administration&quot; in Log::Report::Lexicon::Table.</p>
<dl> 
<dt>$obj-&gt;<b>add</b>($po)</dt> 
<dd>Add the information from a $po into this POT. If the msgid of the $po is already known, that is an error. Improves base, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>header</b>( [$field, [$content]] )</dt> 
<dd>The translation of a blank MSGID is used to store a MIME header, which contains some meta-data. When only a $field is specified, that content is looked-up (case-insensitive) and returned. When a $content is specified, the knowledge will be stored. In latter case, the header structure may get created. When the $content is set to &quot;undef&quot;, the field will be removed. Improves base, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>nrPlurals</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>pluralIndex</b>($count)</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>setupPluralAlgorithm</b>()</dt> 
<dd>Inherited, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd> 
<dt>$obj-&gt;<b>translations</b>( [$active] )</dt> 
<dd>Returns a list with all defined Log::Report::Lexicon::PO objects. When the string $active is given as parameter, only objects which have references are returned. Improves base, see &quot;Administration&quot; in Log::Report::Lexicon::Table</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Error: cannot detect charset in $fn</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read from file $fn (unknown charset): $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot read in $cs from file $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Fault: cannot write to file $fn with $layers: $!</dt> 
<dd>Cast by write()</dd> 
<dt>Fault: failed reading from file $fn: $!</dt> 
<dd>Cast by read()</dd> 
<dt>Error: invalid plural-form algorithm '$alg'</dt> 
<dd>Cast by setupPluralAlgorithm()</dd> 
<dt>Error: no filename or file-handle specified for PO</dt> 
<dd>When a PO file is written, then a filename or file-handle must be specified explicitly, or set beforehand using the <b>filename()</b> method, or known because the write follows a <b>read()</b> of the file. Cast by write()</dd> 
<dt>Error: no filename or file-handle specified for PO</dt> 
<dd>Cast by write()</dd> 
<dt>Error: no header defined in POT for file $fn</dt> 
<dd>Cast by header()</dd> 
<dt>Error: textdomain parameter is required</dt> 
<dd>Cast by new()</dd> 
<dt>Error: the only acceptable parameter is 'ACTIVE', not '$p'</dt> 
<dd>Cast by translations()</dd> 
<dt>Error: there is no Plural-Forms field in the header, but needed</dt> 
<dd>Cast by pluralIndex()</dd> 
<dt>Error: translation already exists for '$msgid' with '$ctxt</dt> 
<dd>Cast by add()</dd> 
<dt>Error: unsupported charset $charset in $fn</dt> 
<dd>Cast by read()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
