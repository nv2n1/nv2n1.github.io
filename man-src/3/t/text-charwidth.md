---
title: "Text::CharWidth(3)"
name: "text-charwidth"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-charwidth/"
description: "Text::CharWidth – Get number of occupied columns of a string on terminal"
---

<p>Text::CharWidth – Get number of occupied columns of a string on terminal</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::CharWidth qw(mbwidth mbswidth mblen);
  mbwidth(string);
  mbswidth(string);
  mblen(string);</code></pre><h2>DESCRIPTION</h2>
<p>This module supplies features similar as <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a></b>(3) and <b><a href="/docs/linux/man/3-wcswidth/">wcswidth</a></b>(3) in C language.</p>
<p>Characters have its own width on terminal depending on locale. For example, ASCII characters occupy one column per character, east Asian fullwidth characters (like Hiragana or Han Ideograph) occupy two columns per character, and combining characters (apperaring in ISO-8859-11 Thai, Unicode, and so on) occupy zero columns per character. <b>mbwidth()</b> gives the width of the first character of the given string and <b>mbswidth()</b> gives the width of the whole given string.</p>
<p>The names of mbwidth and mbswidth came from &quot;multibyte&quot; versions of wcwidth and wcswidth which are &quot;wide character&quot; versions.</p>
<p><i>mblen(string)</i> returns number of bytes of the first character of the string. Please note that a character may consist of multiple bytes in multibyte encodings such as UTF-8, EUC-JP, EUC-KR, GB2312, or Big5.</p>
<p><i>mbwidth(string)</i> returns the width of the first character of the string. <i>mbswidth(string)</i> returns the width of the whole string.</p>
<p>Parameters are to be given in locale encodings, not always in UTF-8.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-locale/">locale</a></b>(5), <b><a href="/docs/linux/man/3-wcwidth/">wcwidth</a></b>(3), <b><a href="/docs/linux/man/3-wcswidth/">wcswidth</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Tomohiro KUBOTA, &lt;kubota@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003 by Tomohiro KUBOTA</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
