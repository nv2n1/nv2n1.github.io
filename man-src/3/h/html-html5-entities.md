---
title: "HTML::HTML5::Entities(3)"
name: "html-html5-entities"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-html5-entities/"
description: "HTML::HTML5::Entities – drop-in replacement for HTML::Entities"
---

<p>HTML::HTML5::Entities – drop-in replacement for HTML::Entities</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Entities;
 
 my $enc = encode_entities('fish &amp; chips');
 print "$enc\n";   # fish &amp;amp; chips
 
 my $dec = decode_entities($enc);
 print "$dec\n";   # fish &amp; chips</code></pre><h2>DESCRIPTION</h2>
<p>This is a drop-in replacement for HTML::Entities, providing the character entities defined in HTML5. Some caveats:</p>
<ul> <li>The implementation is pure perl, hence in some cases slower, especially decoding.</li> <li>It will not work in Perl &lt; 5.8.1.</li>
</ul> <h3>Functions</h3>
<dl> 
<dt>&quot;decode_entities($string, ...)&quot;</dt> 
<dd>This routine replaces HTML entities found in the $string with the corresponding Unicode character. If multiple strings are provided as arguments they are each decoded separately and the same number of strings are returned. <p>If called in void context the arguments are decoded in-place.</p> <p>This routine is exported by default.</p> </dd> 
<dt>&quot;_decode_entities($string, \%entity2char)&quot;</dt> 
 
<dt>&quot;_decode_entities($string, \%entity2char, $expand_prefix)&quot;</dt> 
<dd>This will in-place replace HTML entities in $string. The %entity2char hash must be provided. Named entities not found in the %entity2char hash are left alone. Numeric entities are always expanded. <p>If $expand_prefix is TRUE then entities without trailing &quot;;&quot; in %entity2char will even be expanded as a prefix of a longer unrecognized name.</p>  <pre> $string = &quot;foo&amp;nbspbar&quot;;
 _decode_entities($string, { nb =&gt; &quot;@&quot;, nbsp =&gt; &quot;\xA0&quot; }, 1);
 print $string;  # will print &quot;foo bar&quot;
    </pre> <p>This routine is exported by default.</p> </dd> 
<dt>&quot;encode_entities($string)&quot;</dt> 
 
<dt>&quot;encode_entities($string, $unsafe_chars)&quot;</dt> 
<dd>This routine replaces unsafe characters in $string with their entity representation. A second argument can be given to specify which characters to consider unsafe (i.e., which to escape). This may be a regular expression. <p>If called in void context the string is encoded in-place.</p> <p>This routine is exported by default.</p> </dd> 
<dt>&quot;encode_entities_numeric($string)&quot;</dt> 
<dd>This routine works just like encode_entities, except that the replacement entities are always numeric. <p>This routine is not exported by default.</p> </dd> 
<dt>&quot;num_entity($string)&quot;</dt> 
<dd>Given a single character string, encodes it as a numeric entity. <p>This routine is not exported by default.</p> </dd>
</dl>
<p>The following functions cannot be exported. They behave the same as the exportable functions.</p>
<dl> 
<dt>&quot;HTML::Entities::decode($string, ...)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode($string)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode($string, $unsafe_characters)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode_numeric($string)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode_numeric($string, $unsafe_characters)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode_numerically($string)&quot;</dt> 
 
<dt>&quot;HTML::Entities::encode_numerically($string, $unsafe_characters)&quot;</dt> 

</dl> <h3>Variables</h3>
<dl> 
<dt>$HTML::HTML5::Entities::hex</dt> 
<dd>This variable controls whether numeric entities will use hexadecimal or decimal notation. It is TRUE (hexadecimal) by default, but can be set to FALSE. <p>It only affects the encoding functions. Decoding always understands both notations.</p> </dd> 
<dt>%HTML::HTML5::Entities::char2entity</dt> 
 
<dt>%HTML::HTML5::Entities::entity2char</dt> 
<dd>There contain the mapping from all characters to the corresponding entities (and vice versa, respectively). These variables may be exported. <p>Note that %char2entity is a more conservative set of mappings, intended to be safe for serialising strings to HTML4, HTML5 and XHTML 1.x. And for hysterical raisins, %entity2char does not include the leading ampersands, while %char2entity does.</p> </dd>
</dl> <h2>BUGS</h2>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=HTML-HTML5-Entities&gt;.</p> <h2>SEE ALSO</h2>
<p>HTML::Entities, HTML::HTML5::Parser, HTML::HTML5::Writer.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2> <h3>Encoding and Decoding Functions</h3>
<p>Copyright (c) 1995-2006 by Gisle Aas.</p>
<p>Copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h3>Entity Tables</h3>
<p>Copyright (c) 2004-2007 by Apple Computer Inc, Mozilla Foundation, and Opera Software ASA.</p>
<p>Copyright (c) 2007-2011 by Wakaba &lt;w@suika.fam.cx&gt;.</p>
<p>Copyright (c) 2009-2012 by Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
