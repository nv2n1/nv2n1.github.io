---
title: "Image::ExifTool::Charset(3)"
name: "image-exiftool-charset"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-charset/"
description: "Image::ExifTool::Charset – ExifTool character encoding routines"
---

<p>Image::ExifTool::Charset – ExifTool character encoding routines</p> <h2>SYNOPSIS</h2>
<pre><code>This module is required by Image::ExifTool.</code></pre><h2>DESCRIPTION</h2>
<p>This module contains routines used by ExifTool to translate special character sets. Currently, the following character sets are supported:</p>

<pre>  UTF8, UTF16, UCS2, UCS4, Arabic, Baltic, Cyrillic, Greek, Hebrew, JIS,
  Latin, Latin2, DOSLatinUS, DOSLatin1, DOSCyrillic, MacArabic,
  MacChineseCN, MacChineseTW, MacCroatian, MacCyrillic, MacGreek, MacHebrew,
  MacIceland, MacJapanese, MacKorean, MacLatin2, MacRSymbol, MacRoman,
  MacRomanian, MacThai, MacTurkish, PDFDoc, RSymbol, ShiftJIS, Symbol, Thai,
  Turkish, Vietnam
</pre>
<p>However, only some of these character sets are available to the user via ExifTool options -- the multi-byte character sets are used only internally when decoding certain types of information.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p><b>Image::ExifTool</b>(3pm)</p>
