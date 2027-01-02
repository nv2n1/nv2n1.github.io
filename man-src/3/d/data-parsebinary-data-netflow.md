---
title: "Data::ParseBinary::Data::Netflow(3)"
name: "data-parsebinary-data-netflow"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-parsebinary-data-netflow/"
description: "Data::ParseBinary::Data::Netflow – Parsing Netflow PDU binary structures"
---

<p>Data::ParseBinary::Data::Netflow – Parsing Netflow PDU binary structures</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::ParseBinary::Data::Netflow qw($netflow_v5_parser);
    $data = $netflow_v5_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));
    # If file contain multiple flows, parse them till EOF
    while () {
        last if eof($fh);
        $data = $netflow_v5_parser-&gt;parse(CreateStreamReader(File =&gt; $fh));
    }</code></pre><h2>CAVEAT</h2>
<p>As for this moment version 5 format is supported only. Read files only in network byte order (BE).</p>
<p>This is a part of the Data::ParseBinary package, and is just one ready-made parser. please go to the main page for additional usage info.</p>
