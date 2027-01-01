---
title: "Catmandu::IdGenerator::Mock(3)"
name: "catmandu-idgenerator-mock"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-idgenerator-mock/"
description: "Catmandu::IdGenerator::Mock – Generator of increasing identifiers"
---

<p>Catmandu::IdGenerator::Mock – Generator of increasing identifiers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::IdGenerator::Mock;
    my $x = Catmandu::IdGenerator::Mock-&gt;new(first_id =&gt; 10);
    for (1..100) {
       printf "id: %s\n" m $x-&gt;generate;
    }</code></pre><h2>SEE ALSO</h2>
<p>This Catmandu::IdGenerator generates identifiers based on the sequence of natural numbers.</p> <h2>CONFIGURATION</h2>
<dl> 
<dt>first_id</dt> 
<dd>First number to start from. Set to 0 by default (zero-based numbering).</dd>
</dl>
