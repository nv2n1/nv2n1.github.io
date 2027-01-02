---
title: "Data::Fake::Internet(3)"
name: "data-fake-internet"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-internet/"
description: "Data::Fake::Internet – Fake Internet-related data generators"
---

<p>Data::Fake::Internet – Fake Internet-related data generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Internet;
    fake_tld()-&gt;();     # .gov, etc.
    fake_domain()-&gt;();  # atqueaut.gov, etc.
    fake_email()-&gt;();   # john.smith@atqueaut.gov, etc.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fake data generators for Internet-related data.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_tld</h3>
<pre>    $generator = fake_tld();
</pre>
<p>Returns a generator that randomly selects from a weighted list of about 50 domain suffixes based on a list of the top 500 domains by inbound root-domain links.</p> <h3>fake_domain</h3>
<pre>    $generator = fake_domain();
</pre>
<p>Returns a generator that concatenates two random words with a random domain suffix.</p> <h3>fake_email</h3>
<pre>    $generator = fake_email();
</pre>
<p>Returns a generator that constructs an email from a random name and a random domain.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
