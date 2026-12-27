---
title: "Pod::Escapes(3)"
name: "pod-escapes"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pod-escapes/"
description: "Pod::Escapes – for resolving Pod E<...> sequences"
---

<p>Pod::Escapes – for resolving Pod E&lt;...&gt; sequences</p> <h2>SYNOPSIS</h2>
<pre><code>  use Pod::Escapes qw(e2char);
  ...la la la, parsing POD, la la la...
  $text = e2char($e_node-&gt;label);
  unless(defined $text) {
    print "Unknown E sequence \"", $e_node-&gt;label, "\"!";
  }
  ...else print/interpolate $text...</code></pre><h2>DESCRIPTION</h2>
<p>This module provides things that are useful in decoding Pod E&lt;...&gt; sequences. Presumably, it should be used only by Pod parsers and/or formatters.</p>
<p>By default, Pod::Escapes exports none of its symbols. But you can request any of them to be exported. Either request them individually, as with &quot;use Pod::Escapes qw(symbolname symbolname2...);&quot;, or you can do &quot;use Pod::Escapes qw(:ALL);&quot; to get all exportable symbols.</p> <h2>GOODIES</h2>
<dl> 
<dt>e2char($e_content)</dt> 
<dd>Given a name or number that could appear in a &quot;E&lt;name_or_num&gt;&quot; sequence, this returns the string that it stands for. For example, e2char('sol'), e2char('47'), e2char('0x2F'), and e2char('057') all return &quot;/&quot;, because &quot;E&lt;sol&gt;&quot;, &quot;E&lt;47&gt;&quot;, &quot;E&lt;0x2f&gt;&quot;, and &quot;E&lt;057&gt;&quot;, all mean &quot;/&quot;. If the name has no known value (as with a name of &quot;qacute&quot;) or is syntactically invalid (as with a name of &quot;1/4&quot;), this returns undef.</dd> 
<dt>e2charnum($e_content)</dt> 
<dd>Given a name or number that could appear in a &quot;E&lt;name_or_num&gt;&quot; sequence, this returns the number of the Unicode character that this stands for. For example, e2char('sol'), e2char('47'), e2char('0x2F'), and e2char('057') all return 47, because &quot;E&lt;sol&gt;&quot;, &quot;E&lt;47&gt;&quot;, &quot;E&lt;0x2f&gt;&quot;, and &quot;E&lt;057&gt;&quot;, all mean &quot;/&quot;, whose Unicode number is 47. If the name has no known value (as with a name of &quot;qacute&quot;) or is syntactically invalid (as with a name of &quot;1/4&quot;), this returns undef.</dd> 
<dt>$Name2character{<i>name</i>}</dt> 
<dd>Maps from names (as in &quot;E&lt;<i>name</i>&gt;&quot;) like &quot;eacute&quot; or &quot;sol&quot; to the string that each stands for. Note that this does not include numerics (like &quot;64&quot; or &quot;x981c&quot;). Under old Perl versions (before 5.7) you get a &quot;?&quot; in place of characters whose Unicode value is over 255.</dd> 
<dt>$Name2character_number{<i>name</i>}</dt> 
<dd>Maps from names (as in &quot;E&lt;<i>name</i>&gt;&quot;) like &quot;eacute&quot; or &quot;sol&quot; to the Unicode value that each stands for. For example, $Name2character_number{'eacute'} is 201, and $Name2character_number{'eacute'} is 8364. You get the correct Unicode value, regardless of the version of Perl you're using -- which differs from %Name2character's behavior under pre-5.7 Perls. <p>Note that this hash does not include numerics (like &quot;64&quot; or &quot;x981c&quot;).</p> </dd> 
<dt>$Latin1Code_to_fallback{<i>integer</i>}</dt> 
<dd>For numbers in the range 160 (0x00A0) to 255 (0x00FF), this maps from the character code for a Latin-1 character (like 233 for lowercase e-acute) to the US-ASCII character that best aproximates it (like &quot;e&quot;). You may find this useful if you are rendering POD in a format that you think deals well only with US-ASCII characters.</dd> 
<dt>$Latin1Char_to_fallback{<i>character</i>}</dt> 
<dd>Just as above, but maps from characters (like &quot;\xE9&quot;, lowercase e-acute) to characters (like &quot;e&quot;).</dd> 
<dt>$Code2USASCII{<i>integer</i>}</dt> 
<dd>This maps from US-ASCII codes (like 32) to the corresponding character (like space, for 32). Only characters 32 to 126 are defined. This is meant for use by e2char($x) when it senses that it's running on a non-ASCII platform (where chr(32) doesn't get you a space -- but $Code2USASCII{32} will). It's documented here just in case you might find it useful.</dd>
</dl> <h2>CAVEATS</h2>
<p>On Perl versions before 5.7, Unicode characters with a value over 255 (like lambda or emdash) can't be conveyed. This module does work under such early Perl versions, but in the place of each such character, you get a &quot;?&quot;. Latin-1 characters (characters 160-255) are unaffected.</p>
<p>Under EBCDIC platforms, e2char($n) may not always be the same as &quot;chr(e2charnum($n))&quot;, and ditto for $Name2character{$name} and chr($Name2character_number{$name}), because the strings are returned as native, and the numbers are returned as Unicode. However, for Perls starting with v5.8, e2char($n) is the same as &quot;chr(utf8::unicode_to_native(e2charnum($n)))&quot;, and ditto for $Name2character{$name} and &quot;chr(utf8::unicode_to_native($Name2character_number{$name}))&quot;.</p> <h2>SEE ALSO</h2>
<p>Pod::Browser - a pod web server based on Catalyst.</p>
<p>Pod::Checker - check pod documents for syntax errors.</p>
<p>Pod::Coverage - check if the documentation for a module is comprehensive.</p>
<p>perlpod - description of pod format (for people documenting with pod).</p>
<p>perlpodspec - specification of pod format (for people processing it).</p>
<p>Text::Unidecode - ASCII transliteration of Unicode text.</p> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/neilbowers/Pod-Escapes&gt;</p> <h2>COPYRIGHT AND DISCLAIMERS</h2>
<p>Copyright (c) 2001-2004 Sean M. Burke. All rights reserved.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>This program is distributed in the hope that it will be useful, but without any warranty; without even the implied warranty of merchantability or fitness for a particular purpose.</p>
<p>Portions of the data tables in this module are derived from the entity declarations in the W3C XHTML specification.</p>
<p>Currently (October 2001), that's these three:</p>

<pre> http://www.w3.org/TR/xhtml1/DTD/xhtml-lat1.ent
 http://www.w3.org/TR/xhtml1/DTD/xhtml-special.ent
 http://www.w3.org/TR/xhtml1/DTD/xhtml-symbol.ent
</pre> <h2>AUTHOR</h2>
<p>Sean M. Burke &quot;sburke@cpan.org&quot;</p>
<p>Now being maintained by Neil Bowers &lt;neilb@cpan.org&gt;</p>
