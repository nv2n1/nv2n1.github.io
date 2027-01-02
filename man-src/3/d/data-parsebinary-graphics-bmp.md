---
title: "Data::ParseBinary::Graphics::BMP(3)"
name: "data-parsebinary-graphics-bmp"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-graphics-bmp/"
description: "Data::ParseBinary::Graphics::BMP"
---

<p>Data::ParseBinary::Graphics::BMP</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Graphics::BMP qw{$bmp_parser};
    my $data = $bmp_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Can parse / build any BMP file, (1, 4, 8 or 24 bit) as long as RLE is not used.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
