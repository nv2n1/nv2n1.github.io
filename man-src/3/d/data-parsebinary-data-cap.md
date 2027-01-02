---
title: "Data::ParseBinary::Data::Cap(3)"
name: "data-parsebinary-data-cap"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-data-cap/"
description: "Data::ParseBinary::Data::Cap – Parsing \"tcpdump capture file\""
---

<p>Data::ParseBinary::Data::Cap – Parsing &quot;tcpdump capture file&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Data::Cap qw{$data_cap_parser};
    my $data = $data_cap_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));</code></pre><p>Parsing "tcpdump capture file", whatever it is. Please note that this parser have a lot of white space. (paddings) So when I rebuild the file, the padded area is zeroed, and the re-created file does not match the original file.</p><p>I don't know if the recreated file is valid.</p><p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
