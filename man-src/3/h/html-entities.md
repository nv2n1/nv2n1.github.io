---
title: "HTML::Entities(3)"
name: "html-entities"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-entities/"
description: "HTML::Entities – Encode or decode strings with HTML entities"
---

<p>HTML::Entities – Encode or decode strings with HTML entities</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::Entities;
 $a = "V&amp;aring;re norske tegn b&amp;oslash;r &amp;#230res";
 decode_entities($a);
 encode_entities($a, "\200-\377");</code></pre><p>For example, this:</p><pre><code> $input = "vis-à-vis Beyoncé's naïve\npapier-mâché résumé";
 print encode_entities($input), "\n"</code></pre><p>Prints this out:</p><pre><code> vis-&amp;agrave;-vis Beyonc&amp;eacute;'s na&amp;iuml;ve
 papier-m&amp;acirc;ch&amp;eacute; r&amp;eacute;sum&amp;eacute;</code></pre><h2>DESCRIPTION</h2>
<p>This module deals with encoding and decoding of strings with HTML character entities. The module provides the following functions:</p>
<dl> 
<dt>decode_entities( $string, ... )</dt> 
<dd>This routine replaces HTML entities found in the $string with the corresponding Unicode character. Unrecognized entities are left alone. <p>If multiple strings are provided as argument they are each decoded separately and the same number of strings are returned.</p> <p>If called in void context the arguments are decoded in-place.</p> <p>This routine is exported by default.</p> </dd> 
<dt>_decode_entities( $string, \%entity2char )</dt> 
 
<dt>_decode_entities( $string, \%entity2char, $expand_prefix )</dt> 
<dd>This will in-place replace HTML entities in $string. The %entity2char hash must be provided. Named entities not found in the %entity2char hash are left alone. Numeric entities are expanded unless their value overflow. <p>The keys in %entity2char are the entity names to be expanded and their values are what they should expand into. The values do not have to be single character strings. If a key has &quot;;&quot; as suffix, then occurrences in $string are only expanded if properly terminated with &quot;;&quot;. Entities without &quot;;&quot; will be expanded regardless of how they are terminated for compatibility with how common browsers treat entities in the Latin-1 range.</p> <p>If $expand_prefix is TRUE then entities without trailing &quot;;&quot; in %entity2char will even be expanded as a prefix of a longer unrecognized name. The longest matching name in %entity2char will be used. This is mainly present for compatibility with an MSIE misfeature.</p>  <pre>   $string = &quot;foo&amp;nbspbar&quot;;
   _decode_entities($string, { nb =&gt; &quot;@&quot;, nbsp =&gt; &quot;\xA0&quot; }, 1);
   print $string;  # will print &quot;foo bar&quot;
    </pre> <p>This routine is exported by default.</p> </dd> 
<dt>encode_entities( $string )</dt> 
 
<dt>encode_entities( $string, $unsafe_chars )</dt> 
<dd>This routine replaces unsafe characters in $string with their entity representation. A second argument can be given to specify which characters to consider unsafe. The unsafe characters is specified using the regular expression character class syntax (what you find within brackets in regular expressions). <p>The default set of characters to encode are control chars, high-bit chars, and the &quot;&lt;&quot;, &quot;&amp;&quot;, &quot;&gt;&quot;, &quot;'&quot; and &quot;&quot;&quot; characters. But this, for example, would encode <i>just</i> the &quot;&lt;&quot;, &quot;&amp;&quot;, &quot;&gt;&quot;, and &quot;&quot;&quot; characters:</p>  <pre>  $encoded = encode_entities($input, '&lt;&gt;&amp;&quot;');
    </pre> <p>and this would only encode non-plain ASCII:</p>  <pre>  $encoded = encode_entities($input, '^\n\x20-\x25\x27-\x7e');
    </pre> <p>This routine is exported by default.</p> </dd> 
<dt>encode_entities_numeric( $string )</dt> 
 
<dt>encode_entities_numeric( $string, $unsafe_chars )</dt> 
<dd>This routine works just like encode_entities, except that the replacement entities are always &quot;&amp;#x<i>hexnum</i>;&quot; and never &quot;&amp;<i>entname</i>;&quot;. For example, encode_entities(&quot;r\xF4le&quot;) returns &quot;r&amp;ocirc;le&quot;, but encode_entities_numeric(&quot;r\xF4le&quot;) returns &quot;r&amp;#xF4;le&quot;. <p>This routine is <i>not</i> exported by default. But you can always export it with &quot;use HTML::Entities qw(encode_entities_numeric);&quot; or even &quot;use HTML::Entities qw(:DEFAULT encode_entities_numeric);&quot;</p> </dd>
</dl>
<p>All these routines modify the string passed as the first argument, if called in a void context. In scalar and array contexts, the encoded or decoded string is returned (without changing the input string).</p>
<p>If you prefer not to import these routines into your namespace, you can call them as:</p>

<pre>  use HTML::Entities ();
  $decoded = HTML::Entities::decode($a);
  $encoded = HTML::Entities::encode($a);
  $encoded = HTML::Entities::encode_numeric($a);
</pre>
<p>The module can also export the %char2entity and the %entity2char hashes, which contain the mapping from all characters to the corresponding entities (and vice versa, respectively).</p> <h2>COPYRIGHT</h2>
<p>Copyright 1995-2006 Gisle Aas. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
