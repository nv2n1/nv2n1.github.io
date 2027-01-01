---
title: "Router::Simple(3)"
name: "router-simple"
section: "3"
letter: "r"
url: "/docs/linux/man/3-router-simple/"
description: "Router::Simple – simple HTTP router"
---

<p>Router::Simple – simple HTTP router</p> <h2>SYNOPSIS</h2>
<pre><code>    use Router::Simple;
    my $router = Router::Simple-&gt;new();
    $router-&gt;connect('/', {controller =&gt; 'Root', action =&gt; 'show'});
    $router-&gt;connect('/blog/{year}/{month}', {controller =&gt; 'Blog', action =&gt; 'monthly'});
    my $app = sub {
        my $env = shift;
        if (my $p = $router-&gt;match($env)) {
            # $p = { controller =&gt; 'Blog', action =&gt; 'monthly', ... }
        } else {
            [404, [], ['not found']];
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>Router::Simple is a simple router class.</p>
<p>Its main purpose is to serve as a dispatcher for web applications.</p>
<p>Router::Simple can match against PSGI $env directly, which means it's easy to use with PSGI supporting web frameworks.</p> <h2>HOW TO WRITE A ROUTING RULE</h2> <h3>plain string</h3>
<pre>    $router-&gt;connect( '/foo', { controller =&gt; 'Root', action =&gt; 'foo' } );
</pre> <h3>:name notation</h3>
<pre>    $router-&gt;connect( '/wiki/:page', { controller =&gt; 'WikiPage', action =&gt; 'show' } );
    ...
    $router-&gt;match('/wiki/john');
    # =&gt; {controller =&gt; 'WikiPage', action =&gt; 'show', page =&gt; 'john' }
</pre>
<p>':name' notation matches &quot;qr{([^/]+)}&quot;.</p> <h3>'*' notation</h3>
<pre>    $router-&gt;connect( '/download/*.*', { controller =&gt; 'Download', action =&gt; 'file' } );
    ...
    $router-&gt;match('/download/path/to/file.xml');
    # =&gt; {controller =&gt; 'Download', action =&gt; 'file', splat =&gt; ['path/to/file', 'xml'] }
</pre>
<p>'*' notation matches &quot;qr{(.+)}&quot;. You will get the captured argument as an array ref for the special key &quot;splat&quot;.</p> <h3>'{year}' notation</h3>
<pre>    $router-&gt;connect( '/blog/{year}', { controller =&gt; 'Blog', action =&gt; 'yearly' } );
    ...
    $router-&gt;match('/blog/2010');
    # =&gt; {controller =&gt; 'Blog', action =&gt; 'yearly', year =&gt; 2010 }
</pre>
<p>'{year}' notation matches &quot;qr{([^/]+)}&quot;, and it will be captured.</p> <h3>'{year:[0-9]+}' notation</h3>
<pre>    $router-&gt;connect( '/blog/{year:[0-9]+}/{month:[0-9]{2}}', { controller =&gt; 'Blog', action =&gt; 'monthly' } );
    ...
    $router-&gt;match('/blog/2010/04');
    # =&gt; {controller =&gt; 'Blog', action =&gt; 'monthly', year =&gt; 2010, month =&gt; '04' }
</pre>
<p>You can specify regular expressions in named captures.</p> <h3>regexp</h3>
<pre>    $router-&gt;connect( qr{/blog/(\d+)/([0-9]{2})', { controller =&gt; 'Blog', action =&gt; 'monthly' } );
    ...
    $router-&gt;match('/blog/2010/04');
    # =&gt; {controller =&gt; 'Blog', action =&gt; 'monthly', splat =&gt; [2010, '04'] }
</pre>
<p>You can use Perl5's powerful regexp directly, and the captured values are stored in the special key &quot;splat&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>my $router = Router::Simple-&gt;<b>new()</b>;</dt> 
<dd>Creates a new instance of Router::Simple.</dd> 
<dt>$router-&gt;<b>method_not_allowed()</b> : Boolean</dt> 
<dd>This method returns last &quot;$router-&gt;match()&quot; call is rejected by HTTP method or not.</dd> 
<dt>$router-&gt;connect([$name, ] $pattern, \%destination[, \%options])</dt> 
<dd>Adds a new rule to $router.  <pre>    $router-&gt;connect( '/', { controller =&gt; 'Root', action =&gt; 'index' } );
    $router-&gt;connect( 'show_entry', '/blog/:id',
        { controller =&gt; 'Blog', action =&gt; 'show' } );
    $router-&gt;connect( '/blog/:id', { controller =&gt; 'Blog', action =&gt; 'show' } );
    $router-&gt;connect( '/comment', { controller =&gt; 'Comment', action =&gt; 'new_comment' }, {method =&gt; 'POST'} );
    </pre> <p>&quot;\%destination&quot; will be used by <i>match</i> method.</p> <p>You can specify some optional things to &quot;\%options&quot;. The current version supports 'method', 'host', and 'on_match'.</p> </dd>
</dl> <dl> 
<dt>method</dt> 
<dd>'method' is an ArrayRef[String] or String that matches <b>REQUEST_METHOD</b> in $req.</dd> 
<dt>host</dt> 
<dd>'host' is a String or Regexp that matches <b>HTTP_HOST</b> in $req.</dd> 
<dt>on_match</dt> 
<dd> <pre>    $r-&gt;connect(
        '/{controller}/{action}/{id}',
        {},
        {
            on_match =&gt; sub {
                my($env, $match) = @_;
                $match-&gt;{referer} = $env-&gt;{HTTP_REFERER};
                return 1;
            }
        }
    );
    </pre> <p>A function that evaluates the request. Its signature must be &quot;($environ, $match) =&gt; bool&quot;. It should return true if the match is successful or false otherwise. The first argument is $env which is either a PSGI environment or a request path, depending on what you pass to &quot;match&quot; method; the second is the routing variables that would be returned if the match succeeds.</p> <p>The function can modify $env (in case it's a reference) and $match in place to affect which variables are returned. This allows a wide range of transformations.</p> </dd>
</dl> 
<dl> 
<dt>&quot;$router-&gt;submapper($path, [\%dest, [\%opt]])&quot;</dt> 
<dd> <pre>    $router-&gt;submapper('/entry/', {controller =&gt; 'Entry'})
    </pre> <p>This method is shorthand for creating new instance of Router::Simple::Submapper.</p> <p>The arguments will be passed to &quot;Router::Simple::SubMapper-&gt;new(%args)&quot;.</p> </dd> 
<dt>&quot;$match = $router-&gt;match($env|$path)&quot;</dt> 
<dd>Matches a URL against one of the contained routes. <p>The parameter is either a PSGI $env or a plain string that represents a path.</p> <p>This method returns a plain hashref that would look like:</p>  <pre>    {
        controller =&gt; 'Blog',
        action     =&gt; 'daily',
        year =&gt; 2010, month =&gt; '03', day =&gt; '04',
    }
    </pre> <p>It returns undef if no valid match is found.</p> </dd> 
<dt>&quot;my ($match, $route) = $router-&gt;routematch($env|$path);&quot;</dt> 
<dd>Match a URL against one of the routes contained. <p>Will return undef if no valid match is found, otherwise a result hashref and a Router::Simple::Route object is returned.</p> </dd> 
<dt>&quot;$router-&gt;as_string()&quot;</dt> 
<dd>Dumps $router as string. <p>Example output:</p>  <pre>    home         GET  /
    blog_monthly GET  /blog/{year}/{month}
                 GET  /blog/{year:\d{1,4}}/{month:\d{2}}/{day:\d\d}
                 POST /comment
                 GET  /
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Tokuhiro Matsuno &lt;tokuhirom AAJKLFJEF@ GMAIL COM&gt;</p> <h2>THANKS TO</h2>
<p>Tatsuhiko Miyagawa</p>
<p>Shawn M Moore</p>
<p>routes.py &lt;http://routes.groovie.org/&gt;.</p> <h2>SEE ALSO</h2>
<p>Router::Simple is inspired by routes.py &lt;http://routes.groovie.org/&gt;.</p>
<p>Path::Dispatcher is similar, but so complex.</p>
<p>Path::Router is heavy. It depends on Moose.</p>
<p>HTTP::Router has many dependencies. It is not well documented.</p>
<p>HTTPx::Dispatcher is my old one. It does not provide an OO-ish interface.</p> <h2>THANKS TO</h2>
<p>DeNA</p> <h2>LICENSE</h2>
<p>Copyright (C) Tokuhiro Matsuno</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
