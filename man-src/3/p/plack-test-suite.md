---
title: "Plack::Test::Suite(3)"
name: "plack-test-suite"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-test-suite/"
description: "Plack::Test::Suite – Test suite for Plack handlers"
---

<p>Plack::Test::Suite – Test suite for Plack handlers</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::More;
  use Plack::Test::Suite;
  Plack::Test::Suite-&gt;run_server_tests('Your::Handler');
  done_testing;</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Test::Suite is a test suite to test a new PSGI server implementation. It automatically loads a new handler environment and uses LWP to send HTTP requests to the local server to make sure your handler implements the PSGI specification correctly.</p>
<p>Note that the handler name doesn't include the &quot;Plack::Handler::&quot; prefix, i.e. if you have a new Plack handler Plack::Handler::Foo, your test script would look like:</p>

<pre>  Plack::Test::Suite-&gt;run_server_tests('Foo');
</pre>
<p>Developers writing Plack applications should look at &quot;Plack::Test&quot; for testing, as subclassing &quot;Plack::Handler&quot; is for developing server implementations.</p> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno</p>
<p>Tatsuhiko Miyagawa</p>
<p>Kazuho Oku</p>
