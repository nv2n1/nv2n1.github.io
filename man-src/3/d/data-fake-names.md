---
title: "Data::Fake::Names(3)"
name: "data-fake-names"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-fake-names/"
description: "Data::Fake::Names – Fake name data generators"
---

<p>Data::Fake::Names – Fake name data generators</p> <h2>VERSION</h2>
<p>version 0.006</p> <h2>SYNOPSIS</h2>
<pre><code>    use Data::Fake::Names;
    fake_first_name()-&gt;();  # Fred, Mary, etc.
    fake_surname()-&gt;();     # Cooke, Boyle, etc.
    fake_name()-&gt;();        # Fred James Cooke, etc.</code></pre><h2>DESCRIPTION</h2>
<p>This module provides fake data generators for person names. Currently, all names are English ASCII, drawn from US government &quot;top names&quot; lists.</p>
<p>All functions are exported by default.</p> <h2>FUNCTIONS</h2> <h3>fake_name</h3>
<pre>    $generator = fake_name();
</pre>
<p>Returns a generator that provides a randomly selected name with first, middle and last name parts.</p> <h3>fake_first_name</h3>
<pre>    $generator = fake_first_name();
</pre>
<p>Returns a generator that provides a randomly selected first name. It will be split 50/50 between male and female names.</p> <h3>fake_surname</h3>
<pre>    $generator = fake_surname();
</pre>
<p>Returns a generator that provides a randomly selected surname.</p> <h2>AUTHOR</h2>
<p>David Golden &lt;dagolden@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2015 by David Golden.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
