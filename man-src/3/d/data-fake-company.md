---
title: "Data::Fake::Company(3)"
name: "data-fake-company"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-company/"
description: "Data::Fake::Company – Fake company and job data generators"
---

<p>Data::Fake::Company – Fake company and job data generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Company;
    $fake_company = fake_company()-&gt;();
    $fake_title   = fake_title()-&gt;();</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fake data generators for company names and job titles.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_company</h3>
<pre>    $generator = fake_company();
</pre>
<p>Takes no arguments and returns a generator that returns a randomly generated fake company name.</p> <h3>fake_title</h3>
<pre>    $generator = fake_title();
</pre>
<p>Takes no arguments and returns a generator that returns a randomly generated job title (drawn from a corpus of ~90 common titles sources from Glassdoor).</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
