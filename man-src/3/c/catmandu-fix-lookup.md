---
title: "Catmandu::Fix::lookup(3)"
name: "catmandu-fix-lookup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-lookup/"
description: "Catmandu::Fix::lookup – change the value of a HASH key or ARRAY index by looking up its value in a dictionary"
---

<p>Catmandu::Fix::lookup – change the value of a HASH key or ARRAY index by looking up its value in a dictionary</p> <h2>SYNOPSIS</h2>
<pre><code>    # dictionary.csv
    # id,planet
    # 1,sun
    # 2,earth
    # 3,moon
    # values found in the dictionary.csv will be replaced
    # {foo =&gt; {bar =&gt; 2}}
    lookup(foo.bar, dictionary.csv)
    # {foo =&gt; {bar =&gt; 'earth'}}
    # values not found will be kept
    # {foo =&gt; {bar =&gt; 232}}
    lookup(foo.bar, dictionary.csv)
    # {foo =&gt; {bar =&gt; 232}}
    # in case you have a different seperator
    lookup(foo.bar, dictionary.csv, sep_char: |)
    # delete value if the lookup fails:
    lookup(foo.bar, dictionary.csv, delete: 1)
    # use a default value if the lookup fails:
    lookup(foo.bar, dictionary.csv, default: 'default value')</code></pre><h2>SEE ALSO</h2>
<p>Catmandu::Fix, Catmandu::Fix::mapping</p>
