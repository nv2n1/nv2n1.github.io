---
title: "Image::ExifTool::Pentax(3)"
name: "image-exiftool-pentax"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-exiftool-pentax/"
description: "Image::ExifTool::Pentax – Pentax/Asahi maker notes tags"
---

<p>Image::ExifTool::Pentax – Pentax/Asahi maker notes tags</p> <h2>SYNOPSIS</h2>
<pre><code>This module is loaded automatically by Image::ExifTool when required.</code></pre><h2>DESCRIPTION</h2>
<p>This module contains definitions required by Image::ExifTool to interpret Pentax and Asahi maker notes in EXIF information.</p> <h2>NOTES</h2>
<p>I couldn't find a good source for Pentax maker notes information, but I've managed to discover a fair bit of information by analyzing sample images downloaded from the internet, and through tests with my own Optio S, Optio WP, K10D, K-01 and K-5, and with help provided by other ExifTool users (see &quot;ACKNOWLEDGEMENTS&quot;).</p>
<p>The Pentax maker notes are stored in standard EXIF format, but the offsets used for some of their cameras are wacky. The Optio 330 gives the offset relative to the offset of the tag in the directory, the Optio WP uses a base offset in the middle of nowhere, and the Optio 550 uses different (and totally illogical) bases for different menu entries. Very weird. (It wouldn't surprise me if Pentax can't read their own maker notes!) Luckily, there are only a few entries in the maker notes which are large enough to require offsets, so this doesn't affect much useful information. ExifTool attempts to make sense of this fiasco by making an assumption about where the information should be stored to deduce the correct offsets.</p> <h2>REFERENCES</h2>
<dl> 
<dt>Image::MakerNotes::Pentax</dt> 
 
<dt>&lt;http://johnst.org/sw/exiftags/&gt; (Asahi models)</dt> 
 
<dt>&lt;http://kobe1995.jp/~kaz/astro/istD.html&gt;</dt> 
 
<dt>&lt;http://www.cybercom.net/~dcoffin/dcraw/&gt;</dt> 
 
<dt>(...plus lots of testing with my Optio WP, K10D and K-5!)</dt> 

</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Wayne Smith, John Francis, Douglas O'Brien, Cvetan Ivanov, Jens Duttke, Dave Nicholson, Iliah Borg, Klaus Homeister, Louis Granboulan and Andras Salamon for help figuring out some Pentax tags, Ger Vermeulen and Niels Kristian Bech Jensen for contributing print conversion values for some tags, and everyone who helped contribute to the LensType values.</p> <h2>AUTHOR</h2>
<p>Copyright 2003-2026, Phil Harvey (philharvey66 at gmail.com)</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>&quot;Pentax Tags&quot; in Image::ExifTool::TagNames, <b>Image::ExifTool</b>(3pm), <b>Image::Info</b>(3pm)</p>
