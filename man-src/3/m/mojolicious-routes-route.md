---
title: "Mojolicious::Routes::Route(3)"
name: "mojolicious-routes-route"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mojolicious-routes-route/"
description: "Mojolicious::Routes::Route – Route"
---

<p>Mojolicious::Routes::Route – Route</p> <h2>SYNOPSIS</h2>
<pre><code>  use Mojolicious::Routes::Route;
  my $r = Mojolicious::Routes::Route-&gt;new;</code></pre><h2>DESCRIPTION</h2>
<p>Mojolicious::Routes::Route is the route container used by Mojolicious::Routes.</p> <h2>ATTRIBUTES</h2>
<p>Mojolicious::Routes::Route implements the following attributes.</p> <h3>children</h3>
<pre>  my $children = $r-&gt;children;
  $r           = $r-&gt;children([Mojolicious::Routes::Route-&gt;new]);
</pre>
<p>The children of this route, used for nesting routes.</p> <h3>inline</h3>
<pre>  my $bool = $r-&gt;inline;
  $r       = $r-&gt;inline($bool);
</pre>
<p>Allow &quot;under&quot; semantics for this route.</p> <h3>parent</h3>
<pre>  my $parent = $r-&gt;parent;
  $r         = $r-&gt;parent(Mojolicious::Routes::Route-&gt;new);
</pre>
<p>The parent of this route, usually a Mojolicious::Routes::Route object. Note that this attribute is weakened.</p> <h3>partial</h3>
<pre>  my $bool = $r-&gt;partial;
  $r       = $r-&gt;partial($bool);
</pre>
<p>Route has no specific end, remaining characters will be captured in &quot;path&quot;.</p> <h3>pattern</h3>
<pre>  my $pattern = $r-&gt;pattern;
  $r          = $r-&gt;pattern(Mojolicious::Routes::Pattern-&gt;new);
</pre>
<p>Pattern for this route, defaults to a Mojolicious::Routes::Pattern object.</p> <h2>METHODS</h2>
<p>Mojolicious::Routes::Route inherits all methods from Mojo::Base and implements the following new ones.</p> <h3>add_child</h3>
<pre>  $r = $r-&gt;add_child(Mojolicious::Routes::Route-&gt;new);
</pre>
<p>Add a child to this route, it will be automatically removed from its current parent if necessary.</p>

<pre>  # Reattach route
  $r-&gt;add_child($r-&gt;find('foo'));
</pre> <h3>any</h3>
<pre>  my $route = $r-&gt;any;
  my $route = $r-&gt;any('/:foo');
  my $route = $r-&gt;any('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;any('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;any('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;any('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;any('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
  my $route = $r-&gt;any(['GET', 'POST'] =&gt; '/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;any(['GET', 'POST'] =&gt; '/:foo' =&gt; [foo =&gt; qr/\w+/]);
</pre>
<p>Generate Mojolicious::Routes::Route object matching any of the listed HTTP request methods or all.</p>

<pre>  # Route with pattern and destination
  $r-&gt;any('/user')-&gt;to('user#whatever');
</pre>
<p>All arguments are optional, but some have to appear in a certain order, like the two supported array reference values, which contain the HTTP methods to match and restrictive placeholders.</p>

<pre>  # Route with HTTP methods, pattern, restrictive placeholders and destination
  $r-&gt;any(['DELETE', 'PUT'] =&gt; '/:foo' =&gt; [foo =&gt; qr/\w+/])-&gt;to('foo#bar');
</pre>
<p>There are also two supported string values, containing the route pattern and the route name, defaulting to the pattern &quot;/&quot; and a name based on the pattern.</p>

<pre>  # Route with pattern, name and destination
  $r-&gt;any('/:foo' =&gt; 'foo_route')-&gt;to('foo#bar');
</pre>
<p>An arbitrary number of key/value pairs in between the route pattern and name can be used to specify route conditions.</p>

<pre>  # Route with pattern, condition and destination
  $r-&gt;any('/' =&gt; (agent =&gt; qr/Firefox/))-&gt;to('foo#bar');
</pre>
<p>A hash reference is used to specify optional placeholders and default values for the stash.</p>

<pre>  # Route with pattern, optional placeholder and destination
  $r-&gt;any('/:foo' =&gt; {foo =&gt; 'bar'})-&gt;to('foo#bar');
</pre>
<p>And a code reference can be used to specify a &quot;cb&quot; value to be merged into the default values for the stash.</p>

<pre>  # Route with pattern and a closure as destination
  $r-&gt;any('/:foo' =&gt; sub ($c) {
    $c-&gt;render(text =&gt; 'Hello World!');
  });
</pre>
<p>See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p> <h3>delete</h3>
<pre>  my $route = $r-&gt;delete;
  my $route = $r-&gt;delete('/:foo');
  my $route = $r-&gt;delete('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;delete('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;delete('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;delete('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;delete('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;DELETE&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;delete('/user')-&gt;to('user#remove');
</pre> <h3>find</h3>
<pre>  my $route = $r-&gt;find('foo');
</pre>
<p>Find child route by name, custom names have precedence over automatically generated ones.</p>

<pre>  # Change default parameters of a named route
  $r-&gt;find('show_user')-&gt;to(foo =&gt; 'bar');
</pre> <h3>get</h3>
<pre>  my $route = $r-&gt;get;
  my $route = $r-&gt;get('/:foo');
  my $route = $r-&gt;get('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;get('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;get('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;get('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;get('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;GET&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;get('/user')-&gt;to('user#show');
</pre> <h3>has_custom_name</h3>
<pre>  my $bool = $r-&gt;has_custom_name;
</pre>
<p>Check if this route has a custom name.</p> <h3>has_websocket</h3>
<pre>  my $bool = $r-&gt;has_websocket;
</pre>
<p>Check if this route has a WebSocket ancestor and cache the result for future checks.</p> <h3>is_endpoint</h3>
<pre>  my $bool = $r-&gt;is_endpoint;
</pre>
<p>Check if this route qualifies as an endpoint.</p> <h3>is_reserved</h3>
<pre>  my $bool = $r-&gt;is_reserved('controller');
</pre>
<p>Check if string is a reserved stash value.</p> <h3>is_websocket</h3>
<pre>  my $bool = $r-&gt;is_websocket;
</pre>
<p>Check if this route is a WebSocket.</p> <h3>methods</h3>
<pre>  my $methods = $r-&gt;methods;
  $r          = $r-&gt;methods('GET');
  $r          = $r-&gt;methods('GET', 'POST');
  $r          = $r-&gt;methods(['GET', 'POST']);
</pre>
<p>Restrict HTTP methods this route is allowed to handle, defaults to no restrictions.</p>

<pre>  # Route with two methods and destination
  $r-&gt;any('/foo')-&gt;methods('GET', 'POST')-&gt;to('foo#bar');
</pre> <h3>name</h3>
<pre>  my $name = $r-&gt;name;
  $r       = $r-&gt;name('foo');
</pre>
<p>The name of this route, defaults to an automatically generated name based on the route pattern. Note that the name &quot;current&quot; is reserved for referring to the current route.</p>

<pre>  # Route with destination and custom name
  $r-&gt;get('/user')-&gt;to('user#show')-&gt;name('show_user');
</pre> <h3>options</h3>
<pre>  my $route = $r-&gt;options;
  my $route = $r-&gt;options('/:foo');
  my $route = $r-&gt;options('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;options('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;options('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;options('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;options('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;OPTIONS&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;options('/user')-&gt;to('user#overview');
</pre> <h3>parse</h3>
<pre>  $r = $r-&gt;parse('/user/:id');
  $r = $r-&gt;parse('/user/:id', id =&gt; qr/\d+/);
  $r = $r-&gt;parse(format =&gt; ['json', 'yaml']);
</pre>
<p>Parse pattern.</p> <h3>patch</h3>
<pre>  my $route = $r-&gt;patch;
  my $route = $r-&gt;patch('/:foo');
  my $route = $r-&gt;patch('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;patch('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;patch('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;patch('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;patch('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;PATCH&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;patch('/user')-&gt;to('user#update');
</pre> <h3>post</h3>
<pre>  my $route = $r-&gt;post;
  my $route = $r-&gt;post('/:foo');
  my $route = $r-&gt;post('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;post('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;post('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;post('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;post('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;POST&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;post('/user')-&gt;to('user#create');
</pre> <h3>put</h3>
<pre>  my $route = $r-&gt;put;
  my $route = $r-&gt;put('/:foo');
  my $route = $r-&gt;put('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;put('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;put('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;put('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;put('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;PUT&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;put('/user')-&gt;to('user#replace');
</pre> <h3>query</h3>
<pre>  my $route = $r-&gt;query;
  my $route = $r-&gt;query('/:foo');
  my $route = $r-&gt;query('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;query('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;query('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;query('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;query('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only &quot;QUERY&quot; requests, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;query('/user')-&gt;to('user#search');
</pre> <h3>remove</h3>
<pre>  $r = $r-&gt;remove;
</pre>
<p>Remove route from parent.</p>

<pre>  # Remove route completely
  $r-&gt;find('foo')-&gt;remove;
  # Reattach route to new parent
  $r-&gt;any('/foo')-&gt;add_child($r-&gt;find('bar')-&gt;remove);
</pre> <h3>render</h3>
<pre>  my $path = $r-&gt;render({foo =&gt; 'bar'});
</pre>
<p>Render route with parameters into a path.</p> <h3>root</h3>
<pre>  my $root = $r-&gt;root;
</pre>
<p>The Mojolicious::Routes object this route is a descendant of.</p> <h3>requires</h3>
<pre>  my $requires = $r-&gt;requires;
  $r           = $r-&gt;requires(foo =&gt; 1);
  $r           = $r-&gt;requires(foo =&gt; 1, bar =&gt; {baz =&gt; 'yada'});
  $r           = $r-&gt;requires([foo =&gt; 1, bar =&gt; {baz =&gt; 'yada'}]);
</pre>
<p>Activate conditions for this route. Note that this automatically disables the routing cache, since conditions are too complex for caching.</p>

<pre>  # Route with condition and destination
  $r-&gt;get('/foo')-&gt;requires(host =&gt; qr/mojolicious\.org/)-&gt;to('foo#bar');
</pre> <h3>suggested_method</h3>
<pre>  my $method = $r-&gt;suggested_method;
</pre>
<p>Suggested HTTP method for reaching this route, &quot;GET&quot; and &quot;POST&quot; are preferred.</p> <h3>to</h3>
<pre>  my $defaults = $r-&gt;to;
  $r           = $r-&gt;to(action =&gt; 'foo');
  $r           = $r-&gt;to({action =&gt; 'foo'});
  $r           = $r-&gt;to('controller#action');
  $r           = $r-&gt;to('controller#action', foo =&gt; 'bar');
  $r           = $r-&gt;to('controller#action', {foo =&gt; 'bar'});
  $r           = $r-&gt;to(Mojolicious-&gt;new);
  $r           = $r-&gt;to(Mojolicious-&gt;new, foo =&gt; 'bar');
  $r           = $r-&gt;to(Mojolicious-&gt;new, {foo =&gt; 'bar'});
  $r           = $r-&gt;to('MyApp');
  $r           = $r-&gt;to('MyApp', foo =&gt; 'bar');
  $r           = $r-&gt;to('MyApp', {foo =&gt; 'bar'});
</pre>
<p>Set default parameters for this route.</p> <h3>to_string</h3>
<pre>  my $str = $r-&gt;to_string;
</pre>
<p>Stringify the whole route.</p> <h3>under</h3>
<pre>  my $route = $r-&gt;under(sub ($c) {...});
  my $route = $r-&gt;under('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;under('/:foo' =&gt; {foo =&gt; 'bar'});
  my $route = $r-&gt;under('/:foo' =&gt; [foo =&gt; qr/\w+/]);
  my $route = $r-&gt;under('/:foo' =&gt; (agent =&gt; qr/Firefox/));
  my $route = $r-&gt;under([format =&gt; ['json', 'yaml']]);
</pre>
<p>Generate Mojolicious::Routes::Route object for a nested route with its own intermediate destination, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are not available). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Longer version
  $r-&gt;any('/:foo' =&gt; sub ($c) {...})-&gt;inline(1);
  # Intermediate destination and prefix shared between two routes
  my $auth = $r-&gt;under('/user')-&gt;to('user#auth');
  $auth-&gt;get('/show')-&gt;to('#show');
  $auth-&gt;post('/create')-&gt;to('#create');
</pre> <h3>websocket</h3>
<pre>  my $route = $r-&gt;websocket;
  my $route = $r-&gt;websocket('/:foo');
  my $route = $r-&gt;websocket('/:foo' =&gt; sub ($c) {...});
  my $route = $r-&gt;websocket('/:foo' =&gt; sub ($c) {...} =&gt; 'name');
  my $route = $r-&gt;websocket('/:foo' =&gt; {foo =&gt; 'bar'} =&gt; sub ($c) {...});
  my $route = $r-&gt;websocket('/:foo' =&gt; [foo =&gt; qr/\w+/] =&gt; sub ($c) {...});
  my $route = $r-&gt;websocket('/:foo' =&gt; (agent =&gt; qr/Firefox/) =&gt; sub ($c) {...});
</pre>
<p>Generate Mojolicious::Routes::Route object matching only WebSocket handshakes, takes the same arguments as &quot;any&quot; (except for the HTTP methods to match, which are implied). See Mojolicious::Guides::Tutorial and Mojolicious::Guides::Routing for more information.</p>

<pre>  # Route with destination
  $r-&gt;websocket('/echo')-&gt;to('example#echo');
</pre> <h2>SHORTCUTS</h2>
<p>In addition to the &quot;ATTRIBUTES&quot; and &quot;METHODS&quot; above you can also call shortcuts provided by &quot;root&quot; on Mojolicious::Routes::Route objects.</p>

<pre>  # Add a &quot;firefox&quot; shortcut
  $r-&gt;root-&gt;add_shortcut(firefox =&gt; sub ($r, $path) {
    $r-&gt;get($path, agent =&gt; qr/Firefox/);
  });
  # Use &quot;firefox&quot; shortcut to generate routes
  $r-&gt;firefox('/welcome')-&gt;to('firefox#welcome');
  $r-&gt;firefox('/bye')-&gt;to('firefox#bye');
</pre> <h2>SEE ALSO</h2>
<p>Mojolicious, Mojolicious::Guides, &lt;https://mojolicious.org&gt;.</p>
