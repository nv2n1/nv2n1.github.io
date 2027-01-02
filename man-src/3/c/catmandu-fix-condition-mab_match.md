---
title: "Catmandu::Fix::Condition::mab_match(3)"
name: "catmandu-fix-condition-mab_match"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-condition-mab_match/"
description: "Catmandu::Fix::Condition::mab_match – Conditionals on PICA fields"
---

<p>Catmandu::Fix::Condition::mab_match – Conditionals on MAB2 fields</p> <h2>SYNOPSIS</h2>
<pre><code>    # mab_match(PICA_PATH,REGEX)
    if mab_match('245','My funny title')
    add_field('my.funny.title','true')
    end</code></pre><h2>DESCRIPTION</h2>
<p>Read our Wiki pages at &lt;https://github.com/LibreCat/Catmandu/wiki/Fixes&gt; for a complete overview of the Fix language.</p> <h2>NAME</h2>
<p>Catmandu::Fix::Condition::mab_match - Conditionals on PICA fields</p> <h2>SEE ALSO</h2>
<p>Catmandu::Fix</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
