---
title: "AnyEvent::Memcached(3)"
name: "anyevent-memcached"
section: "3"
letter: "a"
url: "/docs/linux/man/3-anyevent-memcached/"
description: "AnyEvent::Memcached – AnyEvent memcached client"
---

<p>AnyEvent::Memcached – AnyEvent memcached client</p> <h2>SYNOPSIS</h2>
<pre><code>    use AnyEvent::Memcached;
    my $memd = AnyEvent::Memcached-&gt;new(
        servers =&gt; [ "10.0.0.15:11211", "10.0.0.15:11212" ], # same as in Cache::Memcached
        debug   =&gt; 1,
        compress_threshold =&gt; 10000,
        namespace =&gt; 'my-namespace:',
        # May use another hashing algo:
        hasher  =&gt; 'AnyEvent::Memcached::Hash::WithNext',
        cv      =&gt; $cv, # AnyEvent-&gt;condvar: group callback
    );
    $memd-&gt;set_servers([ "10.0.0.15:11211", "10.0.0.15:11212" ]);
    # Basic methods are like in Cache::Memcached, but with additional cb =&gt; sub { ... };
    # first argument to cb is return value, second is the error(s)
    $memd-&gt;set( key =&gt; $value, cb =&gt; sub {
        shift or warn "Set failed: @_"
    } );
    # Single get
    $memd-&gt;get( 'key', cb =&gt; sub {
        my ($value,$err) = shift;
        $err and return warn "Get failed: @_";
        warn "Value for key is $value";
    } );
    # Multi-get
    $memd-&gt;get( [ 'key1', 'key2' ], cb =&gt; sub {
        my ($values,$err) = shift;
        $err and return warn "Get failed: @_";
        warn "Value for key1 is $values-&gt;{key1} and value for key2 is $values-&gt;{key2}"
    } );
    # Additionally there is rget (see memcachedb-1.2.1-beta)
    $memd-&gt;rget( 'fromkey', 'tokey', cb =&gt; sub {
        my ($values,$err) = shift;
        $err and warn "Get failed: @_";
        while (my ($key,$value) = each %$values) {
            # ...
        }
    } );
    # Rget with sorted response values
    $memd-&gt;rget( 'fromkey', 'tokey', rv =&gt; 'array' cb =&gt; sub {
        my ($values,$err) = shift;
        $err and warn "Get failed: @_";
        for (0 .. $#values/2) {
            my ($key,$value) = @$values[$_*2,$_*2+1];
        }
    } );</code></pre><h2>DESCRIPTION</h2>
<p>Asynchronous &quot;memcached/memcachedb&quot; client for AnyEvent framework</p> <h2>NOTICE</h2>
<p>There is a notices in Cache::Memcached::AnyEvent related to this module. They all has been fixed</p>
<dl> 
<dt>Prerequisites</dt> 
<dd>We no longer need Object::Event and Devel::Leak::Cb. At all, the dependency list is like in Cache::Memcached + AnyEvent</dd> 
<dt>Binary protocol</dt> 
<dd>It seems to me, that usage of binary protocol from pure perl gives very little advantage. So for now I don't implement it</dd> 
<dt>Unimplemented Methods</dt> 
<dd>There is a note, that get_multi is not implementeted. In fact, it was implemented by method &quot;get&quot;, but the documentation was wrong.</dd>
</dl>
<p>In general, this module follows the spirit of AnyEvent rather than correspondence to Cache::Memcached interface.</p> <h2>METHODS</h2> <h3>new %args</h3>
<p>Currently supported options:</p>
<dl> 
<dt>servers =item namespace =item debug =item cv =item compress_threshold =item compress_enable =item timeout =item hasher</dt> 
<dd>If set, will use instance of this class for hashing instead of default. For implementing your own hashing, see sources of AnyEvent::Memcached::Hash and AnyEvent::Memcached::Hash::With::Next</dd> 
<dt>noreply</dt> 
<dd>If true, additional connection will established for noreply commands.</dd> 
<dt>cas</dt> 
<dd>If true, will enable cas/gets commands (since they are not suppotred in memcachedb)</dd>
</dl> <h3>set_servers</h3>
<pre>    Setup server list
</pre> <h3>connect</h3>
<pre>    Establish connection to all servers and invoke event C&lt;connected&gt;, when ready
</pre> <h3>set( $key, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Unconditionally sets a key to a given value in the memcache.</p>
<p>$rc is</p>
<dl> 
<dt>'1'</dt> 
<dd>Successfully stored</dd> 
<dt>'0'</dt> 
<dd>Item was not stored</dd> 
<dt>undef</dt> 
<dd>Error happens, see $err</dd>
</dl> <h3>cas( $key, $cas, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<pre>    $memd-&gt;gets($key, cb =&gt; sub {
        my $value = shift;
        unless (@_) { # No errors
            my ($cas,$val) = @$value;
            # Change your value in $val
            $memd-&gt;cas( $key, $cas, $value, cb =&gt; sub {
                my $rc = shift;
                if ($rc) {
                    # stored
                } else {
                    # ...
                }
            });
        }
    })
</pre>
<p>$rc is the same, as for &quot;set&quot;</p>
<p>Store the $value on the server under the $key, but only if CAS value associated with this key is equal to $cas. See also &quot;gets&quot;</p> <h3>add( $key, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Like &quot;set&quot;, but only stores in memcache if the key doesn't already exist.</p> <h3>replace( $key, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Like &quot;set&quot;, but only stores in memcache if the key already exists. The opposite of add.</p> <h3>append( $key, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Append the $value to the current value on the server under the $key.</p>
<p><b>append</b> command first appeared in memcached 1.2.4.</p> <h3>prepend( $key, $value, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Prepend the $value to the current value on the server under the $key.</p>
<p><b>prepend</b> command first appeared in memcached 1.2.4.</p> <h3>get( $key, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Retrieve the value for a $key. $key should be a scalar</p> <h3>get( $keys : ARRAYREF, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $values_hash, $err ) )</h3>
<p>Retrieve the values for a $keys. Return a hash with keys/values</p> <h3>gets( $key, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Retrieve the value and its CAS for a $key. $key should be a scalar.</p>
<p>$rc is a reference to an array [$cas, $value], or nothing for non-existent key</p> <h3>gets( $keys : ARRAYREF, [cv =&gt; $cv], [ expire =&gt; $expire ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Retrieve the values and their CAS for a $keys.</p>
<p>$rc is a hash reference with $rc-&gt;{$key} is a reference to an array [$cas, $value]</p> <h3>delete( $key, [cv =&gt; $cv], [ noreply =&gt; 1 ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Delete $key and its value from the cache.</p>
<p>If &quot;noreply&quot; is true, cb doesn't required</p> <h3>del</h3>
<p>Alias for &quot;delete&quot;</p> <h3>remove</h3>
<p>Alias for &quot;delete&quot;</p> <h3>incr( $key, $increment, [cv =&gt; $cv], [ noreply =&gt; 1 ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Increment the value for the $key by $delta. Starting with memcached 1.3.3 $key should be set to a number or the command will fail. Note that the server doesn't check for overflow.</p>
<p>If &quot;noreply&quot; is true, cb doesn't required, and if passed, simply called with rc = 1</p>
<p>Similar to DBI, zero is returned as &quot;0E0&quot;, and evaluates to true in a boolean context.</p> <h3>decr( $key, $decrement, [cv =&gt; $cv], [ noreply =&gt; 1 ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Opposite to &quot;incr&quot;</p> <h3>rget( $from, $till, [ max =&gt; 100 ], [ '+left' =&gt; 1 ], [ '+right' =&gt; 1 ], [cv =&gt; $cv], [ rv =&gt; 'array' ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Memcachedb 1.2.1-beta implements rget method, that allows one to look through the whole storage</p>
<dl> 
<dt>$from</dt> 
<dd>the starting key</dd> 
<dt>$till</dt> 
<dd>finishing key</dd> 
<dt>+left</dt> 
<dd>If true, then starting key will be included in results. true by default</dd> 
<dt>+right</dt> 
<dd>If true, then finishing key will be included in results. true by default</dd> 
<dt>max</dt> 
<dd>Maximum number of results to fetch. 100 is the maximum and is the default</dd> 
<dt>rv</dt> 
<dd>If passed rv =&gt; 'array', then the return value will be arrayref with values in order, returned by memcachedb.</dd>
</dl> <h3>incadd ( $key, $increment, [cv =&gt; $cv], [ noreply =&gt; 1 ], cb =&gt; $cb-&gt;( $rc, $err ) )</h3>
<p>Increment key, and if it not exists, add it with initial value. If add fails, try again to incr or fail</p> <h3>destroy</h3>
<p>Shutdown object as much, as possible, incl cleaning of incapsulated objects</p> <h2>BUGS</h2>
<p>Feature requests are welcome</p>
<p>Bug reports are welcome</p> <h2>AUTHOR</h2>
<p>Mons Anderson, &quot;&lt;mons at cpan.org&gt;&quot;</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Mons Anderson, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
