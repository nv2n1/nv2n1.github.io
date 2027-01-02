---
title: "Env::Assert(3)"
name: "env-assert"
section: "3"
letter: "e"
url: "/docs/linux/man/3-env-assert/"
description: "Env::Assert – Ensure that the environment variables match what you need, or abort."
---

<p>Env::Assert – Ensure that the environment variables match what you need, or abort.</p> <h2>VERSION</h2>
<p>version 0.015</p> <h2>SYNOPSIS</h2>
<pre><code>    use Env::Assert 'assert';
    # or:
    use Env::Assert assert =&gt; {
        envdesc_file =&gt; 'another-envdesc',
        break_at_first_error =&gt; 1,
    };
    # .envdesc file:
    # MY_VAR=.+
    # use any verified environment variable
    say $ENV{MY_VAR};
    # You can inline the envdesc file:
    use Env::Assert assert =&gt; {
        exact =&gt; 1,
        envdesc =&gt; &lt;&lt;'EOF'
    NUMERIC_VAR=^[[:digit:]]+$
    TIME_VAR=^\d{2}:\d{2}:\d{2}$
    EOF
    };</code></pre><h2>STATUS</h2>
<p>Package Env::Assert is currently being developed so changes in the API are possible, though not likely.</p> <h2>NOTES</h2>
<p>Functionality of Env::Assert has been moved to module Env::Assert::Functions since version 0.013. Env::Assert has a different API now.</p> <h2>METHODS</h2> <h3>assert_env</h3>
<p>Read environment description, <i>.envdesc</i> by default, and compare current environment.</p> <h2>DEPENDENCIES</h2>
<p>No external dependencies outside Perl's standard distribution.</p> <h2>SEE ALSO</h2>
<p>Env::Dot is a &quot;sister&quot; to Env::Assert. Read environment variables from a <i>.env</i> file directly into you program. There is also script <i>envdot</i> which can turn <i>.env</i> file's content into environment variables for different shells.</p> <h2>AUTHOR</h2>
<p>Mikko Koivunalho &lt;mikkoi@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2023 by Mikko Koivunalho.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
