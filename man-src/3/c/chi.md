---
title: "CHI(3)"
name: "chi"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi/"
description: "CHI – Unified cache handling interface"
---

<p>CHI – Unified cache handling interface</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    use CHI;
    # Choose a standard driver
    #
    my $cache = CHI-&gt;new( driver =&gt; 'Memory', global =&gt; 1 );
    my $cache = CHI-&gt;new( driver =&gt; 'RawMemory', global =&gt; 1 );
    my $cache = CHI-&gt;new( driver =&gt; 'File',
        root_dir =&gt; '/path/to/root'
    );
    my $cache = CHI-&gt;new( driver =&gt; 'FastMmap',
        root_dir   =&gt; '/path/to/root',
        cache_size =&gt; '1k'
    );
    my $cache = CHI-&gt;new( driver  =&gt; 'Memcached::libmemcached',
        servers =&gt; [ "10.0.0.15:11211", "10.0.0.15:11212" ],
        l1_cache =&gt; { driver =&gt; 'FastMmap', root_dir =&gt; '/path/to/root' }
    );
    my $cache = CHI-&gt;new( driver =&gt; 'DBI',
        dbh =&gt; $dbh
    );
    my $cache = CHI-&gt;new( driver =&gt; 'BerkeleyDB',
        root_dir =&gt; '/path/to/root'
    );
    # Create your own driver
    # 
    my $cache = CHI-&gt;new( driver =&gt; '+My::Special::Driver', ... );
    # Cache operations
    #
    my $customer = $cache-&gt;get($name);
    if ( !defined $customer ) {
        $customer = get_customer_from_db($name);
        $cache-&gt;set( $name, $customer, "10 minutes" );
    }
    my $customer2 = $cache-&gt;compute($name2, "10 minutes", sub {
        get_customer_from_db($name2)
    });
    $cache-&gt;remove($name);</code></pre><h2>DESCRIPTION</h2>
<p>CHI provides a unified caching API, designed to assist a developer in persisting data for a specified period of time.</p>
<p>The CHI interface is implemented by driver classes that support fetching, storing and clearing of data. Driver classes exist or will exist for the gamut of storage backends available to Perl, such as memory, plain files, memory mapped files, memcached, and DBI.</p>
<p>CHI is intended as an evolution of DeWitt Clinton's Cache::Cache package, adhering to the basic Cache API but adding new features and addressing limitations in the Cache::Cache implementation.</p> <h2>FEATURES</h2>
<ul> <li>Easy to create new drivers</li> <li>Uniform support for namespaces</li> <li>Automatic serialization of keys and values</li> <li>Multilevel caches</li> <li>Probabilistic expiration and busy locks, to reduce cache miss stampedes</li> <li>Optional logging and statistics collection of cache activity</li>
</ul> <h2>CONSTRUCTOR</h2>
<p>To create a new cache object, call &quot;CHI-&gt;new&quot;. It takes the common options listed below. <i>driver</i> is required; all others are optional.</p>
<p>Some drivers will take additional constructor options. For example, the File driver takes &quot;root_dir&quot; and &quot;depth&quot; options.</p>
<p>You can configure default options for each new cache object created - see &quot;SUBCLASSING AND CONFIGURING CHI&quot;.</p>
<p>Note that &quot;CHI-&gt;new&quot; returns an instance of a subclass of CHI::Driver, not &quot;CHI&quot;.</p>
<dl> 
<dt>compress_threshold [INT]</dt> 
<dd>A value in bytes. Automatically compress values larger than this before storing. Requires Compress::Zlib to be installed. Defaults to undef, meaning no automatic compression. Inspired by the parameter of the same name in Cache::Memcached.  <pre>    # Compress values larger than 1MB
    compress_threshold =&gt; 1024*1024
    </pre> </dd> 
<dt>driver [STRING]</dt> 
<dd>Required. The name of a cache driver, for example &quot;Memory&quot; or &quot;File&quot;. CHI will prefix the string with &quot;CHI::Driver::&quot;, unless it begins with '+'. e.g.  <pre>    driver =&gt; 'File';                   # uses CHI::Driver::File
    driver =&gt; '+My::CHI::Driver::File'  # uses My::CHI::Driver::File
    </pre> </dd> 
<dt>expires_in [DURATION], expires_at [INT], expires_variance [FLOAT]</dt> 
<dd>Provide default values for the corresponding &quot;set&quot; options.</dd> 
<dt>expires_on_backend [NUM]</dt> 
<dd>If set to 0 (the default), CHI alone is aware of the expiration time and does not pass it along to the backend driver. This allows you to use &quot;get_object&quot; to retrieve expired items. <p>If set to 1, pass expiration times to backend driver if the driver supports it -- for example, CHI::Driver::Memcached and CHI::Driver::CacheCache. This may allow the driver to better manage its space and evict items. Note that only simple expiration time will be passed along, e.g. not &quot;expires_variance&quot;.</p> <p>If set to a number greater than 1 (e.g. 1.25), the time until expiration will be multiplied by that number before being passed to the backend driver. This gives you a customizable window of opportunity to retrieve expired items.</p> </dd> 
<dt>key_digester [STRING|HASHREF|OBJECT]</dt> 
<dd>Digest algorithm to use on keys longer than &quot;max_key_length&quot; - e.g. &quot;MD5&quot;, &quot;SHA-1&quot;, or &quot;SHA-256&quot;. <p>Can be a Digest object, or a string or hashref which will passed to Digest-&gt;<b>new()</b>. You will need to ensure Digest is installed to use these options.</p> <p>Default is &quot;MD5&quot;.</p> </dd> 
<dt>key_serializer [STRING|HASHREF|OBJECT]</dt> 
<dd>An object to use for serializing keys that are references. See &quot;serializer&quot; above for the different ways this can be passed in. The default is to use the JSON backend in canonical mode (sorted hash keys).</dd> 
<dt>label [STRING]</dt> 
<dd>A label for the cache as a whole, independent of namespace - e.g. &quot;web-file-cache&quot;. Used when referring to the cache in logs, statistics, and error messages. By default, set to &quot;short_driver_name&quot;.</dd> 
<dt>l1_cache [HASHREF]</dt> 
<dd>Add an L1 cache as a subcache. See &quot;SUBCACHES&quot;.</dd> 
<dt>max_key_length [INT]</dt> 
<dd>Keys over this size will be digested. The default is driver-specific; CHI::Driver::File, for example, defaults this to 240 due to file system limits. For most drivers there is no maximum.</dd> 
<dt>mirror_cache [HASHREF]</dt> 
<dd>Add an mirror cache as a subcache. See &quot;SUBCACHES&quot;.</dd> 
<dt>namespace [STRING]</dt> 
<dd>Identifies a namespace that all cache entries for this object will be in. This allows easy separation of multiple, distinct caches without worrying about key collision. <p>Suggestions for easy namespace selection:</p> </dd>
</dl> <ul> <li>In a class, use the class name:  <pre>    my $cache = CHI-&gt;new(namespace =&gt; __PACKAGE__, ...);
    </pre> </li> <li>In a script, use the script's absolute path name:  <pre>    use Cwd qw(realpath);
    my $cache = CHI-&gt;new(namespace =&gt; realpath($0), ...);
    </pre> </li> <li>In a web template, use the template name. For example, in Mason, $m-&gt;cache will set the namespace to the current component path.</li>
</ul> <p>Defaults to 'Default' if not specified.</p> <dl> 
<dt>on_get_error [STRING|CODEREF]</dt> 
 
<dt>on_set_error [STRING|CODEREF]</dt> 
<dd>How to handle runtime errors occurring during cache gets and cache sets, which may or may not be considered fatal in your application. Options are:</dd>
</dl> <ul> <li>log (the default) - log an error, or ignore if no logger is set - see &quot;LOGGING&quot;</li> <li>ignore - do nothing</li> <li>warn - call <b>warn()</b> with an appropriate message</li> <li>die - call <b>die()</b> with an appropriate message</li> <li><i>coderef</i> - call this code reference with three arguments: an appropriate message, the key, and the original raw error message</li>
</ul> 
<dl> 
<dt>serializer [STRING|HASHREF|OBJECT]</dt> 
<dd>An object to use for serializing data before storing it in the cache, and deserializing data after retrieving it from the cache. Only references will be serialized; plain scalars will be placed in the cache as-is. <p>If this is a string, a Data::Serializer object will be created, with the string passed as the 'serializer' option and raw=1. Common options include 'Storable', 'Data::Dumper', and 'YAML'. If this is a hashref, Data::Serializer-&gt;new will be called with the hash. You will need to ensure Data::Serializer is installed to use these options.</p> <p>Otherwise, this must be a Data::Serializer object or another object that implements <i></i><b><i>serialize()</i></b><i></i> and <i></i><b><i>deserialize()</i></b><i></i>.</p> <p>e.g.</p>  <pre>    # Serialize using raw Data::Dumper
    my $cache = CHI-&gt;new(serializer =&gt; 'Data::Dumper');
    # Serialize using Data::Dumper, compressed and (per Data::Serializer defaults) hex-encoded
    my $cache = CHI-&gt;new(serializer =&gt; { serializer =&gt; 'Data::Dumper', compress =&gt; 1 });
    # Serialize using custom object
    my $cache = CHI-&gt;new(serializer =&gt; My::Custom::Serializer-&gt;new())
    </pre> <p>The default is to use raw Storable.</p> </dd> 
<dt>traits [LISTREF]</dt> 
<dd>List of one or more roles to apply to the &quot;CHI::Driver&quot; class that is constructed. The roles will automatically be prefixed with &quot;CHI::Driver::Role::&quot; unless preceded with a '+'. e.g.  <pre>    traits =&gt; ['StoresAccessedAt', '+My::CHI::Driver::Role']
    </pre> </dd>
</dl> <h2>INSTANCE METHODS</h2>
<p>The following methods can be called on any cache handle returned from CHI-&gt;<b>new()</b>. They are implemented in the CHI::Driver package.</p> <h3>Getting and setting</h3>
<dl> 
<dt>get( $key, [option =&gt; value, ...] )</dt> 
<dd>Returns the data associated with <i></i><i>$key</i><i></i>. If <i></i><i>$key</i><i></i> does not exist or has expired, returns undef. Expired items are not automatically removed and may be examined with &quot;get_object&quot; or &quot;get_expires_at&quot;. <p><i></i><i>$key</i><i></i> may be followed by one or more name/value parameters:</p> </dd>
</dl> <dl> 
<dt>expire_if [CODEREF]</dt> 
<dd>If <i></i><i>$key</i><i></i> exists and has not expired, call code reference with the CHI::CacheObject and CHI::Driver as the parameters. If code returns a true value, &quot;get&quot; returns undef as if the item were expired. For example, to treat the cache as expired if <i></i><i>$file</i><i></i> has changed since the value was computed:  <pre>    $cache-&gt;get('foo', expire_if =&gt; sub { $_[0]-&gt;created_at &lt; (stat($file))[9] });
    </pre> </dd> 
<dt>busy_lock [DURATION]</dt> 
<dd>If the value has expired, the get will still return undef, but the expiration time of the cache entry will be set to the current time plus the specified duration. This is used to prevent multiple processes from recomputing the same expensive value simultaneously. The problem with this technique is that it doubles the number of writes performed - see &quot;expires_variance&quot; for another technique.</dd> 
<dt>obj_ref [SCALARREF]</dt> 
<dd>If the item exists in cache (even if expired), place the CHI::CacheObject object in the provided SCALARREF.</dd>
</dl> 
<dl> 
<dt>set( $key, $data, [$expires_in | &quot;now&quot; | &quot;never&quot; | options] )</dt> 
<dd>Associates <i></i><i>$data</i><i></i> with <i></i><i>$key</i><i></i> in the cache, overwriting any existing entry. Returns <i></i><i>$data</i><i></i>. <p>The third argument to &quot;set&quot; is optional, and may be either a scalar or a hash reference. If it is a scalar, it may be the string &quot;now&quot;, the string &quot;never&quot;, or else a duration treated as an <i>expires_in</i> value described below. If it is a hash reference, it may contain one or more of the following options. Most of these options can be provided with defaults in the cache constructor.</p> </dd>
</dl> <dl> 
<dt>expires_in [DURATION]</dt> 
<dd>Amount of time from now until this data expires. <i>DURATION</i> may be an integer number of seconds or a duration expression.</dd> 
<dt>expires_at [INT]</dt> 
<dd>The epoch time at which the data expires.</dd> 
<dt>expires_variance [FLOAT]</dt> 
<dd>Controls the variable expiration feature, which allows items to expire a little earlier than the stated expiration time to help prevent cache miss stampedes. <p>Value is between 0.0 and 1.0, with 0.0 meaning that items expire exactly when specified (feature is disabled), and 1.0 meaning that items might expire anytime from now until the stated expiration time. The default is 0.0. A setting of 0.10 to 0.25 would introduce a small amount of variation without interfering too much with intended expiration times.</p> <p>The probability of expiration increases as a function of how far along we are in the potential expiration window, with the probability being near 0 at the beginning of the window and approaching 1 at the end.</p> <p>For example, in all of the following cases, an item might be considered expired any time between 15 and 20 minutes, with about a 20% chance at 16 minutes, a 40% chance at 17 minutes, and a 100% chance at 20 minutes.</p>  <pre>    my $cache = CHI-&gt;new ( ..., expires_variance =&gt; 0.25, ... );
    $cache-&gt;set($key, $value, '20 min');
    $cache-&gt;set($key, $value, { expires_at =&gt; time() + 20*60 });
    my $cache = CHI-&gt;new ( ... );
    $cache-&gt;set($key, $value, { expires_in =&gt; '20 min', expires_variance =&gt; 0.25 });
    </pre> <p>CHI will make a new probabilistic choice every time it needs to know whether an item has expired (i.e. it does not save the results of its determination), so you can get situations like this:</p>  <pre>    my $value = $cache-&gt;get($key);     # returns undef (indicating expired)
    my $value = $cache-&gt;get($key);     # returns valid value this time!
    if ($cache-&gt;is_valid($key))        # returns undef (indicating expired)
    if ($cache-&gt;is_valid($key))        # returns true this time!
    </pre> <p>Typical applications won't be affected by this, since the object is recomputed as soon as it is determined to be expired. But it's something to be aware of.</p> </dd>
</dl> 
<dl> 
<dt>compute( $key, $options, $code )</dt> 
<dd>Combines the &quot;get&quot; and &quot;set&quot; operations in a single call. Attempts to get <i></i><i>$key</i><i></i>; if successful, returns the value. Otherwise, calls <i></i><i>$code</i><i></i> and uses the return value as the new value for <i></i><i>$key</i><i></i>, which is then returned. Caller context (scalar or list) is respected. <p><i></i><i>$options</i><i></i> can be undef, a scalar, or a hash reference. If it is undef, it has no effect. If it is a scalar, it is treated as the &quot;expires_in&quot; duration and passed as the third argument to &quot;set&quot;. If it is a hash reference, it may contain name/value pairs for both &quot;get&quot; and &quot;set&quot;. e.g.</p>  <pre>    # No expiration
    my $value = $cache-&gt;compute($key, undef, sub {
        # compute and return value for $key here
    });
    # Expire in 5 minutes
    my $value = $cache-&gt;compute($key, '5min', sub {
        # compute and return value for $key here
    });
    # Expire in 5 minutes or when a particular condition occurs
    my $value = $cache-&gt;compute($key,
        { expires_in =&gt; '5min', expire_if =&gt; sub { ... } },
        sub {
           # compute and return value for $key here
    });
    # List context
    my @value = $cache-&gt;compute($key, '5min', sub {
        ...
        return @some_list;
    });
    </pre> <p>This method will eventually support the ability to recompute a value in the background just before it actually expires, so that users are not impacted by recompute time.</p> <p>Note: Prior to version 0.40, the last two arguments were in reverse order; both will be accepted for backward compatibility. We think the coderef looks better at the end.</p> </dd>
</dl> <h3>Removing and expiring</h3>
<dl> 
<dt>remove( $key )</dt> 
<dd>Remove the data associated with the <i></i><i>$key</i><i></i> from the cache.</dd> 
<dt>expire( $key )</dt> 
<dd>If <i></i><i>$key</i><i></i> exists, expire it by setting its expiration time into the past. Does not necessarily remove the data. Since this involves essentially setting the value again, &quot;remove&quot; may be more efficient for some drivers.</dd>
</dl> <h3>Inspecting keys</h3>
<dl> 
<dt>is_valid( $key )</dt> 
<dd>Returns a boolean indicating whether <i></i><i>$key</i><i></i> exists in the cache and has not expired. Note: Expiration may be determined probabilistically if &quot;expires_variance&quot; was used.</dd> 
<dt>exists_and_is_expired( $key )</dt> 
<dd>Returns a boolean indicating whether <i></i><i>$key</i><i></i> exists in the cache and has expired. Note: Expiration may be determined probabilistically if &quot;expires_variance&quot; was used.</dd> 
<dt>get_expires_at( $key )</dt> 
<dd>Returns the epoch time at which <i></i><i>$key</i><i></i> definitively expires. Returns undef if the key does not exist or it has no expiration time.</dd> 
<dt>get_object( $key )</dt> 
<dd>Returns a CHI::CacheObject object containing data about the entry associated with <i></i><i>$key</i><i></i>, or undef if no such key exists. The object will be returned even if the entry has expired, as long as it has not been removed.</dd>
</dl> <h3>Atomic operations (ALPHA)</h3>
<p>These methods combine both reading and writing of a cache entry in a single operation. The names and behaviors were adapted from memcached &lt;http://memcached.org/&gt;.</p>
<p>Some drivers (e.g. CHI::Driver::Memcached::libmemcached, CHI::Driver::DBI) may implement these as truly atomic operations, and will be documented thusly. The default implementations are not atomic: the get and set occur discretely and another process could potentially modify the cache in between them.</p>
<p>These operations are labeled ALPHA because we haven't yet figured out how they integrate with other CHI features, in particular &quot;SUBCACHES&quot;. APIs and behavior may change.</p>
<dl> 
<dt>add( $key, $data, [$expires_in | &quot;now&quot; | &quot;never&quot; | options] )</dt> 
<dd>Do a set, but only if <i></i><i>$key</i><i></i> is not valid in the cache.</dd> 
<dt>replace( $key, $data, [$expires_in | &quot;now&quot; | &quot;never&quot; | options] )</dt> 
<dd>Do a set, but only if <i></i><i>$key</i><i></i> is valid in the cache.</dd> 
<dt>append( $key, $new_data)</dt> 
<dd>Append <i></i><i>$new_data</i><i></i> to whatever value is currently associated with <i></i><i>$key</i><i></i>. Has no effect if <i></i><i>$key</i><i></i> does not exist in the cache. <p>Returns true if <i></i><i>$key</i><i></i> was in the cache, false otherwise.</p> <p>This is intended for simple string values only. For efficiency's sake, CHI won't attempt to check for, or handle, the case where data is serialized or compressed; the new data will simply be appended, and an error will most probably occur when you try to retrieve the value.</p> <p>Does not modify expiration or other metadata. If <i></i><i>$key</i><i></i> exists but is expired, it will remain expired.</p> <p>If you use a driver with the non-atomic (default) implementation, some appends may be lost due to race conditions.</p> </dd>
</dl> <h3>Namespace operations</h3>
<dl> 
<dt>clear( )</dt> 
<dd>Remove all entries from the namespace.</dd> 
<dt>get_keys( )</dt> 
<dd>Returns a list of keys in the namespace. This may or may not include expired keys, depending on the driver. <p>The keys may not look the same as they did when passed into &quot;set&quot;; they may have been serialized, utf8 encoded, and/or digested (see &quot;KEY AND VALUE TRANSFORMATIONS&quot;). However, they may still be passed back into &quot;get&quot;, &quot;set&quot;, etc. to access the same underlying objects. i.e. the following code is guaranteed to produce all key/value pairs from the cache:</p>  <pre>  map { ($_, $c-&gt;get($_)) } $c-&gt;get_keys()
    </pre> </dd> 
<dt>purge( )</dt> 
<dd>Remove all entries that have expired from the namespace associated with this cache instance. Warning: May be very inefficient, depending on the number of keys and the driver.</dd> 
<dt>get_namespaces( )</dt> 
<dd>Returns a list of namespaces associated with the cache. This may or may not include empty namespaces, depending on the driver.</dd>
</dl> <h3>Multiple key/value operations</h3>
<p>The methods in this section process multiple keys and/or values at once. By default these are implemented with the obvious map operations, but some cache drivers (e.g. Cache::Memcached) can override them with more efficient implementations.</p>
<dl> 
<dt>get_multi_arrayref( $keys )</dt> 
<dd>Get the keys in list reference <i></i><i>$keys</i><i></i>, and return a list reference of the same length with corresponding values or undefs.</dd> 
<dt>get_multi_hashref( $keys )</dt> 
<dd>Like &quot;get_multi_arrayref&quot;, but returns a hash reference with each key in <i></i><i>$keys</i><i></i> mapping to its corresponding value or undef. Will only work with scalar keys.</dd> 
<dt>set_multi( $key_values, $set_options )</dt> 
<dd>Set the multiple keys and values provided in hash reference <i></i><i>$key_values</i><i></i>. <i></i><i>$set_options</i><i></i> is a scalar or hash reference, used as the third argument to set. Will only work with scalar keys.</dd> 
<dt>remove_multi( $keys )</dt> 
<dd>Removes the keys in list reference <i></i><i>$keys</i><i></i>.</dd> 
<dt>dump_as_hash( )</dt> 
<dd>Returns a hash reference containing all the non-expired keys and values in the cache.</dd>
</dl> <h3>Property accessors</h3>
<dl> 
<dt>chi_root_class( )</dt> 
<dd>Returns the name of the root class under which this object was created, e.g. &quot;CHI&quot; or &quot;My::CHI&quot;. See &quot;SUBCLASSING AND CONFIGURING CHI&quot;.</dd> 
<dt>driver_class( )</dt> 
<dd>Returns the full name of the driver class. e.g.  <pre>    CHI-&gt;new(driver=&gt;'File')-&gt;driver_class
       =&gt; CHI::Driver::File
    CHI-&gt;new(driver=&gt;'+CHI::Driver::File')-&gt;driver_class
       =&gt; CHI::Driver::File
    CHI-&gt;new(driver=&gt;'+My::Driver::File')-&gt;driver_class
       =&gt; My::Driver::File
    </pre> <p>You should use this rather than &quot;ref()&quot;. Due to some subclassing tricks CHI employs, the actual class of the object is neither guaranteed nor likely to be the driver class.</p> </dd> 
<dt>short_driver_name( )</dt> 
<dd>Returns the name of the driver class, minus the CHI::Driver:: prefix, if any. e.g.  <pre>    CHI-&gt;new(driver=&gt;'File')-&gt;short_driver_name
       =&gt; File
    CHI-&gt;new(driver_class=&gt;'CHI::Driver::File')-&gt;short_driver_name
       =&gt; File
    CHI-&gt;new(driver_class=&gt;'My::Driver::File')-&gt;short_driver_name
       =&gt; My::Driver::File
    </pre> </dd> 
<dt>Standard read-write accessors</dt> 
<dd> <pre>    expires_in
    expires_at
    expires_variance
    label
    on_get_error
    on_set_error
    </pre> </dd> 
<dt>Standard read-only accessors</dt> 
<dd> <pre>    namespace
    serializer
    </pre> </dd>
</dl> <h3>Deprecated methods</h3>
<p>The following methods are deprecated and will be removed in a later version:</p>

<pre>    is_empty
</pre> <h2>DURATION EXPRESSIONS</h2>
<p>Duration expressions, which appear in the &quot;set&quot; command and various other parts of the API, are parsed by Time::Duration::Parse. A duration is either a plain number, which is treated like a number of seconds, or a number and a string representing time units where the string is one of:</p>

<pre>    s second seconds sec secs
    m minute minutes min mins
    h hr hour hours
    d day days
    w week weeks
    M month months
    y year years
</pre>
<p>e.g. the following are all valid duration expressions:</p>

<pre>    25
    3s
    5 seconds
    1 minute and ten seconds
    1 hour
</pre> <h2>KEY AND VALUE TRANSFORMATIONS</h2>
<p>CHI strives to accept arbitrary keys and values for caching regardless of the limitations of the underlying driver.</p> <h3>Key transformations</h3>
<ul> <li>Keys that are references are serialized - see &quot;key_serializer&quot;.</li> <li>Keys with wide (&gt;255) characters are utf8 encoded.</li> <li>Keys exceeding the maximum length for the underlying driver are digested - see &quot;max_key_length&quot; and &quot;key_digester&quot;.</li> <li>For some drivers (e.g. CHI::Driver::File), keys containing special characters or whitespace are escaped with URL-like escaping.</li>
</ul>
<p>Note: All transformations above with the exception of escaping are <i>one-way</i>, meaning that CHI does not attempt to undo them when returned from &quot;get_keys&quot;; and <i>idempotent</i>, meaning that applying them a second time has no effect. So when you call &quot;get_keys&quot;, the key you get may not be exactly what you passed in, but you'll be able to pass that key in to get the corresponding object.</p> <h3>Value transformations</h3>
<ul> <li>Values which are references are automatically serialized before storing, and deserialized after retrieving - see &quot;serializer&quot;.</li> <li>Values with their utf8 flag on are utf8 encoded before storing, and utf8 decoded after retrieving.</li>
</ul> <h2>SUBCACHES</h2>
<p>It is possible to a cache to have one or more <i>subcaches</i>. There are currently two types of subcaches: <i>L1</i> and <i>mirror</i>.</p> <h3>L1 cache</h3>
<p>An L1 (or &quot;level one&quot;) cache sits in front of the primary cache, usually to provide faster access for commonly accessed cache entries. For example, this places an in-process Memory cache in front of a Memcached cache:</p>

<pre>    my $cache = CHI-&gt;new(
        driver   =&gt; 'Memcached',
        servers  =&gt; [ &quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot; ],
        l1_cache =&gt; { driver =&gt; 'Memory', global =&gt; 1, max_size =&gt; 1024*1024 }
    );
</pre>
<p>On a &quot;get&quot;, the L1 cache is checked first - if a valid value exists, it is returned. Otherwise, the primary cache is checked - if a valid value exists, it is returned, and the value is placed in the L1 cache with the same expiration time. In this way, items fetched most frequently from the primary cache will tend to be in the L1 cache.</p>
<p>&quot;set&quot; operations are distributed to both the primary and L1 cache.</p>
<p>You can access the L1 cache with the &quot;l1_cache&quot; method. For example, this clears the L1 cache but leaves the primary cache intact:</p>

<pre>    $cache-&gt;l1_cache-&gt;clear();
</pre> <h3>Mirror cache</h3>
<p>A mirror cache is a write-only cache that, over time, mirrors the content of the primary cache. &quot;set&quot; operations are distributed to both the primary and mirror cache, but &quot;get&quot; operations go only to the primary cache.</p>
<p>Mirror caches are useful when you want to migrate from one cache to another. You can populate a mirror cache and switch over to it once it is sufficiently populated. For example, here we migrate from an old to a new cache directory:</p>

<pre>    my $cache = CHI-&gt;new(
        driver          =&gt; 'File',
        root_dir        =&gt; '/old/cache/root',
        mirror_cache =&gt; { driver =&gt; 'File', root_dir =&gt; '/new/cache/root' },
    );
</pre>
<p>We leave this running for a few hours (or as needed), then replace it with</p>

<pre>    my $cache = CHI-&gt;new(
        driver   =&gt; 'File',
        root_dir =&gt; '/new/cache/root'
    );
</pre>
<p>You can access the mirror cache with the &quot;mirror_cache&quot; method. For example, to see how many keys have made it over to the mirror cache:</p>

<pre>    my @keys = $cache-&gt;mirror_cache-&gt;get_keys();
</pre> <h3>Creating subcaches</h3>
<p>As illustrated above, you create subcaches by passing the &quot;l1_cache&quot; and/or &quot;mirror_cache&quot; option to the CHI constructor. These options, in turn, should contain a hash of options to create the subcache with.</p>
<p>The cache containing the subcache is called the <i>parent cache</i>.</p>
<p>The following options are automatically inherited by the subcache from the parent cache, and may not be overridden:</p>

<pre>    expires_at
    expires_in
    expires_variance
    serializer
</pre>
<p>(Reason: for efficiency, we want to create a single cache object and store it in both caches. The cache object contains expiration information and is dependent on the serializer. At some point we could conceivably add code that will use a single object or separate objects as necessary, and thus allow the above to be overridden.)</p>
<p>The following options are automatically inherited by the subcache from the parent cache, but may be overridden:</p>

<pre>    namespace
    on_get_error
    on_set_error
</pre>
<p>All other options are initialized in the subcache as normal, irrespective of their values in the parent.</p>
<p>It is not currently possible to pass an existing cache in as a subcache.</p> <h3>Common subcache behaviors</h3>
<p>These behaviors hold regardless of the type of subcache.</p>
<p>The following methods are distributed to both the primary cache and subcache:</p>

<pre>    clear
    expire
    purge
    remove
</pre>
<p>The following methods return information solely from the primary cache. However, you are free to call them explicitly on the subcache. (Trying to merge in subcache information automatically would require too much guessing about the caller's intent.)</p>

<pre>    get_keys
    get_namespaces
    get_object
    get_expires_at
    exists_and_is_expired
    is_valid
    dump_as_hash
</pre> <h3>Multiple subcaches</h3>
<p>It is valid for a cache to have one of each kind of subcache, e.g. an L1 cache and a mirror cache.</p>
<p>A cache cannot have more than one of each kind of subcache, but a subcache can have its own subcaches, and so on. e.g.</p>

<pre>    my $cache = CHI-&gt;new(
        driver   =&gt; 'Memcached',
        servers  =&gt; [ &quot;10.0.0.15:11211&quot;, &quot;10.0.0.15:11212&quot; ],
        l1_cache =&gt; {
            driver     =&gt; 'File',
            root_dir   =&gt; '/path/to/root',
            l1_cache   =&gt; { driver =&gt; 'RawMemory', global =&gt; 1 }
        }
    );
</pre> <h3>Methods for parent caches</h3>
<dl> 
<dt>has_subcaches( )</dt> 
<dd>Returns a boolean indicating whether this cache has subcaches.</dd> 
<dt>l1_cache( )</dt> 
<dd>Returns the L1 cache for this cache, if any. Can only be called if <i>has_subcaches</i> is true.</dd> 
<dt>mirror_cache( )</dt> 
<dd>Returns the mirror cache for this cache, if any. Can only be called if <i>has_subcaches</i> is true.</dd> 
<dt>subcaches( )</dt> 
<dd>Returns the subcaches for this cache, in arbitrary order. Can only be called if <i>has_subcaches</i> is true.</dd>
</dl> <h3>Methods for subcaches</h3>
<dl> 
<dt>is_subcache( )</dt> 
<dd>Returns a boolean indicating whether this is a subcache.</dd> 
<dt>subcache_type( )</dt> 
<dd>Returns the type of subcache as a string, e.g. 'l1_cache' or 'mirror_cache'. Can only be called if <i>is_subcache</i> is true.</dd> 
<dt>parent_cache( )</dt> 
<dd>Returns the parent cache (weakened to prevent circular reference). Can only be called if <i>is_subcache</i> is true.</dd>
</dl> <h3>Developing new kinds of subcaches</h3>
<p>At this time, subcache behavior is hardcoded into CHI::Driver, so there is no easy way to modify the behavior of existing subcache types or create new ones. We'd like to make this more flexible eventually.</p> <h2>SIZE AWARENESS</h2>
<p>If &quot;is_size_aware&quot; or &quot;max_size&quot; are passed to the constructor, the cache will be <i>size aware</i> - that is, it will keep track of its own size (in bytes) as items are added and removed. You can get a cache's size with &quot;get_size&quot;.</p>
<p>Size aware caches generally keep track of their size in a separate meta-key, and have to do an extra store whenever the size changes (e.g. on each set and remove).</p> <h3>Maximum size and discard policies</h3>
<p>If a cache's size rises above its &quot;max_size&quot;, items are discarded until the cache size is sufficiently below the max size. (See &quot;max_size_reduction_factor&quot; for how to fine-tune this.)</p>
<p>The order in which items are discarded is controlled with &quot;discard_policy&quot;. The default discard policy is 'arbitrary', which discards items in an arbitrary order. The available policies and default policy can differ with each driver, e.g. the CHI::Driver::Memory driver provides and defaults to an 'LRU' policy.</p> <h3>Appropriate drivers</h3>
<p>Size awareness was chiefly designed for, and works well with, the CHI::Driver::Memory driver: one often needs to enforce a maximum size on a memory cache, and the overhead of tracking size in memory is negligible. However, the capability may be useful with other drivers.</p>
<p>Some drivers - for example, CHI::Driver::FastMmap and CHI::Driver::Memcached - inherently keep track of their size and enforce a maximum size, and it makes no sense to turn on CHI's size awareness for these.</p>
<p>Also, for drivers that cannot atomically read and update a value - for example, CHI::Driver::File - there is a race condition in the updating of size that can cause the size to grow inaccurate over time.</p> <h2>SUBCLASSING AND CONFIGURING CHI</h2>
<p>You can subclass CHI for your own application and configure it in a variety of ways, e.g. predefining storage types and defaults for new cache objects. Your configuration will be independent of the main CHI class and other CHI subclasses.</p>
<p>Start with a trivial subclass:</p>

<pre>    package My::CHI;
    use base qw(CHI);
    1;
</pre>
<p>Then, just use your subclass in place of CHI:</p>

<pre>    my $cache = My::CHI-&gt;new( ... );
    print $cache-&gt;chi_root_class;
       ==&gt; 'My::CHI'
</pre>
<p>This obviously doesn't change any behavior by itself. Here's an example with actual config:</p>

<pre>    package My::CHI;
    use base qw(CHI);
    __PACKAGE__-&gt;config({
        storage   =&gt; {
            local_file =&gt; { driver =&gt; 'File', root_dir =&gt; '/my/root' },
            memcached  =&gt; {
                driver  =&gt; 'Memcached::libmemcached',
                servers =&gt; [ '10.0.0.15:11211', '10.0.0.15:11212' ]
            },
        },
        namespace =&gt; {
            'Foo' =&gt; { storage =&gt; 'local_file' },
            'Bar' =&gt; { storage =&gt; 'local_file', depth =&gt; 3 },
            'Baz' =&gt; { storage =&gt; 'memcached' },
        }
        defaults  =&gt; { storage =&gt; 'local_file' },
        memoize_cache_objects =&gt; 1,
    });
    1;
</pre>
<p>Each of these config keys is explained in the next section.</p> <h3>Configuration keys</h3>
<dl> 
<dt>storage</dt> 
<dd>A map of names to parameter hashrefs. This provides a way to encapsulate common sets of parameters that might be used in many caches. e.g. if you define  <pre>    storage =&gt; {
        local_file =&gt; { driver =&gt; 'File', root_dir =&gt; '/my/root' },
        ...
    }
    </pre> <p>then</p>  <pre>    my $cache = My::CHI-&gt;new
       (namespace =&gt; 'Foo', storage =&gt; 'local_file');
    </pre> <p>is equivalent to</p>  <pre>    my $cache = My::CHI-&gt;new
       (namespace =&gt; 'Foo', driver =&gt; 'File', root_dir =&gt; '/my/root');
    </pre> </dd> 
<dt>namespace</dt> 
<dd>A map of namespace names to parameter hashrefs. When you create a cache object with the specified namespace, the hashref of parameters will be applied as defaults. e.g. if you define  <pre>    namespace =&gt; {
        'Foo' =&gt; { driver =&gt; 'File', root_dir =&gt; '/my/root' },
        'Bar' =&gt; { storage =&gt; 'database' },
        ...
    }
    </pre> <p>then</p>  <pre>    my $cache1 = My::CHI-&gt;new
       (namespace =&gt; 'Foo');
    my $cache2 = My::CHI-&gt;new
       (namespace =&gt; 'Bar');
    </pre> <p>is equivalent to</p>  <pre>    my $cache1 = My::CHI-&gt;new
       (namespace =&gt; 'Foo', driver =&gt; 'File', root_dir =&gt; '/my/root');
    my $cache2 = My::CHI-&gt;new
       (namespace =&gt; 'Bar', storage =&gt; 'database');
    </pre> </dd> 
<dt>defaults</dt> 
<dd>A hash of parameters that will be used as core defaults for all cache objects created under this root class. e.g.  <pre>    defaults =&gt; {
        on_get_error =&gt; 'die',
        expires_variance =&gt; 0.2,
    }
    </pre> <p>These can be overridden by namespace defaults, storage settings, or &quot;new&quot; parameters.</p> </dd> 
<dt>memoize_cache_objects</dt> 
<dd>True or false, indicates whether &quot;My::CHI-&gt;new&quot; should memoize and return the same cache object if given the same parameters. This can speed things up if you create cache objects frequently. Will currently only work for 0- or 1- key parameter hashes. e.g.  <pre>    My::CHI-&gt;config({
        memoize_cache_objects =&gt; 1,
    });
    </pre> <p>then</p>  <pre>    # $cache1 and $cache2 will be the same object, regardless of what
    # namespace and storage defaults are associated with 'Foo'
    #
    my $cache1 = My::CHI-&gt;new(namespace =&gt; 'Foo');
    my $cache2 = My::CHI-&gt;new(namespace =&gt; 'Foo');
    # $cache3 and $cache4 will be different objects
    #
    my $cache3 = My::CHI-&gt;new
       (namespace =&gt; 'Bar', driver =&gt; 'File', root_dir =&gt; '/my/root');
    my $cache4 = My::CHI-&gt;new
       (namespace =&gt; 'Bar', driver =&gt; 'File', root_dir =&gt; '/my/root');
    </pre> <p>To clear the memoized cache objects, call</p>  <pre>    My::CHI-&gt;clear_memoized_cache_objects;
    </pre> </dd>
</dl> <h3>How defaults are combined</h3>
<p>Defaults are applied in the following order, from highest to lowest precedence:</p>
<ul> <li>Parameters passed in &quot;new&quot;</li> <li>Namespace defaults, if any</li> <li>Storage settings, if any</li> <li>Core defaults defined under 'defaults'</li>
</ul> <h3>Inheritance of config</h3>
<p>A subclass will automatically inherit the configuration of its parent if it does not call &quot;config&quot; itself (ala Class::Data::Inheritable).</p> <h3>Reading config from a file</h3>
<pre>    use YAML::XS qw(LoadFile);
    __PACKAGE__-&gt;config(LoadFile(&quot;/path/to/cache.yml&quot;));
</pre> <h2>AVAILABILITY OF DRIVERS</h2>
<p>The following drivers are currently available as part of this distribution:</p>
<ul> <li>CHI::Driver::Memory - In-process memory based cache</li> <li>CHI::Driver::RawMemory - In-process memory based cache that stores references directly instead of serializing/deep-copying</li> <li>CHI::Driver::File - File-based cache using one file per entry in a multi-level directory structure</li> <li>CHI::Driver::FastMmap - Shared memory interprocess cache via mmap'ed files</li> <li>CHI::Driver::Null - Dummy cache in which nothing is stored</li> <li>CHI::Driver::CacheCache - CHI wrapper for Cache::Cache</li>
</ul>
<p>The following drivers are currently available as separate CPAN distributions:</p>
<ul> <li>CHI::Driver::Memcached - Distributed memory-based cache (works with Cache::Memcached, Cache::Memcached::Fast, and Cache::Memcached::libmemcached)</li> <li>CHI::Driver::DBI - Cache in any DBI-supported database</li> <li>CHI::Driver::BerkeleyDB - Cache in BerkeleyDB files</li> <li>CHI::Driver::Redis - Cache in Redis &lt;http://redis.io/&gt;</li> <li>CHI::Driver::SharedMem - Cache in shared memory</li>
</ul>
<p>This list is likely incomplete. A complete set of drivers can be found on CPAN by searching for &quot;CHI::Driver&quot;.</p> <h2>PERFORMANCE COMPARISON OF DRIVERS</h2>
<p>See CHI::Benchmarks for a comparison of read/write times of both CHI and non-CHI cache implementations.</p>
<p>&quot;etc/bench/bench.pl&quot; in the &quot;CHI&quot; distribution contains a script to run these types of benchmarks on your own system.</p> <h2>DEVELOPING NEW DRIVERS</h2>
<p>See CHI::Driver::Development for information on developing new drivers.</p> <h2>LOGGING</h2>
<p>&quot;CHI&quot; uses Log::Any for logging events. For example, a debug log message is sent with category &quot;CHI::Driver&quot; for every cache get and set.</p>
<p>See Log::Any documentation for how to control where logs get sent, if anywhere.</p> <h2>STATS</h2>
<p>CHI can record statistics, such as number of hits, misses and sets, on a per-namespace basis and log the results to your Log::Any logger. You can then use utilities included with this distribution to read stats back from the logs and report a summary. See CHI::Stats for details.</p> <h2>RELATION TO OTHER MODULES</h2> <h3>Cache::Cache</h3>
<p>CHI is intended as an evolution of DeWitt Clinton's Cache::Cache package. It starts with the same basic API (which has proven durable over time) but addresses some implementation shortcomings that cannot be fixed in Cache::Cache due to backward compatibility concerns. In particular:</p>
<dl> 
<dt>Performance</dt> 
<dd>Some of Cache::Cache's subclasses (e.g. Cache::FileCache) have been justifiably criticized as inefficient. CHI has been designed from the ground up with performance in mind, both in terms of general overhead and in the built-in driver classes. Method calls are kept to a minimum, data is only serialized when necessary, and metadata such as expiration time is stored in packed binary format alongside the data.</dd> 
<dt>Ease of subclassing</dt> 
<dd>New Cache::Cache subclasses can be tedious to create, due to a lack of code refactoring, the use of non-OO package subroutines, and the separation of &quot;cache&quot; and &quot;backend&quot; classes. With CHI, the goal is to make the creation of new drivers as easy as possible, roughly the same as writing a TIE interface to your data store. Concerns like serialization and expiration options are handled by the driver base class so that individual drivers don't have to worry about them.</dd> 
<dt>Increased compatibility with cache implementations</dt> 
<dd>Probably because of the reasons above, Cache::Cache subclasses were never created for some of the most popular caches available on CPAN, e.g. Cache::FastMmap and Cache::Memcached. CHI's goal is to be able to support these and other caches with a minimum performance overhead and minimum of glue code required.</dd>
</dl> <h3>Cache</h3>
<p>The Cache distribution is another redesign and implementation of Cache, created by Chris Leishman in 2003. Like CHI, it improves performance and reduces the barrier to implementing new cache drivers. It breaks with the Cache::Cache interface in a few ways that I considered non-negotiable - for example, get/set do not serialize data, and namespaces are an optional feature that drivers may decide not to implement.</p> <h3>Cache::Memcached, Cache::FastMmap, etc.</h3>
<p>CPAN sports a variety of full-featured standalone cache modules representing particular backends. CHI does not reinvent these but simply wraps them with an appropriate driver. For example, CHI::Driver::Memcached and CHI::Driver::FastMmap are thin layers around Cache::Memcached and Cache::FastMmap.</p>
<p>Of course, because these modules already work on their own, there will be some overlap. Cache::FastMmap, for example, already has code to serialize data and handle expiration times. Here's how CHI resolves these overlaps.</p>
<dl> 
<dt>Serialization</dt> 
<dd>CHI handles its own serialization, passing a flat binary string to the underlying cache backend. The notable exception is CHI::Driver::RawMemory which does no serialization.</dd> 
<dt>Expiration</dt> 
<dd>CHI packs expiration times (as well as other metadata) inside the binary string passed to the underlying cache backend. The backend is unaware of these values; from its point of view the item has no expiration time. Among other things, this means that you can use CHI to examine expired items (e.g. with $cache-&gt;get_object) even if this is not supported natively by the backend. <p>At some point CHI will provide the option of explicitly notifying the backend of the expiration time as well. This might allow the backend to do better storage management, etc., but would prevent CHI from examining expired items.</p> </dd>
</dl>
<p>Naturally, using CHI's FastMmap or Memcached driver will never be as time or storage efficient as simply using Cache::FastMmap or Cache::Memcached. In terms of performance, we've attempted to make the overhead as small as possible, on the order of 5% per get or set (benchmarks coming soon). In terms of storage size, CHI adds about 16 bytes of metadata overhead to each item. How much this matters obviously depends on the typical size of items in your cache.</p> <h2>SUPPORT AND DOCUMENTATION</h2>
<p>Questions and feedback are welcome, and should be directed to the perl-cache mailing list:</p>

<pre>    http://groups.google.com/group/perl-cache-discuss
</pre>
<p>Bugs and feature requests will be tracked at RT:</p>

<pre>    http://rt.cpan.org/NoAuth/Bugs.html?Dist=CHI
    bug-chi@rt.cpan.org
</pre>
<p>The latest source code can be browsed and fetched at:</p>

<pre>    http://github.com/jonswar/perl-chi/tree/master
    git clone git://github.com/jonswar/perl-chi.git
</pre> <h2>ACKNOWLEDGMENTS</h2>
<p>Thanks to Dewitt Clinton for the original Cache::Cache, to Rob Mueller for the Perl cache benchmarks, and to Perrin Harkins for the discussions that got this going.</p>
<p>CHI was originally designed and developed for the Digital Media group of the Hearst Corporation, a diversified media company based in New York City. Many thanks to Hearst management for agreeing to this open source release.</p> <h2>SEE ALSO</h2>
<p>Cache::Cache</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
