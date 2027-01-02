---
title: "Plack::Test::ExternalServer(3)"
name: "plack-test-externalserver"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-test-externalserver/"
description: "Plack::Test::ExternalServer – Run HTTP tests on external live servers"
---

<p>Plack::Test::ExternalServer – Run HTTP tests on external live servers</p> <h2>VERSION</h2>
<p>version 0.02</p> <h2>SYNOPSIS</h2>
<pre><code>    $ PLACK_TEST_IMPL=Plack::Test::ExternalServer \
      PLACK_TEST_EXTERNALSERVER_URI=http://myhost.example/myapp/ \
      perl my_plack_test.t</code></pre><h2>DESCRIPTION</h2>
<p>This module allows your to run your Plack::Test tests against an external server instead of just against a local application through either mocked HTTP or a locally spawned server.</p>
<p>See Plack::Test on how to write tests that can use this module.</p> <h2>ENVIRONMENT VARIABLES</h2>
<dl> 
<dt>PLACK_TEST_EXTERNALSERVER_URI</dt> 
<dd>The value of this variable will be used as the base uri for requests to the external server.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Plack::Test</p>
<p>Plack::Test::Server</p>
<p>Plack::Test::MockHTTP</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>CONTRIBUTOR</h2>
<p>Karen Etheridge &lt;ether@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
