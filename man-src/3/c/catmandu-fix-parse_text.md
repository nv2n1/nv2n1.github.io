---
title: "Catmandu::Fix::parse_text(3)"
name: "catmandu-fix-parse_text"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-parse_text/"
description: "Catmandu::Fix::parse_text – parses a text into an array or hash of values"
---

<p>Catmandu::Fix::parse_text – parses a text into an array or hash of values</p> <h2>SYNOPSIS</h2>
<pre><code>    # date: "2015-03-07"
    parse_text(date, '(\d\d\d\d)-(\d\d)-(\d\d)')
    # date: 
    #    - 2015
    #    - 03
    #    - 07 
    # date: "2015-03-07"
    parse_text(date, '(?&lt;year&gt;\d\d\d\d)-(?&lt;month&gt;\d\d)-(?&lt;day&gt;\d\d)')
    # date:
    #   year: "2015"
    #   month: "03" 
    #   day: "07"
    # date: "abcd"
    parse_text(date, '(\d\d\d\d)-(\d\d)-(\d\d)')
    # date: "abcd"</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
<p>Catmandu::Importer::Text</p>
