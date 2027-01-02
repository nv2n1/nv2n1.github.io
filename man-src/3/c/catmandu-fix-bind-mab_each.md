---
title: "Catmandu::Fix::Bind::mab_each(3)"
name: "catmandu-fix-bind-mab_each"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-bind-mab_each/"
description: "Catmandu::Fix::Bind::mab_each – a binder that loops over MAB2 fields"
---

<p>Catmandu::Fix::Bind::mab_each – a binder that loops over MAB2 fields</p> <h2>SYNOPSIS</h2>
<pre><code>    # Only add field 331 to the title when field 412 matches 'Heise'
    do mab_each()
        if mab_match("412","Heise")
            mab_map("331",title)
        end
    end
    # Delete all the 700 subject fields
    do mab_each()
        if mab_match("700",".*")
            reject()
        end
    end</code></pre><h2>DESCRIPTION</h2>
<p>The mab_each binder will iterate over each individual MAB2 field and execute the fixes only in context over each individual field.</p>
<p>If a MAB2 record contains:</p>

<pre>    705    $a775.05$c775
    705    $a702.08$c702
</pre>
<p>then the fix</p>

<pre>    do mab_each()
        mab_map(&quot;705a&quot;,subject.$append)
    end
</pre>
<p>will have the same effect as</p>

<pre>    mab_map(&quot;705a&quot;,subject.$append)
</pre>
<p>because &quot;mab_map&quot; by default loops over all repeated MAB2 fields. But the &quot;mab_each&quot; bind has the advantage to process fields in context. E.g. to only map fields where the subfield $c doesn't contain '702' you can write:</p>

<pre>    do mab_each()
        unless mab_match(&quot;705&quot;,&quot;702&quot;)
            mab_map(&quot;705&quot;,subject.$append)
        end
    end
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::Bind</p> <h2>AUTHOR</h2>
<p>Johann Rolschewski &lt;jorol@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2013 by Johann Rolschewski.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
