---
title: "Data::Fake::Examples(3)"
name: "data-fake-examples"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-examples/"
description: "Data::Fake::Examples – Examples of combining Data::Fake generators"
---

<p>Data::Fake::Examples – Examples of combining Data::Fake generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>EXAMPLES</h2>
<p>I plan to add additional examples here over time. Contributions are welcome.</p> <h3>URLs</h3>
<pre>    # http://example.com/
    # https://www.example.com/
    # http://www23.example.com/
    use Data::Fake qw/Core Internet/;
    my $fake_url = fake_template(
        &quot;%s://%s%s/&quot;,
        fake_pick(qw(http https)),
        fake_pick( &quot;&quot;, &quot;www.&quot;, fake_digits(&quot;www##.&quot;) ),
        fake_domain(),
    );
</pre> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
