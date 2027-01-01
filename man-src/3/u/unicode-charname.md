---
title: "Unicode::CharName(3)"
name: "unicode-charname"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-charname/"
description: "Unicode::CharName – Look up Unicode character names"
---

<p>Unicode::CharName – Look up Unicode character names</p> <h2>SYNOPSIS</h2>
<pre><code> use Unicode::CharName qw(uname ublock);
 print uname(ord('%')), "\n";
 print ublock(0x0300), "\n";</code></pre><h2>DESCRIPTION</h2>
<p>This module provide a two functions named <b>uname()</b> and <b>ublock()</b>. The <b>uname()</b> function will return the Unicode character name for the given code (a number between 0 and 0x10FFFF). Unicode character names are written in upper-case ASCII letters, and are strings like:</p>

<pre>  LATIN CAPITAL LETTER A
  LATIN SMALL LETTER A WITH RING ABOVE
  CJK UNIFIED IDEOGRAPH 7C80
  HANGUL SYLLABLE PWILH
</pre>
<p>The <b>ublock()</b> will return the name of the Unicode character block that the given character belongs to.</p> <h2>SEE ALSO</h2>
<p>Unicode::String</p> <h2>COPYRIGHT</h2>
<p>Copyright 1997,2005 Gisle Aas.</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Name table extracted from the Unicode 4.1 Character Database. Copyright (c) 1991-2005 Unicode, Inc. All Rights reserved.</p>
