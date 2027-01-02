---
title: "Data::ParseBinary::Executable::ELF32(3)"
name: "data-parsebinary-executable-elf32"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-executable-elf32/"
description: "Data::ParseBinary::Executable::ELF32 – Parsing UNIX's SO files"
---

<p>Data::ParseBinary::Executable::ELF32 – Parsing UNIX's SO files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Executable::ELF32 qw{$elf32_parser};
    my $data = $elf32_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Can parse and re-build UNIX "so" files.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p><p>No known issues</p>
