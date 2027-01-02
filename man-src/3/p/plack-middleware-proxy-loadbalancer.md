---
title: "Plack::Middleware::Proxy::LoadBalancer(3)"
name: "plack-middleware-proxy-loadbalancer"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plack-middleware-proxy-loadbalancer/"
description: "Plack::Middleware::Proxy::LoadBalancer – Simple load balancer"
---

<p>Plack::Middleware::Proxy::LoadBalancer – Simple load balancer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Plack::Builder;
  use Plack::App::Proxy;
  builder {
    enable "Proxy::LoadBalancer", backends =&gt; ['http://10.0.0.1:8080', 'http://10.0.0.1:8081'];
    Plack::App::Proxy-&gt;new()-&gt;to_app;
  };</code></pre><h2>DESCRIPTION</h2>
<p>Plack::Middleware::Proxy::LoadBalancer allow you to define several backends.</p> <h2>OPTIONS</h2>
<dl> 
<dt>backends</dt> 
<dd> <pre>  enable &quot;Proxy::LoadBalancer&quot;, backends =&gt; 'http://10.0.0.1:8080';
    </pre> <p>Or</p>  <pre>  enable &quot;Proxy::LoadBalancer&quot;, backends =&gt; ['http://10.0.0.1:8080', 'http://10.0.0.1:8081'];
    </pre> <p>Or</p>  <pre>  enable &quot;Proxy::LoadBalancer&quot;, backends =&gt; {'http://10.0.0.1:8080' =&gt; 0.4, 'http://10.0.0.1:8081' =&gt; 0.5, 'http://10.0.0.1:8002' =&gt; 0.3};
    </pre> <p>More than one backend can be defined. Weight can be given to backends.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Franck Cuny</p> <h2>SEE ALSO</h2>
<p>Plack::App::Proxy</p>
