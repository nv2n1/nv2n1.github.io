---
title: "Mojolicious::Lite(3)"
name: "mojolicious-lite"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-lite/"
description: "Mojolicious::Lite – Micro real-time web framework"
---

<p>Mojolicious::Lite – Micro real-time web framework</p> <h2>SYNOPSIS</h2>
<pre><code>  # Automatically enables "strict", "warnings", "utf8" and Perl 5.16 features
  use Mojolicious::Lite -signatures;
  # Route with placeholder
  get '/:foo' =&gt; sub ($c) {
    my $foo = $c-&gt;param('foo');
    $c-&gt;render(text =&gt; "Hello from $foo.");
  };
  # Start the Mojolicious command system
  app-&gt;start;</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Lite is a tiny domain specific language built around Mojolicious, made up of only about a dozen Perl functions.</p>
<p>On Perl 5.20+ you can also use a &quot;-signatures&quot; flag to enable support for subroutine signatures.</p>

<pre>  use Mojolicious::Lite -signatures;
  get '/:foo' =&gt; sub ($c) {
    my $foo = $c-&gt;param('foo');
    $c-&gt;render(text =&gt; &quot;Hello from $foo.&quot;);
  };
  app-&gt;start;
</pre>
<p>See Mojolicious::Guides::Tutorial for more!</p> <h2>GROWING</h2>
<p>While Mojolicious::Guides::Growing will give you a detailed introduction to growing a Mojolicious::Lite prototype into a well-structured Mojolicious application, here we have collected a few snippets that illustrate very well just how similar both of them are.</p> <h3>Routes</h3>
<p>The functions &quot;get&quot;, &quot;post&quot; and friends all have equivalent methods.</p>

<pre>  # Mojolicious::Lite
  get '/foo' =&gt; sub ($c) {
    $c-&gt;render(text =&gt; 'Hello World!');
  };
  # Mojolicious
  sub startup ($self) {
  
    my $routes = $self-&gt;routes;
    $routes-&gt;get('/foo' =&gt; sub ($c) {
      $c-&gt;render(text =&gt; 'Hello World!');
    });
  }
</pre> <h3>Application</h3>
<p>The application object you can access with the function &quot;app&quot; is the first argument passed to the &quot;startup&quot; method.</p>

<pre>  # Mojolicious::Lite
  app-&gt;max_request_size(16777216);
  # Mojolicious
  sub startup ($self) {
    $self-&gt;max_request_size(16777216);
  }
</pre> <h3>Plugins</h3>
<p>Instead of the &quot;plugin&quot; function you just use the method &quot;plugin&quot; in Mojolicious.</p>

<pre>  # Mojolicious::Lite
  plugin 'Config';
  # Mojolicious
  sub startup ($self) {
    $self-&gt;plugin('Config');
  }
</pre> <h3>Helpers</h3>
<p>Similar to plugins, instead of the &quot;helper&quot; function you just use the method &quot;helper&quot; in Mojolicious.</p>

<pre>  # Mojolicious::Lite
  helper two =&gt; sub ($c) {
    return 1 + 1;
  };
  # Mojolicious
  sub startup ($self) {
    $self-&gt;helper(two =&gt; sub ($c) {
      return 1 + 1;
    });
  }
</pre> <h3>Under</h3>
<p>Instead of sequential function calls, we can use methods to build a tree with nested routes, that much better illustrates how routes work internally.</p>

<pre>  # Mojolicious::Lite
  under '/foo';
  get '/bar' =&gt; sub ($c) {...};
  # Mojolicious
  sub startup ($self) {
    my $routes = $self-&gt;routes;
    my $foo = $routes-&gt;under('/foo');
    $foo-&gt;get('/bar' =&gt; sub ($c) {...});
  }
</pre> <h2>FUNCTIONS</h2>
<p>Mojolicious::Lite implements the following functions, which are automatically exported.</p> <h3>any</h3>
<pre>  my $route = any '/:foo' =&gt; sub ($c) {...};
  my $route = any '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = any '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = any '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = any ['GET', 'POST'] =&gt; '/:foo' =&gt; sub ($c) {...};
  my $route = any ['GET', 'POST'] =&gt; '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = any ['GET', 'POST'] =&gt; '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;any&quot; in Mojolicious::Routes::Route, matching any of the listed HTTP request methods or all. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>app</h3>
<pre>  my $app = app;
</pre>
<p>Returns the Mojolicious::Lite application object, which is a subclass of Mojolicious.</p>

<pre>  # Use all the available attributes and methods
  app-&gt;log-&gt;level('error');
  app-&gt;defaults(foo =&gt; 'bar');
</pre> <h3>del</h3>
<pre>  my $route = del '/:foo' =&gt; sub ($c) {...};
  my $route = del '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = del '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = del '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = del '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;delete&quot; in Mojolicious::Routes::Route, matching only &quot;DELETE&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>get</h3>
<pre>  my $route = get '/:foo' =&gt; sub ($c) {...};
  my $route = get '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = get '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = get '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = get '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;get&quot; in Mojolicious::Routes::Route, matching only &quot;GET&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>group</h3>
<pre>  group {...};
</pre>
<p>Start a new route group.</p> <h3>helper</h3>
<pre>  helper foo =&gt; sub ($c, @args) {...};
</pre>
<p>Add a new helper with &quot;helper&quot; in Mojolicious.</p> <h3>hook</h3>
<pre>  hook after_dispatch =&gt; sub ($c) {...};
</pre>
<p>Share code with &quot;hook&quot; in Mojolicious.</p> <h3>options</h3>
<pre>  my $route = options '/:foo' =&gt; sub ($c) {...};
  my $route = options '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = options '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = options '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = options '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;options&quot; in Mojolicious::Routes::Route, matching only &quot;OPTIONS&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>patch</h3>
<pre>  my $route = patch '/:foo' =&gt; sub ($c) {...};
  my $route = patch '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = patch '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = patch '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = patch '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;patch&quot; in Mojolicious::Routes::Route, matching only &quot;PATCH&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>plugin</h3>
<pre>  plugin SomePlugin =&gt; {foo =&gt; 23};
</pre>
<p>Load a plugin with &quot;plugin&quot; in Mojolicious.</p> <h3>post</h3>
<pre>  my $route = post '/:foo' =&gt; sub ($c) {...};
  my $route = post '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = post '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = post '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = post '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;post&quot; in Mojolicious::Routes::Route, matching only &quot;POST&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>put</h3>
<pre>  my $route = put '/:foo' =&gt; sub ($c) {...};
  my $route = put '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = put '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = put '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = put '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;put&quot; in Mojolicious::Routes::Route, matching only &quot;PUT&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>query</h3>
<pre>  my $route = query '/:foo' =&gt; sub ($c) {...};
  my $route = query '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = query '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = query '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = query '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;query&quot; in Mojolicious::Routes::Route, matching only &quot;QUERY&quot; requests. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>under</h3>
<pre>  my $route = under sub ($c) {...};
  my $route = under '/:foo' =&gt; sub ($c) {...};
  my $route = under '/:foo' =&gt; {foo =&gt; 'bar'};
  my $route = under '/:foo' =&gt; [foo =&gt; qr/\w+/];
  my $route = under '/:foo' =&gt; (agent =&gt; qr/Firefox/);
  my $route = under [format =&gt; ['json', 'yaml']];
</pre>
<p>Generate nested route with &quot;under&quot; in Mojolicious::Routes::Route, to which all following routes are automatically appended. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>websocket</h3>
<pre>  my $route = websocket '/:foo' =&gt; sub ($c) {...};
  my $route = websocket '/:foo' =&gt; sub ($c) {...} =&gt; 'name';
  my $route = websocket '/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...};
  my $route = websocket '/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...};
  my $route = websocket '/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...};
</pre>
<p>Generate route with &quot;websocket&quot; in Mojolicious::Routes::Route, matching only WebSocket handshakes. See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Lite inherits all attributes from Mojolicious.</p> <h2>METHODS</h2>
<p>Mojolicious::Lite inherits all methods from Mojolicious.</p> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
