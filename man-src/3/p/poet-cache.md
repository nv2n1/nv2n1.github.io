---
title: "Poet::Cache(3)"
name: "poet-cache"
section: "3"
letter: "p"
url: "/docs/linux/man/3-poet-cache/"
description: "Poet::Cache – Poet caching with CHI"
---

<p>Poet::Cache -- Poet caching with CHI</p> <h2>SYNOPSIS</h2>
<pre><code>    # In a conf file...
    cache:
       defaults:
          driver: Memcached
          servers: ["10.0.0.15:11211", "10.0.0.15:11212"]
    # In a script...
    use Poet::Script qw($cache);
    # In a module...
    use Poet qw($cache);
    # In a component...
    my $cache = $m-&gt;cache;
    # For an arbitrary namespace...
    my $cache = Poet::Cache-&gt;new(namespace =&gt; 'Some::Namespace')
    # then...
    my $customer = $cache-&gt;get($name);
    if ( !defined $customer ) {
        $customer = get_customer_from_db($name);
        $cache-&gt;set( $name, $customer, "10 minutes" );
    }
    my $customer2 = $cache-&gt;compute($name2, "10 minutes", sub {
        get_customer_from_db($name2)
    });</code></pre><h2>DESCRIPTION</h2>
<p>Poet::Cache is a subclass of CHI. CHI provides a unified caching API over a variety of storage backends, such as memory, plain files, memory mapped files, memcached, and DBI.</p>
<p>Each package and Mason component uses its own CHI namespace so that caches remain separate.</p> <h2>CONFIGURATION</h2>
<p>The Poet configuration entry 'cache', if any, will be passed to Poet::Cache-&gt;<b>config()</b>. This can go in any Poet conf file, e.g. &quot;local.cfg&quot; or &quot;global/cache.cfg&quot;.</p>
<p>Here's a simple configuration that caches everything to files under &quot;data/cache&quot;. This is also the default if no configuration is present.</p>

<pre>   cache:
      defaults:
         driver: File
         root_dir: ${root}/data/cache
</pre>
<p>Here's a more involved configuration that defines several &quot;storage types&quot; and assigns each namespace a storage type.</p>

<pre>   cache:
      defaults:
         expires_variance: 0.2
      storage:
         file:
            driver: File
            root_dir: ${root}/data/cache
         memcached:
            driver: Memcached
            servers: [&quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot;]
            compress_threshold: 4096
      namespace:
         /some/component:       { storage: file, expires_in: 5min }
         /some/other/component: { storage: memcached, expires_in: 1h }
         Some::Library:         { storage: memcached, expires_in: 10min }
</pre>
<p>Given the configuration above, and the code</p>

<pre>    package Some::Library;
    use Poet qw($cache);
</pre>
<p>this $cache will be created with properties</p>

<pre>    driver: Memcached
    servers: [&quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot;]
    compress_threshold: 4096
    expires_in: 10min
</pre> <h2>USAGE</h2> <h3>Obtaining cache handle</h3>
<ul> <li>In a script (namespace will be 'main'):  <pre>    use Poet::Script qw($cache);
    </pre> </li> <li>In a module &quot;MyApp::Foo&quot; (namespace will be 'MyApp::Foo'):  <pre>    use Poet qw($cache);
    </pre> </li> <li>In a component &quot;/foo/bar&quot; (namespace will be '/foo/bar'):  <pre>    my $cache = $m-&gt;cache;
    </pre> </li> <li>Manually for an arbitrary namespace:  <pre>    my $cache = Poet::Cache-&gt;new(namespace =&gt; 'Some::Namespace');
        
    # or
    
    my $cache = MyApp::Cache-&gt;new(category =&gt; 'Some::Namespace');
    </pre> </li>
</ul> <h3>Using cache handle</h3>
<pre>    my $customer = $cache-&gt;get($name);
    if ( !defined $customer ) {
        $customer = get_customer_from_db($name);
        $cache-&gt;set( $name, $customer, &quot;10 minutes&quot; );
    }
    my $customer2 = $cache-&gt;compute($name2, &quot;10 minutes&quot;, sub {
        get_customer_from_db($name2)
    });
</pre>
<p>See CHI and Mason::Plugin::Cache for more details.</p> <h2>MODIFIABLE METHODS</h2>
<p>These methods are not intended to be called externally, but may be useful to override or modify with method modifiers in subclasses.</p>
<dl> 
<dt>initialize_caching</dt> 
<dd>Called once when the Poet environment is initialized. By default, calls &quot;__PACKAGE__-&gt;config&quot; with the configuration entry 'cache'.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Poet</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2012 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
