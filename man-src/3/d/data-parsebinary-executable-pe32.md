---
title: "Data::ParseBinary::Executable::PE32(3)"
name: "data-parsebinary-executable-pe32"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-executable-pe32/"
description: "Data::ParseBinary::Executable::PE32 – Parsing Win32 EXE / DLL files"
---

<p>Data::ParseBinary::Executable::PE32 – Parsing Win32 EXE / DLL files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Executable::PE32 qw{$pe32_parser};
    my $data = $pe32_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Can parse a Windows (and DOS?) EXE and DLL files. However, when building it back, there are some minor differences from the original file, and Windows declare that it's not a valid Win32 application.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
