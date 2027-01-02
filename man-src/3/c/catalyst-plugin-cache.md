---
title: "Catalyst::Plugin::Cache(3)"
name: "catalyst-plugin-cache"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catalyst-plugin-cache/"
description: "Catalyst::Plugin::Cache – Flexible caching support for Catalyst."
---

<p>Catalyst::Plugin::Cache – Flexible caching support for Catalyst.</p> <h2>SYNOPSIS</h2>
<pre><code>        use Catalyst qw/
        Cache
    /;
    # configure a backend or use a store plugin 
    __PACKAGE__-&gt;config-&gt;{'Plugin::Cache'}{backend} = {
        class =&gt; "Cache::Bounded",
        # ... params for Cache::Bounded...
    };
    # typical example for Cache::Memcached::libmemcached
    __PACKAGE__-&gt;config-&gt;{'Plugin::Cache'}{backend} = {
        class   =&gt; "Cache::Memcached::libmemcached",
        servers =&gt; ['127.0.0.1:11211'],
        debug   =&gt; 2,
    };
    # In a controller:
    sub foo : Local {
        my ( $self, $c, $id ) = @_;
        my $cache = $c-&gt;cache;
        my $result;
        unless ( $result = $cache-&gt;get( $id ) ) {
            # ... calculate result ...
            $c-&gt;cache-&gt;set( $id, $result );
        }
    };</code></pre><h2>DESCRIPTION</h2>
<p>This plugin gives you access to a variety of systems for caching data. It allows you to use a very simple configuration API, while maintaining the possibility of flexibility when you need it later.</p>
<p>Among its features are support for multiple backends, segmentation based on component or controller, keyspace partitioning, and so more, in various subsidiary plugins.</p> <h2>METHODS</h2>
<dl> 
<dt>cache $profile_name</dt> 
 
<dt>cache %meta</dt> 
<dd>Return a curried object with metadata from $profile_name or as explicitly specified. <p>If a profile by the name $profile_name doesn't exist, but a backend object by that name does exist, the backend will be returned instead, since the interface for curried caches and backends is almost identical.</p> <p>This method can also be called without arguments, in which case is treated as though the %meta hash was empty.</p> <p>See &quot;METADATA&quot; for details.</p> </dd> 
<dt>curry_cache %meta</dt> 
<dd>Return a Catalyst::Plugin::Cache::Curried object, curried with %meta. <p>See &quot;METADATA&quot; for details.</p> </dd> 
<dt>cache_set $key, $value, %meta</dt> 
 
<dt>cache_get $key, %meta</dt> 
 
<dt>cache_remove $key, %meta</dt> 
 
<dt>cache_compute $key, $code, %meta</dt> 
<dd>These cache operations will call choose_cache_backend with %meta, and then call &quot;set&quot;, &quot;get&quot;, &quot;remove&quot;, or &quot;compute&quot; on the resulting backend object. <p>If the backend object does not support &quot;compute&quot; then we emulate it by calling cache_get, and if the returned value is undefined we call the passed code reference, stores the returned value with cache_set, and then returns the value. Inspired by CHI.</p> </dd> 
<dt>choose_cache_backend %meta</dt> 
<dd>Select a backend object. This should return undef if no specific backend was selected - its caller will handle getting &quot;default_cache_backend&quot; on its own. <p>This method is typically used by plugins.</p> </dd> 
<dt>get_cache_backend $name</dt> 
<dd>Get a backend object by name.</dd> 
<dt>default_cache_backend</dt> 
<dd>Return the default backend object.</dd> 
<dt>temporary_cache_backend</dt> 
<dd>When no default cache backend is configured this method might return a backend known to work well with the current Catalyst::Engine. This is a stub.</dd>
</dl> <h2>METADATA</h2> <h3>Introduction</h3>
<p>Whenever you set or retrieve a key you may specify additional metadata that will be used to select a specific backend.</p>
<p>This metadata is very freeform, and the only key that has any meaning by default is the &quot;backend&quot; key which can be used to explicitly choose a backend by name.</p>
<p>The &quot;choose_cache_backend&quot; method can be overridden in order to facilitate more intelligent backend selection. For example, Catalyst::Plugin::Cache::Choose::KeyRegexes overrides that method to select a backend based on key regexes.</p>
<p>Another example is a Catalyst::Plugin::Cache::ControllerNamespacing, which wraps backends in objects that perform key mangling, in order to keep caches namespaced per controller.</p>
<p>However, this is generally left as a hook for larger, more complex applications. Most configurations should make due XXXX</p>
<p>The simplest way to dynamically select a backend is based on the &quot;Cache Profiles&quot; configuration.</p> <h3>Meta Data Keys</h3>
<p>&quot;choose_cache_backend&quot; is called with some default keys.</p>
<dl> 
<dt>key</dt> 
<dd>Supplied by &quot;cache_get&quot;, &quot;cache_set&quot;, and &quot;cache_remove&quot;.</dd> 
<dt>value</dt> 
<dd>Supplied by &quot;cache_set&quot;.</dd> 
<dt>caller</dt> 
<dd>The package name of the innermost caller that doesn't match &quot;qr/Plugin::Cache/&quot;.</dd> 
<dt>caller_frame</dt> 
<dd>The entire &quot;caller($i)&quot; frame of &quot;caller&quot;.</dd> 
<dt>component</dt> 
<dd>The package name of the innermost caller who &quot;isa&quot; Catalyst::Component.</dd> 
<dt>component_frame</dt> 
<dd>This entire &quot;caller($i)&quot; frame of &quot;component&quot;.</dd> 
<dt>controller</dt> 
<dd>The package name of the innermost caller who &quot;isa&quot; Catalyst::Controller.</dd> 
<dt>controller_frame</dt> 
<dd>This entire &quot;caller($i)&quot; frame of &quot;controller&quot;.</dd>
</dl> <h3>Metadata Currying</h3>
<p>In order to avoid specifying %meta over and over again you may call &quot;cache&quot; or &quot;curry_cache&quot; with %meta once, and get back a <b>curried</b> <b>cache object</b>. This object responds to the methods &quot;get&quot;, &quot;set&quot;, and &quot;remove&quot;, by appending its captured metadata and delegating them to &quot;cache_get&quot;, &quot;cache_set&quot;, and &quot;cache_remove&quot;.</p>
<p>This is simpler than it sounds.</p>
<p>Here is an example using currying:</p>

<pre>    my $cache = $c-&gt;cache( %meta ); # cache is curried
    $cache-&gt;set( $key, $value );
    $cache-&gt;get( $key );
</pre>
<p>And here is an example without using currying:</p>

<pre>    $c-&gt;cache_set( $key, $value, %meta );
    $c-&gt;cache_get( $key, %meta );
</pre>
<p>See Catalyst::Plugin::Cache::Curried for details.</p> <h2>CONFIGURATION</h2>
<pre>    $c-&gt;config-&gt;{'Plugin::Cache'} = {
        ...
    };
</pre>
<p>All configuration parameters should be provided in a hash reference under the &quot;Plugin::Cache&quot; key in the &quot;config&quot; hash.</p> <h3>Backend Configuration</h3>
<p>Configuring backend objects is done by adding hash entries under the &quot;backends&quot; key in the main config.</p>
<p>A special case is that the hash key under the &quot;backend&quot; (singular) key of the main config is assumed to be the backend named &quot;default&quot;.</p>
<dl> 
<dt>class</dt> 
<dd>Instantiate a backend from a Cache compatible class. E.g.  <pre>    $c-&gt;config-&gt;{'Plugin::Cache'}{backends}{small_things} = {
        class    =&gt; &quot;Cache::Bounded&quot;,
        interval =&gt; 1000,
        size     =&gt; 10000,
    };
    
    $c-&gt;config-&gt;{'Plugin::Cache'}{backends}{large_things} = {
        class =&gt; &quot;Cache::Memcached&quot;,
        data  =&gt; '1.2.3.4:1234',
    };
    </pre> <p>The options in the hash are passed to the class's &quot;new&quot; method.</p> <p>The class will be &quot;required&quot; as necessary during setup time.</p> </dd> 
<dt>store</dt> 
<dd>Instantiate a backend using a store plugin, e.g.  <pre>    $c-&gt;config-&gt;{'Plugin::Cache'}{backend} = {
        store =&gt; &quot;FastMmap&quot;,
    };
    </pre> <p>Store plugins typically require less configuration because they are specialized for Catalyst applications. For example Catalyst::Plugin::Cache::Store::FastMmap will specify a default &quot;share_file&quot;, and additionally use a subclass of Cache::FastMmap that can also store non reference data.</p> <p>The store plugin must be loaded.</p> </dd>
</dl> <h3>Cache Profiles</h3>
<dl> 
<dt>profiles</dt> 
<dd>Supply your own predefined profiles for cache metadata, when using the &quot;cache&quot; method. <p>For example when you specify</p>  <pre>    $c-&gt;config-&gt;{'Plugin::Cache'}{profiles}{thumbnails} = {
        backend =&gt; &quot;large_things&quot;,
    };
    </pre> <p>And then get a cache object like this:</p>  <pre>    $c-&gt;cache(&quot;thumbnails&quot;);
    </pre> <p>It is the same as if you had done:</p>  <pre>    $c-&gt;cache( backend =&gt; &quot;large_things&quot; );
    </pre> </dd>
</dl> <h3>Miscellaneous Configuration</h3>
<dl> 
<dt>default_store</dt> 
<dd>When you do not specify a &quot;store&quot; parameter in the backend configuration this one will be used instead. This configuration parameter is not necessary if only one store plugin is loaded.</dd>
</dl> <h2>TERMINOLOGY</h2>
<dl> 
<dt>backend</dt> 
<dd>An object that responds to the methods detailed in Catalyst::Plugin::Cache::Backend (or more).</dd> 
<dt>store</dt> 
<dd>A plugin that provides backends of a certain type. This is a bit like a factory.</dd> 
<dt>cache</dt> 
<dd>Stored key/value pairs of data for easy re-access.</dd> 
<dt>metadata</dt> 
<dd>&quot;Extra&quot; information about the item being stored, which can be used to locate an appropriate backend.</dd> 
<dt>curried cache</dt> 
<dd> <pre>  my $cache = $c-&gt;cache(type =&gt; 'thumbnails');
  $cache-&gt;set('pic01', $thumbnaildata);
    </pre> <p>A cache which has been pre-configured with a particular set of namespacing data. In the example the cache returned could be one specifically tuned for storing thumbnails.</p> <p>An object that responds to &quot;get&quot;, &quot;set&quot;, and &quot;remove&quot;, and will automatically add metadata to calls to &quot;$c-&gt;cache_get&quot;, etc.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>Cache - the generic cache API on CPAN.</p>
<p>Catalyst::Plugin::Cache::Store - how to write a store plugin.</p>
<p>Catalyst::Plugin::Cache::Curried - the interface for curried caches.</p>
<p>Catalyst::Plugin::Cache::Choose::KeyRegexes - choose a backend based on regex matching on the keys. Can be used to partition the keyspace.</p>
<p>Catalyst::Plugin::Cache::ControllerNamespacing - wrap backend objects in a name mangler so that every controller gets its own keyspace.</p> <h2>AUTHOR</h2>
<p>Yuval Kogman, &quot;nothingmuch@woobling.org&quot;</p>
<p>Jos Boumans, &quot;kane@cpan.org&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) Yuval Kogman, 2006. All rights reserved.</p>
<p>This library is free software, you can redistribute it and/or modify it under the same terms as Perl itself, as well as under the terms of the MIT license.</p>
