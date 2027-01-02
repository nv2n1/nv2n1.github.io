---
title: "Dancer::Route::Cache(3)"
name: "dancer-route-cache"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dancer-route-cache/"
description: "Dancer::Route::Cache – route caching mechanism for Dancer"
---

<p>Dancer::Route::Cache – route caching mechanism for Dancer</p> <h2>VERSION</h2>
<p>version 1.3522</p> <h2>SYNOPSIS</h2>
<pre><code>    my $cache = Dancer::Route::Cache-&gt;new(
        path_limit =&gt; 300, # optional, defaults to 600 (routes to cache)
        size_limit =&gt; 5M,  # optional, defaults to 10M (10MB)
    );
    # storing a path
    # /new/item/ is the path, $route is a compiled route
    $cache-&gt;store_path( 'get', '/new/item/', $route );
    my $cached_route = $cache-&gt;route_from_path('/new/item/');</code></pre><h2>DESCRIPTION</h2>
<p>When Dancer first starts, it has to compile a regexp list of all the routes. Then, on each request it goes over the compiled routes list and tries to compare the requested path to a route.</p>
<p>A major drawback is that Dancer has to go over the matching on every request, which (especially on CGI-based applications) can be very time consuming.</p>
<p>The caching mechanism allows one to cache some requests to specific routes (but <b>NOT</b> specific results) and run those routes on a specific path. This allows us to speed up Dancer quite a lot.</p> <h2>METHODS/SUBROUTINES</h2> <h3>new(@args)</h3>
<p>Creates a new route cache object.</p>

<pre>    my $cache = Dancer::Route::Cache-&gt;new(
        path_limit =&gt; 100,   # only 100 paths will be cached
        size_limit =&gt; '30M', # max size for cache is 30MB
    );
</pre>
<p>Please check the &quot;ATTRIBUTES&quot; section below to learn about the arguments for new().</p> <h3>route_from_path($path)</h3>
<p>Fetches the route from the path in the cache.</p> <h3>store_path( $method, $path =&gt; $route )</h3>
<p>Stores the route in the cache according to the path and $method.</p>
<p>For developers: the reason we're using an object for this and not directly using the registry hash is because we need to enforce the limits.</p> <h3>parse_size($size)</h3>
<p>Parses the size wanted to bytes. It can handle Kilobytes, Megabytes or Gigabytes.</p>
<p><b>NOTICE:</b> handles bytes, not bits!</p>

<pre>    my $bytes = $cache-&gt;parse_size('30M');
    # doesn't need an existing object
    $bytes = Dancer::Route::Cache-&gt;parse_size('300G'); # works this way too
</pre> <h3>route_cache_size</h3>
<p>Returns a rough calculation the size of the cache. This is used to enforce the size limit.</p> <h3>route_cache_paths</h3>
<p>Returns all the paths in the cache. This is used to enforce the path limit. Please be careful if you use &quot;mount&quot; in Plack::Builder and some applications - routes are linked with applications and same path may be in some applications but with different handlers!</p> <h2>ATTRIBUTES</h2> <h3>size_limit($limit)</h3>
<p>Allows one to set a size limit of the cache.</p>
<p>Returns the limit (post-set).</p>

<pre>    $cache-&gt;size_limit('10K');      # sets limit
    my $limit = $cache-&gt;size_limit; # gets limit
</pre> <h3>path_limit($limit)</h3>
<p>A path limit. That is, the amount of paths that whose routes will be cached.</p>
<p>Returns the limit (post-set).</p>

<pre>    $cache-&gt;path_limit('100');      # sets limit
    my $limit = $cache-&gt;path_limit; # gets limit
</pre> <h2>AUTHOR</h2>
<p>Dancer Core Developers</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010 by Alexis Sukrieh.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
