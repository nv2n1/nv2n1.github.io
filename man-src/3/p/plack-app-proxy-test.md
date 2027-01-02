---
title: "Plack::App::Proxy::Test(3)"
name: "plack-app-proxy-test"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-app-proxy-test/"
description: "Plack::App::Proxy::Test – Is utilities to test Plack::App::Proxy."
---

<p>Plack::App::Proxy::Test – Is utilities to test Plack::App::Proxy.</p> <h2>SYNOPSIS</h2>
<pre><code>  test_proxy(
      app   =&gt; $backend_app,
      proxy =&gt; sub { Plack::App::Proxy-&gt;new(remote =&gt; "http://$_[0]:$_[1]") },
      client =&gt; sub {
          my $cb = shift;
          my $res = $cb-&gt;(GET '/');
          ok $res-&gt;is_success, "Check the status line.";
      },
  );</code></pre><h2>DESCRIPTION</h2>
<p>Plack::App::Proxy::Test provids test_proxy function which wraps test_psgi of Plack::Test simply.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>test_proxy</dt> 
<dd> <pre>  test_proxy app    =&gt; $app, 
             proxy  =&gt; $proxy_cb-&gt;($app_host, $app_port), 
             client =&gt; $client_cb-&gt;($cb);
    </pre> </dd>
</dl>
<p>test_proxy runs two servers, '&quot;app&quot;' as an origin server and the proxy server. In '&quot;proxy&quot;' callback, you should create the proxy server instance to send requests to '&quot;app&quot;' server. Then '&quot;client&quot;' callback is called to run your tests. In '&quot;client&quot;' callback, all HTTP requests are sent to '&quot;proxy&quot;' server. (And the proxy server will proxy your request to the app server.)</p> <h2>AUTHOR</h2>
<p>Masahiro Honma &lt;hiratara@cpan.org&gt;</p> <h2>SEE ALSO</h2>
<p>Plack::App::Proxy Plack::Test</p>
