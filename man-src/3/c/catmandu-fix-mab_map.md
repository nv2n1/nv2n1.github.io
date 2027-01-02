---
title: "Catmandu::Fix::mab_map(3)"
name: "catmandu-fix-mab_map"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-mab_map/"
description: "Catmandu::Fix::mab_map – copy mab values of one field to a new field"
---

<p>Catmandu::Fix::mab_map – copy mab values of one field to a new field</p> <h2>SYNOPSIS</h2>
<pre><code>    # Copy all 245 subfields into the my.title hash
    mab_map('245','my.title');
    # Copy the 245-$a$b$c subfields into the my.title hash
    mab_map('245abc','my.title');
    # Copy the 100 subfields into the my.authors array
    mab_map('100','my.authors.$append');
    
    # Add the 710 subfields into the my.authors array
    mab_map('710','my.authors.$append');
    # Copy the 600-$x subfields into the my.subjects array while packing each into a genre.text hash
    mab_map('600x','my.subjects.$append', -in =&gt; 'genre.text');
    # Copy the 008 characters 35-35 into the my.language hash
    mab_map('008_/35-35','my.language');
    # Copy all the 600 fields into a my.stringy hash joining them by '; '
    mab_map('600','my.stringy', -join =&gt; '; ');
    # When 024 field exists create the my.has024 hash with value 'found'
    mab_map('024','my.has024', -value =&gt; 'found');
    # Do the same examples now with the fields in 'record2'
    mab_map('245','my.title', -record =&gt; 'record2');</code></pre><h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
