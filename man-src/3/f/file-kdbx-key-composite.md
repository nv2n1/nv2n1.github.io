---
title: "File::KDBX::Key::Composite(3)"
name: "file-kdbx-key-composite"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-key-composite/"
description: "File::KDBX::Key::Composite – A composite key made up of component keys"
---

<p>File::KDBX::Key::Composite – A composite key made up of component keys</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Key::Composite;
    my $key = File::KDBX::Key::Composite-&gt;(\@component_keys);</code></pre><h2>DESCRIPTION</h2>
<p>A composite key is a collection of other keys. A master key capable of unlocking a KDBX database is always a composite key, even if it only has a single component.</p>
<p>Inherets methods and attributes from File::KDBX::Key.</p> <h2>ATTRIBUTES</h2> <h3>keys</h3>
<pre>    \@keys = $key-&gt;keys;
</pre>
<p>Get one or more component File::KDBX::Key.</p> <h2>METHODS</h2> <h3>raw_key</h3>
<pre>    $raw_key = $key-&gt;raw_key;
    $raw_key = $key-&gt;raw_key($challenge);
</pre>
<p>Get the raw key from each component key and return a generated composite raw key.</p> <h3>challenge</h3>
<pre>    $response = $key-&gt;challenge(...);
</pre>
<p>Issues a challenge to any File::KDBX::Key::ChallengeResponse components keys. Arguments are passed through to each component key. The responses are hashed together and the composite response is returned.</p>
<p>Returns empty string if there are no challenge-response components keys.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
