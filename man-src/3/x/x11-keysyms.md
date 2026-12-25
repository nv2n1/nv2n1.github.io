---
title: "X11::Keysyms(3)"
name: "x11-keysyms"
section: "3"
letter: "x"
url: "/docs/linux/man/3-x11-keysyms/"
description: "X11::Keysyms – Perl module for names of X11 keysyms"
---

<p>X11::Keysyms – Perl module for names of X11 keysyms</p> <h2>SYNOPSIS</h2>
<pre><code>  use X11::Keysyms '%Keysyms', qw(MISCELLANY XKB_KEYS LATIN1);
  %Keysyms_name = reverse %Keysyms;
  $ks = $Keysyms{'BackSpace'};
  $name = $Keysysms_name{$ks};</code></pre><h2>DESCRIPTION</h2>
<p>This module exports a hash mapping the names of X11 keysyms, such as 'A' or 'Linefeed' or 'Hangul_J_YeorinHieuh', onto the numbers that represent them. The first argument to 'use' is the name of the variable the hash should be exported into, and the rest are names of subsets of the keysysms to export: one or more of</p>

<pre>  'MISCELLANY', 'XKB_KEYS', '3270', 'LATIN1', 'LATIN2',
  'LATIN3', 'LATIN4', 'KATAKANA', 'ARABIC', 'CYRILLIC',
  'GREEK', 'TECHNICAL', 'SPECIAL', 'PUBLISHING', 'APL',
  'HEBREW', 'THAI', 'KOREAN'.
</pre>
<p>If this list is omitted, the list</p>

<pre>  'MISCELLANY', 'XKB_KEYS', 'LATIN1', 'LATIN2', 'LATIN3',
  'LATIN4', 'GREEK'
</pre>
<p>is used.</p> <h2>AUTHOR</h2>
<p>This module was generated semi-automatically by Stephen McCamant (&lt;SMCCAM@cpan.org&gt;) from the header file 'X11/keysymdef.h', distributed by the X Consortium.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1), X11::Protocol, <i>X Window System Protocol (X Version 11)</i>.</p>
