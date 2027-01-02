---
title: "Data::ParseBinary::Graphics::PNG(3)"
name: "data-parsebinary-graphics-png"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-graphics-png/"
description: "Data::ParseBinary::Graphics::PNG"
---

<p>Data::ParseBinary::Graphics::PNG</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Graphics::PNG qw{$png_parser};
    my $data = $png_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Parses the binay PNG format, however it does not decompress the compressed data. Also, it does not compute / verify the CRC values. these actions are left to other layer in the program.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
