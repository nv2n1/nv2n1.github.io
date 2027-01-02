---
title: "File::KDBX::Key::ChallengeResponse(3)"
name: "file-kdbx-key-challengeresponse"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-key-challengeresponse/"
description: "File::KDBX::Key::ChallengeResponse – A challenge-response key"
---

<p>File::KDBX::Key::ChallengeResponse – A challenge-response key</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>SYNOPSIS</h2>
<pre><code>    use File::KDBX::Key::ChallengeResponse;
    my $responder = sub {
        my $challenge = shift;
        ...;    # generate a response based on a secret of some sort
        return $response;
    };
    my $key = File::KDBX::Key::ChallengeResponse-&gt;new($responder);</code></pre><h2>DESCRIPTION</h2>
<p>A challenge-response key is kind of like multifactor authentication, except you don't really <i>authenticate</i> to a KDBX database because it's not a service. Specifically it would be the &quot;what you have&quot; component. It assumes there is some device that can store a key that is only known to the owner of a database. A challenge is made to the device and the response generated based on the key is used as the raw key.</p>
<p>Inherets methods and attributes from File::KDBX::Key.</p>
<p>This is a generic implementation where a responder subroutine is provided to provide the response. There is also File::KDBX::Key::YubiKey which is a subclass that allows YubiKeys to be responder devices.</p> <h2>METHODS</h2> <h3>raw_key</h3>
<pre>    $raw_key = $key-&gt;raw_key;
    $raw_key = $key-&gt;raw_key($challenge);
</pre>
<p>Get the raw key which is the response to a challenge. The response will be saved so that subsequent calls (with or without the challenge) can provide the response without challenging the responder again. Only one response is saved at a time; if you call this with a different challenge, the new response is saved over any previous response.</p> <h3>challenge</h3>
<pre>    $response = $key-&gt;challenge($challenge, @options);
</pre>
<p>Issue a challenge and get a response, or throw if the responder failed to provide one.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
