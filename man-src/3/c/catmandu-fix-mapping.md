---
title: "Catmandu::Fix::mapping(3)"
name: "catmandu-fix-mapping"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-mapping/"
description: "Catmandu::Fix::mapping – move several fields by a lookup table"
---

<p>Catmandu::Fix::mapping – move several fields by a lookup table</p> <h2>SYNOPSIS</h2>
<pre><code>    # field_mapping.csv
    # AU,author
    # TI,title
    # PU,publisher
    # Y,year
    # fields found in the field_mapping.csv will be replaced
    # {AU =&gt; "Einstein"}
    mapping(field_mapping.csv)
    # {author =&gt; "Einstein"}
    # fields found in the field_mapping.csv with keep option will be copied
    # {AU =&gt; "Einstein"}
    mapping(field_mapping.csv, keep: 1)
    # {AU =&gt; =&gt; "Einstein", author =&gt; "Einstein"}
    # values not found will be kept
    # {foo =&gt; {bar =&gt; 232}}
    mapping(field_mapping.csv)
    # {foo =&gt; {bar =&gt; 232}}
    # in case you have a different seperator
    mapping(field_mapping.csv, sep_char: |)</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Fix::lookup</p>
