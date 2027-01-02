---
title: "Data::ParseBinary::FileSystem::MBR(3)"
name: "data-parsebinary-filesystem-mbr"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-filesystem-mbr/"
description: "Data::ParseBinary::FileSystem::MBR – Parsing the partition table"
---

<p>Data::ParseBinary::FileSystem::MBR – Parsing the partition table</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::FileSystem::MBR qw{$mbr_parser};
    my $data = $mbr_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Can parse the binary structure of the MBR. (that is the structure that tells your computer what partitions exists on the drive) Getting the data from there is your problem.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
