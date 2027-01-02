---
title: "CHI::Memoize(3)"
name: "chi-memoize"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-memoize/"
description: "CHI::Memoize – Make functions faster with memoization, via CHI"
---

<p>CHI::Memoize – Make functions faster with memoization, via CHI</p> <h2>VERSION</h2>
<p>version 0.07</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI::Memoize qw(:all);
    
    # Straight memoization in memory
    memoize('func');
    memoize('Some::Package::func');
    # Memoize to a file or to memcached
    memoize( 'func', driver =&gt; 'File', root_dir =&gt; '/path/to/cache' );
    memoize( 'func', driver =&gt; 'Memcached', servers =&gt; ["127.0.0.1:11211"] );
    # Expire after one hour
    memoize('func', expires_in =&gt; '1h');
    
    # Memoize based on the second and third argument to func
    memoize('func', key =&gt; sub { $_[1], $_[2] });</code></pre><h2>DESCRIPTION</h2>
<p>&quot;`Memoizing' a function makes it faster by trading space for time. It does this by caching the return values of the function in a table. If you call the function again with the same arguments, &quot;memoize&quot; jumps in and gives you the value out of the table, instead of letting the function compute the value all over again.&quot; -- quoted from the original Memoize</p>
<p>For a bit of history and motivation, see</p>

<pre>    http://www.openswartz.com/2012/05/06/memoize-revisiting-a-twelve-year-old-api/
</pre>
<p>&quot;CHI::Memoize&quot; provides the same facility as Memoize, but backed by CHI. This means, among other things, that you can</p>
<ul> <li>specify expiration times (expires_in) and conditions (expire_if)</li> <li>memoize to different backends, e.g. File, Memcached, DBI, or to multilevel caches</li> <li>handle arbitrarily complex function arguments (via CHI key serialization)</li>
</ul> <h3>FUNCTIONS</h3>
<p>All of these are importable; only &quot;memoize&quot; is imported by default. &quot;use Memoize qw(:all)&quot; will import them all as well as the &quot;NO_MEMOIZE&quot; constant.</p>
<dl> 
<dt>memoize ($func, %options)</dt> 
<dd>Creates a new function wrapped around <i>$func</i><i></i> that caches results based on passed arguments. <p><i>$func</i><i></i> can be a function name (with or without a package prefix) or an anonymous function. In the former case, the name is rebound to the new function. In either case a code ref to the new wrapper function is returned.</p>  <pre>    # Memoize a named function
    memoize('func');
    memoize('Some::Package::func');
    # Memoize an anonymous function
    $anon = memoize($anon);
    </pre> <p>By default, the cache key is formed from combining the full function name, the calling context (&quot;L&quot; or &quot;S&quot;), and all the function arguments with canonical JSON (sorted hash keys). e.g. these calls will be memoized together:</p>  <pre>    memoized_function({a =&gt; 5, b =&gt; 6, c =&gt; { d =&gt; 7, e =&gt; 8 }});
    memoized_function({b =&gt; 6, c =&gt; { e =&gt; 8, d =&gt; 7 }, a =&gt; 5});
    </pre> <p>because the two hashes being passed are canonically the same. But these will be memoized separately because of context:</p>  <pre>     my $scalar = memoized_function(5);
     my @list = memoized_function(5);
    </pre> <p>By default, the cache namespace is formed from the full function name or the stringified code reference. This allows you to introspect and clear the memoized results for a particular function.</p> <p>&quot;memoize&quot; throws an error if <i>$func</i><i></i> is already memoized.</p> <p>See OPTIONS below for what can go in the options hash.</p> </dd> 
<dt>memoized ($func)</dt> 
<dd>Returns a CHI::Memoize::Info object if <i>$func</i><i></i> has been memoized, or undef if it has not been memoized.  <pre>    # The CHI cache where memoize results are stored
    #
    my $cache = memoized($func)-&gt;cache;
    $cache-&gt;clear;
    # Code references to the original function and to the new wrapped function
    #
    my $orig = memoized($func)-&gt;orig;
    my $wrapped = memoized($func)-&gt;wrapped;
    </pre> </dd> 
<dt>unmemoize ($func)</dt> 
<dd>Removes the wrapper around <i>$func</i><i></i>, restoring it to its original unmemoized state. Also clears the memoize cache if possible (not supported by all drivers, particularly memcached). Throws an error if <i></i><i>$func</i><i></i> has not been memoized.  <pre>    memoize('Some::Package::func');
    ...
    unmemoize('Some::Package::func');
    </pre> </dd>
</dl> <h3>OPTIONS</h3>
<p>The following options can be passed to &quot;memoize&quot;.</p>
<dl> 
<dt>key</dt> 
<dd>Specifies a code reference that takes arguments passed to the function and returns a cache key. The key may be returned as a list, list reference or hash reference; it will automatically be serialized to JSON in canonical mode (sorted hash keys). <p>For example, this uses the second and third argument to the function as a key:</p>  <pre>    memoize('func', key =&gt; sub { @_[1..2] });
    </pre> <p>and this is useful for functions that accept a list of key/value pairs:</p>  <pre>    # Ignore order of key/value pairs
    memoize('func', key =&gt; sub { %@_ });
    </pre> <p>Regardless of what key you specify, it will automatically be prefixed with the full function name and the calling context (&quot;L&quot; or &quot;S&quot;).</p> <p>If the coderef returns &quot;CHI::Memoize::NO_MEMOIZE&quot; (or &quot;NO_MEMOIZE&quot; if you import it), this call won't be memoized. This is useful if you have a cache of limited size or if you know certain arguments will yield nondeterministic results. e.g.</p>  <pre>    memoize('func', key =&gt; sub { $is_worth_caching ? @_ : NO_MEMOIZE });
    </pre> </dd> 
<dt>set and get options</dt> 
<dd>You can pass any of CHI's set options (e.g. expires_in, expires_variance) or get options (e.g. expire_if, busy_lock). e.g.  <pre>    # Expire after one hour
    memoize('func', expires_in =&gt; '1h');
    
    # Expire when a particular condition occurs
    memoize('func', expire_if =&gt; sub { ... });
    </pre> </dd> 
<dt>cache options</dt> 
<dd>Any remaining options will be passed to the CHI constructor to generate the cache:  <pre>    # Store in file instead of memory
    memoize( 'func', driver =&gt; 'File', root_dir =&gt; '/path/to/cache' );
    # Store in memcached instead of memory
    memoize('func', driver =&gt; 'Memcached', servers =&gt; [&quot;127.0.0.1:11211&quot;]);
    </pre> <p>Unless specified, the namespace is generated from the full name of the function being memoized.</p> <p>You can also specify an existing cache object:</p>  <pre>    # Store in memcached instead of memory
    my $cache = CHI-&gt;new(driver =&gt; 'Memcached', servers =&gt; [&quot;127.0.0.1:11211&quot;]);
    memoize('func', cache =&gt; $cache);
    </pre> </dd>
</dl> <h2>CLONED VS RAW REFERENCES</h2>
<p>By default &quot;CHI&quot;, and thus &quot;CHI::Memoize&quot;, returns a deep clone of the stored value <i>even</i> when caching in memory. e.g. in this code</p>

<pre>    # func returns a list reference
    memoize('func');
    my $ref1 = func();
    my $ref2 = func();
</pre>
<p>$ref1 and $ref2 will be references to two completely different lists which have the same contained values. More specifically, the value is serialized by Storable on &quot;set&quot; and deserialized (hence cloned) on &quot;get&quot;.</p>
<p>The advantage here is that it is safe to modify a reference returned from a memoized function; your modifications won't affect the cached value.</p>

<pre>    my $ref1 = func();
    push(@$ref1, 3, 4, 5);
    my $ref2 = func();
    # $ref2 does not have 3, 4, 5
</pre>
<p>The disadvantage is that it takes extra time to serialize and deserialize the value, and that some values like code references may be more difficult to store. And cloning may not be what you want at all, e.g. if you are returning objects.</p>
<p>Alternatively you can use CHI::Driver::RawMemory, which will store raw references the way &quot;Memoize&quot; does. Now, however, any modifications to the contents of a returned reference will affect the cached value.</p>

<pre>    memoize('func', driver =&gt; 'RawMemory');
    my $ref1 = func();
    push(@$ref1, 3, 4, 5);
    my $ref2 = func();
    # $ref1 eq $ref2
    # $ref2 has 3, 4, 5
</pre> <h2>CAVEATS</h2>
<p>The caveats of Memoize apply here as well. To summarize:</p>
<ul> <li>Do not memoize a function whose behavior depends on program state other than its own arguments, unless you explicitly capture that state in your computed key.</li> <li>Do not memoize a function with side effects, as the side effects won't happen on a cache hit.</li> <li>Do not memoize a very simple function, as the costs of caching will outweigh the costs of the function itself.</li>
</ul> <h2>KNOWN BUGS</h2>
<dl> 
<dt>•</dt> 
<dd>Memoizing a function will affect its call stack and its prototype.</dd>
</dl> <h2>RELATED MODULES</h2>
<p>A number of modules address a subset of the problems addressed by this module, including:</p>
<ul> <li>Memoize::Expire - pluggable expiration of memoized values</li> <li>Memoize::ExpireLRU - provides LRU expiration for Memoize</li> <li>Memoize::Memcached - use a memcached cache to memoize functions</li>
</ul> <h2>SUPPORT</h2>
<p>Questions and feedback are welcome, and should be directed to the perl-cache mailing list:</p>

<pre>    http://groups.google.com/group/perl-cache-discuss
</pre>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=CHI-Memoize
    bug-chi-memoize@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-chi-memoize
    git clone git://github.com/jonswar/perl-chi-memoize.git
</pre> <h2>SEE ALSO</h2>
<p>CHI, Memoize</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2011 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
