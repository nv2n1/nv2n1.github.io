---
title: "Catmandu::Fix::marc_replace_all(3)"
name: "catmandu-fix-marc_replace_all"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-marc_replace_all/"
description: "Catmandu::Fix::marc_replace_all – regex replace (sub)field values in a MARC file"
---

<p>Catmandu::Fix::marc_replace_all – regex replace (sub)field values in a MARC file</p> <h2>SYNOPSIS</h2>
<pre><code>    # Append to all the 650-p values the string "xyz"
    marc_replace_all('650p','$','xyz')
    # Replace all 'Joe'-s in 100a to 'Joey'
    marc_replace_all('100a','\bJoe\b','Joey')
    # Replace all 'Joe'-s in 100a to the value in field x.y.z
    marc_replace_all('100a','\bJoe\b',$.x.y.z)
    # Replace all the content of 100a with everything in curly brackets
    marc_replace_all('100a','^(.*)$','{$1}')</code></pre><h2>DESCRIPTION</h2>
<p>Use regex search and replace on MARC field values.</p> <h2>METHODS</h2> <h3>marc_replace_all(MARC_PATH , REGEX, VALUE)</h3>
<p>For each (sub)field matching the MARC_PATH replace the pattern found by REGEX to a new VALUE. This value can be a literal or reference an existing field in the record using the dollar JSON_PATH syntax.</p> <h2>INLINE</h2>
<p>This Fix can be used inline in a Perl script:</p>

<pre>    use Catmandu::Fix::marc_replace_all as =&gt; 'marc_replace_all';
    my $data = { record =&gt; [...] };
    $data = marc_replace_all($data, '245a', 'test' , 'rest');
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p>
