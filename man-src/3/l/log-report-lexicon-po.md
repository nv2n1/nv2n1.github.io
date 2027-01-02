---
title: "Log::Report::Lexicon::PO(3)"
name: "log-report-lexicon-po"
section: "3"
letter: "l"
url: "/docs/linux/man/3-log-report-lexicon-po/"
description: "Log::Report::Lexicon::PO – one translation definition"
---

<p>Log::Report::Lexicon::PO – one translation definition</p>  <h2>DESCRIPTION</h2>
<p>This module is administering one translation object. Sets of PO records are kept in a POT file, implemented in Log::Report::Lexicon::POT.</p> <h2>METHODS</h2> <h3>Constructors</h3>
<dl> 
<dt>$class-&gt;<b>new</b>(%options)</dt> 
<dd>   <pre> -Option      --Default
  automatic     &quot;&quot;
  comment       []
  format        []
  fuzzy         false
  msgctxt       undef
  msgid         &lt;required&gt;
  msgid_plural  undef
  msgstr        &quot;&quot; or []
  references    []
    </pre> </dd>
</dl> <dl> 
<dt>automatic =&gt; PARAGRAPH</dt> 
<dd>Automatically added comments. See <b>addAutomatic()</b>.</dd> 
<dt>comment =&gt; PARAGRAPH</dt> 
<dd>Translator added comments. See <b>addComment()</b>.</dd> 
<dt>format =&gt; ARRAY|HASH</dt> 
<dd>See <b>format()</b>. Either an ARRAY with PAIRS or a HASH with that same information.</dd> 
<dt>fuzzy =&gt; BOOLEAN</dt> 
<dd>The string is not yet translated, some smart guesses may have been made. See <b>fuzzy()</b>.</dd> 
<dt>msgctxt =&gt; STRING</dt> 
<dd>Context string: text around the msgid itself.</dd> 
<dt>msgid =&gt; STRING</dt> 
 
<dt>msgid_plural =&gt; STRING</dt> 
 
<dt>msgstr =&gt; STRING|ARRAY-OF-STRING</dt> 
<dd>The translations for the msgid. When msgid_plural is defined, then an ARRAY must be provided.</dd> 
<dt>references =&gt; STRING|ARRAY-OF-LOCATIONS</dt> 
<dd>The STRING is a blank separated list of LOCATIONS. LOCATIONs are of the form &quot;filename:linenumber&quot;, for instance &quot;lib/Foo.pm:42&quot; See <b>addReferences()</b></dd>
</dl>  <h3>Attributes</h3>
<dl> 
<dt>$obj-&gt;<b>addAutomatic</b>(LIST|ARRAY|STRING)</dt> 
<dd>Add multiple lines to the translator's comment block. Returns an empty string if there are no comments.</dd> 
<dt>$obj-&gt;<b>addComment</b>(LIST|ARRAY|STRING)</dt> 
<dd>Add multiple lines to the translator's comment block. Returns an empty string if there are no comments.</dd> 
<dt>$obj-&gt;<b>addFlags</b>(STRING)</dt> 
<dd>Parse a &quot;flags&quot; line.</dd> 
<dt>$obj-&gt;<b>addReferences</b>(STRING|LIST|ARRAY)</dt> 
<dd>The &quot;STRING&quot; is a blank separated list of LOCATIONS. The &quot;LIST&quot; and &quot;ARRAY&quot; contain separate LOCATIONs. A LOCATION is of the form &quot;filename:linenumber&quot;. Returns the internal HASH with references.</dd> 
<dt>$obj-&gt;<b>automatic</b>( [LIST|ARRAY|STRING] )</dt> 
<dd>Returns a &quot;STRING&quot; which contains the cleaned paragraph of automatically added comments. If an argument is specified, it will replace the current comment.</dd> 
<dt>$obj-&gt;<b>comment</b>( [LIST|ARRAY|STRING] )</dt> 
<dd>Returns a &quot;STRING&quot; which contains the cleaned paragraph of translator's comment. If an argument is specified, it will replace the current comment.</dd> 
<dt>$obj-&gt;<b>format</b>( $language | &lt;PAIRS|ARRAY|HASH&gt; )</dt> 
<dd>When one $language is specified, it looks whether a &quot;language-format&quot; or &quot;no-language-format&quot; is present in the line of FLAGS. This will return 1 (&quot;true&quot;) in the first case, 0 (&quot;false&quot;) in the second case. It will return &quot;undef&quot; (also &quot;false&quot;) in case that both are not present. <p>You can also specify &quot;PAIRS&quot;: the key is a language name, and the value is either 0, 1, or &quot;undef&quot;.</p> <p>» example: use of <b>format()</b></p>  <pre>  # getters
  if($po-&gt;format('c')) ...
  unless($po-&gt;format('perl-brace')) ...
  if(defined $po-&gt;format('java')) ...
  # setters
  $po-&gt;format(java =&gt; 1);       # results in 'java-format'
  $po-&gt;format(java =&gt; 0);       # results in 'no-java-format'
  $po-&gt;format(java =&gt; undef);   # results in ''
    </pre> </dd> 
<dt>$obj-&gt;<b>fuzzy</b>( [BOOLEAN] )</dt> 
<dd>Returns whether the translation needs human inspection.</dd> 
<dt>$obj-&gt;<b>isActive</b>()</dt> 
<dd>Returns whether the translation has any references, or is the header.</dd> 
<dt>$obj-&gt;<b>keepReferencesTo</b>($table)</dt> 
<dd>Remove all references which are not found as key in the hash $table. Returns the number of references left.</dd> 
<dt>$obj-&gt;<b>msgctxt</b>()</dt> 
<dd>Returns the message context, if provided.</dd> 
<dt>$obj-&gt;<b>msgid</b>()</dt> 
<dd>Returns the actual msgid, which cannot be &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>msgstr</b>( [$index, [STRING]] )</dt> 
<dd>With a &quot;STRING&quot;, a new translation will be set. Without &quot;STRING&quot;, a lookup will take place. When no plural is defined, the $index is ignored.</dd> 
<dt>$obj-&gt;<b>plural</b>( [STRING] )</dt> 
<dd>Returns the actual msgid_plural, which can be &quot;undef&quot;.</dd> 
<dt>$obj-&gt;<b>references</b>( [STRING|LIST|ARRAY] )</dt> 
<dd>Returns an unsorted list of LOCATIONS. When options are specified, then those will be used to replace all currently defined references. Returns the unsorted &quot;LIST&quot; of references.</dd> 
<dt>$obj-&gt;<b>removeReferencesTo</b>($filename)</dt> 
<dd>Remove all the references to the indicate $filename from the list. Returns the number of refs left.</dd>
</dl> <h3>Parsing</h3>
<dl> 
<dt>$class-&gt;<b>fromText</b>( STRING, [$where] )</dt> 
<dd>Parse the &quot;STRING&quot; into a new PO object. The $where string should explain the location of the &quot;STRING&quot;, to be used in error messages.</dd> 
<dt>$obj-&gt;<b>toString</b>(%options)</dt> 
<dd>Format the object into a multi-lined string.  <pre> -Option    --Default
  nr_plurals  undef
    </pre> </dd>
</dl> <dl> 
<dt>nr_plurals =&gt; INTEGER</dt> 
<dd>If the number of plurals is specified, then the plural translation list can be checked for the correct length. Otherwise, no smart behavior is attempted.</dd>
</dl> 
<dl> 
<dt>$obj-&gt;<b>useless</b>()</dt> 
<dd>[1.02] The message-id has no references anymore <b>and</b> no translations.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>Warning: do not understand command '$cmd' at $where</dt> 
<dd>Cast by fromText()</dd> 
<dt>Warning: do not understand line at $where:\n $line</dt> 
<dd>Cast by fromText()</dd> 
<dt>Error: no msgid defined for PO</dt> 
<dd>Cast by new()</dd> 
<dt>Warning: no msgid in block $where</dt> 
<dd>Cast by fromText()</dd> 
<dt>Warning: no plurals for '$msgid'</dt> 
<dd>Cast by toString()</dd> 
<dt>Warning: quoted line is not a continuation at $where</dt> 
<dd>Cast by fromText()</dd> 
<dt>Warning: too many plurals for '$msgid'</dt> 
<dd>Cast by toString()</dd> 
<dt>Warning: unknown comment type '$cmd' at $where</dt> 
<dd>Cast by fromText()</dd> 
<dt>Warning: unknown flag $flag ignored</dt> 
<dd>Cast by addFlags()</dd>
</dl> <h2>SEE ALSO</h2>
<p>This module is part of Log-Report-Lexicon version 1.15, built on November 06, 2025. Website: <i>http://perl.overmeer.net/CPAN/</i></p> <h2>LICENSE</h2>
<p>For contributors see file ChangeLog.</p>
<p>This software is copyright (c) 2007-2025 by Mark Overmeer.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
