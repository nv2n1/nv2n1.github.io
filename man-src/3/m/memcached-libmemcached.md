---
title: "Memcached::libmemcached(3)"
name: "memcached-libmemcached"
section: "3"
letter: "m"
url: "/docs/linux/man/3-memcached-libmemcached/"
description: "Memcached::libmemcached – Thin fast full interface to the libmemcached client API"
---

<p>Memcached::libmemcached – Thin fast full interface to the libmemcached client API</p> <h2>VERSION</h2>
<p>Version 1.001801 (with libmemcached-1.0.18 embedded)</p> <h2>SYNOPSIS</h2>
<pre><code>  use Memcached::libmemcached;
  $memc = memcached_create();
  memcached_server_add($memc, "localhost");
  memcached_set($memc, $key, $value);
  $value = memcached_get($memc, $key);</code></pre><h2>DESCRIPTION</h2>
<p>Memcached::libmemcached is a very thin, highly efficient, wrapper around the libmemcached library. It's implemented almost entirely in C.</p>
<p>It gives full access to the rich functionality offered by libmemcached. libmemcached is fast, light on memory usage, thread safe, and provide full access to server side methods.</p>

<pre> - Synchronous and Asynchronous support.
 - TCP and Unix Socket protocols.
 - A half dozen or so different hash algorithms.
 - Implementations of the new cas, replace, and append operators.
 - Man pages written up on entire API.
 - Implements both modulo and consistent hashing solutions.
</pre>
<p>(Memcached::libmemcached is fairly new and not all the functions in libmemcached have perl interfaces yet. It's usually trivial to add functions - just a few lines in libmemcached.xs, a few lines of documentation, and a few lines of testing. Volunteers welcome!)</p>
<p>The libmemcached library documentation (which is bundled with this module) serves as the primary reference for the functionality.</p>
<p>This documentation provides summary of the functions, along with any issues specific to this perl interface, and references to the documentation for the corresponding functions in the underlying library.</p>
<p>For more information on libmemcached, see &lt;http://docs.libmemcached.org&gt;</p> <h2>CONVENTIONS</h2> <h3>Terminology</h3>
<p>The term &quot;memcache&quot; is used to refer to the &quot;memcached_st&quot; structure at the heart of the libmemcached library. We'll use $memc to represent this structure in perl code. (The libmemcached library documentation uses &quot;ptr&quot;.)</p> <h3>Traditional and Object-Oriented</h3>
<p>There are two ways to use the functionality offered by this module:</p>
<p><b>*</b> You can import the functions you want to use and call them explicitly.</p>
<p><b>*</b> Or, you can use $memc as an object and call most of the functions as methods. You can do that for any function that takes a $memc (ptr) as its first argument, which is almost all of them.</p>
<p>Since the primary focus of this module is to be a thin wrapper around libmemcached, the bulk of this documentation describes the traditional functional interface.</p>
<p>The object-oriented interface is mainly targeted at modules wishing to subclass Memcached::libmemcached, such as Cache::Memcached::libmemcached. For more information see &quot;OBJECT-ORIENTED INTERFACE&quot;.</p> <h3>Function Names and Arguments</h3>
<p>The function names in the libmemcached library have exactly the same names in Memcached::libmemcached.</p>
<p>The function arguments are also the same as the libmemcached library and documentation, with two exceptions:</p>
<p><b>*</b> There are no <i>length</i> arguments. Wherever the libmemcached documentation shows a length argument (input or output) the corresponding argument doesn't exist in the Perl API because it's not needed.</p>
<p><b>*</b> Some arguments are optional.</p>
<p>Many libmemcached function arguments are <i>output values</i>: the argument is the address of the value that the function will modify. For these the perl function will modify the argument directly if it can. For example, in this call:</p>

<pre>    $value = memcached_get($memc, $key, $flags, $rc);
</pre>
<p>The $flags and $rc arguments are output values that are modified by the <b>memcached_get()</b> function.</p>
<p>See the &quot;Type Mapping&quot; section for the fine detail of how each argument type is handled.</p> <h3>Return Status</h3>
<p>Most of the functions return an integer status value. This is shown as &quot;memcached_return&quot; in the libmemcached documentation.</p>
<p>In the perl interface this value is <i>not</i> returned directly. Instead a simple boolean is returned: true for 'success', defined but false for some 'unsuccessful' conditions like 'not found', and undef for all other cases (i.e., errors).</p>
<p>All the functions documented below return this simple boolean value unless otherwise indicated.</p>
<p>The actual &quot;memcached_return&quot; integer value, and corresponding error message, for the last libmemcached function call can be accessed via the &quot;errstr&quot; method.</p> <h3>Unimplemented Functions</h3>
<p>Functions relating to managing lists of servers (memcached_server_push, and memcached_server_list) have not been implemented because they're not needed and likely to be deprecated by libmemcached.</p>
<p>Functions relating to iterating through results (memcached_result_*) have not been implemented yet. They're not a priority because similar functionality is available via the callbacks. See &quot;set_callback_coderefs&quot;.</p> <h2>EXPORTS</h2>
<p>All the public functions in libmemcached are available for import.</p>
<p>All the public constants and enums in libmemcached are also available for import.</p>
<p>Exporter tags are defined for each enum. This allows you to import groups of constants easily. For example, to enable consistent hashing you could use:</p>

<pre>  use Memcached::libmemcached qw(:memcached_behavior :memcached_server_distribution);
  memcached_behavior_set($memc, MEMCACHED_BEHAVIOR_DISTRIBUTION(), MEMCACHED_DISTRIBUTION_CONSISTENT());
</pre>
<p>The Exporter module allows patterns in the import list, so to import all the functions, for example, you can use:</p>

<pre>  use Memcached::libmemcached qw(/^memcached/);
</pre>
<p>Refer to Memcached::libmemcached::constants for a full list of the available constants and the tags they are grouped by. To see a list of all available functions and constants you can execute:</p>

<pre>  perl -MMemcached::libmemcached -le 'print $_ for @Memcached::libmemcached::EXPORT_OK'
</pre> <h2>FUNCTIONS</h2> <h3>Functions For Managing Memcaches</h3>
<p><i>memcached_create</i></p>

<pre>  my $memc = memcached_create();
</pre>
<p>Creates and returns a 'memcache' that represents the state of communication with a set of memcached servers. See Memcached::libmemcached::memcached_create.</p>
<p><i>memcached_clone</i></p>

<pre>  my $memc = memcached_clone(undef, undef);
</pre>
<p>XXX Not currently recommended for use. See Memcached::libmemcached::memcached_create.</p>
<p><i>memcached_free</i></p>

<pre>  memcached_free($memc);
</pre>
<p>Frees the memory associated with $memc. After calling it $memc can't be used. See Memcached::libmemcached::memcached_create.</p>
<p><i>memcached_server_count</i></p>

<pre>  $server_count= memcached_server_count($memc);
</pre>
<p>Returns a count of the number of servers associated with $memc. See Memcached::libmemcached::memcached_servers.</p>
<p><i>memcached_server_add</i></p>
<p><i>memcached_server_add_with_weight</i></p>

<pre>  memcached_server_add($memc, $hostname, $port);
  memcached_server_add_with_weight($memc, $hostname, $port, $weight);
</pre>
<p>Adds details of a single memcached server (accessed via TCP/IP) to $memc. See Memcached::libmemcached::memcached_servers. The default weight is 0.</p>
<p><i>memcached_server_add_unix_socket</i></p>
<p><i>memcached_server_add_unix_socket_with_weight</i></p>

<pre>  memcached_server_add_unix_socket($memc, $socket_path);
  memcached_server_add_unix_socket_with_weight($memc, $socket_path);
</pre>
<p>Adds details of a single memcached server (accessed via a UNIX domain socket) to $memc. See Memcached::libmemcached::memcached_servers. The default weight is 0.</p>
<p><i>memcached_behavior_set</i></p>

<pre>  memcached_behavior_set($memc, $option_key, $option_value);
</pre>
<p>Changes the value of a particular option. See Memcached::libmemcached::memcached_behavior.</p>
<p><i>memcached_behavior_get</i></p>

<pre>  memcached_behavior_get($memc, $option_key);
</pre>
<p>Get the value of a particular option. See Memcached::libmemcached::memcached_behavior.</p>
<p><i>memcached_callback_set</i></p>

<pre>  memcached_callback_set($memc, $flag, $value);
</pre>
<p>Set callback flag value.</p>
<p>The only flag currently supported is &quot;MEMCACHED_CALLBACK_PREFIX_KEY&quot;. The $value must be less than MEMCACHED_PREFIX_KEY_MAX_SIZE (eg 128) bytes. It also can't be empty &lt;https://bugs.launchpad.net/libmemcached/+bug/667878&gt;</p>
<p><i>memcached_callback_get</i></p>

<pre>  $value = memcached_callback_set($memc, $flag, $return_status);
</pre>
<p>Get callback flag value. Sets return status in $return_status. The only flag currently supported is &quot;MEMCACHED_CALLBACK_PREFIX_KEY&quot;. Returns undef on error.</p> <h3>Functions for Setting Values</h3>
<p>See Memcached::libmemcached::memcached_set.</p>
<p><i>memcached_set</i></p>

<pre>  memcached_set($memc, $key, $value);
  memcached_set($memc, $key, $value, $expiration, $flags);
</pre>
<p>Set $value as the value of $key. $expiration and $flags are both optional and default to 0.</p>
<p><i>memcached_add</i></p>

<pre>  memcached_add($memc, $key, $value);
  memcached_add($memc, $key, $value, $expiration, $flags);
</pre>
<p>Like &quot;memcached_set&quot; except that an error is returned if $key <i>is</i> already stored in the server.</p>
<p><i>memcached_replace</i></p>

<pre>  memcached_replace($memc, $key, $value);
  memcached_replace($memc, $key, $value, $expiration, $flags);
</pre>
<p>Like &quot;memcached_set&quot; except that an error is returned if $key <i>is not</i> already error is returned.</p>
<p><i>memcached_prepend</i></p>

<pre>  memcached_prepend($memc, $key, $value);
  memcached_prepend($memc, $key, $value, $expiration, $flags);
</pre>
<p>Prepend $value to the value of $key. $key must already exist. $expiration and $flags are both optional and default to 0.</p>
<p><i>memcached_append</i></p>

<pre>  memcached_append($memc, $key, $value);
  memcached_append($memc, $key, $value, $expiration, $flags);
</pre>
<p>Append $value to the value of $key. $key must already exist. $expiration and $flags are both optional and default to 0.</p>
<p><i>memcached_cas</i></p>

<pre>  memcached_cas($memc, $key, $value, $expiration, $flags, $cas)
</pre>
<p>Overwrites data in the server stored as $key as long as $cas still has the same value in the server.</p>
<p>Cas is still buggy in memached. Turning on support for it in libmemcached is optional. Please see <b>memcached_behavior_set()</b> for information on how to do this.</p>
<p>XXX and the <b>memcached_result_cas()</b> function isn't implemented yet so you can't get the $cas to use.</p> <h3>Functions for Fetching Values</h3>
<p>See Memcached::libmemcached::memcached_get.</p>
<p>The <b>memcached_fetch_result()</b> and</p>
<p><i>memcached_get</i></p>

<pre>  $value = memcached_get($memc, $key);
  $value = memcached_get($memc, $key, $flags, $rc);
</pre>
<p>Get and return the value of $key. Returns undef on error.</p>
<p>Also updates $flags to the value of the flags stored with $value, and updates $rc with the return code.</p>
<p><i>memcached_mget</i></p>

<pre>  memcached_mget($memc, \@keys);
  memcached_mget($memc, \%keys);
</pre>
<p>Triggers the asynchronous fetching of multiple keys at once. For multiple key operations it is always faster to use this function. You <i>must</i> then use <b>memcached_fetch()</b> or <b>memcached_fetch_result()</b> to retrieve any keys found. No error is given on keys that are not found.</p>
<p>Instead of this function, you'd normally use the &quot;mget_into_hashref&quot; method.</p>
<p><i>memcached_fetch</i></p>

<pre>  $value = memcached_fetch($memc, $key);
  $value = memcached_fetch($memc, $key, $flag, $rc);
</pre>
<p>Fetch the next $key and $value pair returned in response to a <b>memcached_mget()</b> call. Returns undef if there are no more values.</p>
<p>If $flag is given then it will be updated to whatever flags were stored with the value. If $rc is given then it will be updated to the return code.</p>
<p>This is similar to &quot;memcached_get&quot; except its fetching the results from the previous call to &quot;memcached_mget&quot; and $key is an output parameter instead of an input. Usually you'd just use the &quot;mget_into_hashref&quot; method instead.</p> <h3>Functions for Incrementing and Decrementing Values</h3>
<p>memcached servers have the ability to increment and decrement unsigned integer keys (overflow and underflow are not detected). This gives you the ability to use memcached to generate shared sequences of values.</p>
<p>See Memcached::libmemcached::memcached_auto.</p>
<p><i>memcached_increment</i></p>

<pre>  memcached_increment( $key, $offset, $new_value_out );
</pre>
<p>Increments the integer value associated with $key by $offset and returns the new value in $new_value_out.</p>
<p><i>memcached_decrement</i></p>

<pre>  memcached_decrement( $key, $offset, $new_value_out );
</pre>
<p>Decrements the integer value associated with $key by $offset and returns the new value in $new_value_out.</p>
<p><i>memcached_increment_with_initial</i></p>

<pre>  memcached_increment_with_initial( $key, $offset, $initial, $expiration, $new_value_out );
</pre>
<p>Increments the integer value associated with $key by $offset and returns the new value in $new_value_out.</p>
<p>If the object specified by key does not exist, one of two things may happen: If the expiration value is MEMCACHED_EXPIRATION_NOT_ADD, the operation will fail. For all other expiration values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The flags will be set to zero.</p>
<p><i>memcached_decrement_with_initial</i></p>

<pre>  memcached_decrement_with_initial( $key, $offset, $initial, $expiration, $new_value_out );
</pre>
<p>Decrements the integer value associated with $key by $offset and returns the new value in $new_value_out.</p>
<p>If the object specified by key does not exist, one of two things may happen: If the expiration value is MEMCACHED_EXPIRATION_NOT_ADD, the operation will fail. For all other expiration values, the operation will succeed by seeding the value for that key with a initial value to expire with the provided expiration time. The flags will be set to zero.</p>
<p><i>memcached_increment_by_key</i></p>
<p><i>memcached_decrement_by_key</i></p>
<p><i>memcached_increment_with_initial_by_key</i></p>
<p><i>memcached_decrement_with_initial_by_key</i></p>
<p>These are the master key equivalents of the above. They all take an extra initial $master_key parameter.</p> <h3>Functions for Deleting Values from memcached</h3>
<p>See Memcached::libmemcached::memcached_delete.</p>
<p><i>memcached_delete</i></p>

<pre>  memcached_delete($memc, $key);
  memcached_delete($memc, $key, $expiration);
</pre>
<p>Delete $key. If $expiration is greater than zero then the key is deleted by memcached after that many seconds.</p> <h3>Functions for Accessing Statistics from memcached</h3>
<p>Not yet implemented. See Memcached::libmemcached::memcached_stats.</p>
<p>See walk_stats.</p> <h3>Miscellaneous Functions</h3> <h3>memcached_lib_version</h3>
<pre>  $version = memcached_lib_version()
</pre>
<p>Returns a simple version string, like &quot;1.0.17&quot;, representing the libmemcached version (version of the client library, not server).</p> <h3>memcached_version</h3>
<pre>  $version = memcached_version($memc)
  ($version1, $version2, $version3) = memcached_version($memc)
</pre>
<p>Returns the <i>lowest</i> version of all the memcached servers.</p>
<p>In scalar context returns a simple version string, like &quot;1.2.3&quot;. In list context returns the individual version component numbers. Returns an empty list if there was an error.</p>
<p>Note that the return value differs from that of the underlying libmemcached library <b>memcached_version()</b> function.</p> <h3>memcached_verbosity</h3>
<pre>  memcached_verbosity($memc, $verbosity)
</pre>
<p>Modifies the &quot;verbosity&quot; of the memcached servers associated with $memc. See Memcached::libmemcached::memcached_verbosity.</p>
<p><i>memcached_flush</i></p>

<pre>  memcached_flush($memc, $expiration);
</pre>
<p>Wipe clean the contents of associated memcached servers. See Memcached::libmemcached::memcached_flush.</p> <h3>memcached_quit</h3>
<pre>  memcached_quit($memc)
</pre>
<p>Disconnect from all currently connected servers and reset libmemcached state associated with $memc. Not normally called explicitly. See Memcached::libmemcached::memcached_quit.</p>
<p><i>memcached_strerror</i></p>

<pre>  $string = memcached_strerror($memc, $return_code)
</pre>
<p><b>memcached_strerror()</b> takes a &quot;memcached_return&quot; value and returns a string describing the error. The string should be treated as read-only (it may be so in future versions). See also Memcached::libmemcached::memcached_strerror.</p>
<p>This function is rarely needed in the Perl interface because the return code is a <i>dualvar</i> that already contains the error string.</p> <h3>Grouping Keys On Servers</h3>
<p>Normally libmemcached hashes the $key value to select which memcached server to communicate with. If you have several keys relating to a single object then it's very likely that the corresponding values will be stored in different memcached servers.</p>
<p>It would be more efficient, in general, when setting and getting multiple related values, if it was possible to specify a different value to be hashed to select which memcached server to communicate with. With libmemcached, you can.</p>
<p>Most of the functions for setting and getting values have *_by_key variants for exactly this reason. These all have an extra $master_key parameter immediately after the $memc parameter. For example:</p>

<pre>    memcached_mget($memc, \%keys, \%dest);
    memcached_mget_by_key($memc, $maskey_key, \%keys, \%dest);
</pre>
<p>The *_by_key variants all work in exactly the same way as the corresponding plain function, except that libmemcached hashes $master_key instead of $key to which memcached server to communicate with.</p>
<p>If $master_key is undef then the functions behave the same as their non-by-key variants, i.e., $key is used for hashing.</p>
<p>By-key variants of &quot;Functions for Fetching Values&quot;:</p>
<p><i>memcached_get_by_key</i></p>
<p><i>memcached_mget_by_key</i></p>
<p>By-key variants of &quot;Functions for Setting Values&quot;:</p>
<p><i>memcached_set_by_key</i></p>
<p><i>memcached_replace_by_key</i></p>
<p><i>memcached_add_by_key</i></p>
<p><i>memcached_append_by_key</i></p>
<p><i>memcached_cas_by_key</i></p>
<p><i>memcached_prepend_by_key</i></p>
<p><i>memcached_delete_by_key</i></p> <h2>OBJECT-ORIENTED INTERFACE</h2> <h3>Methods</h3>
<p><i>new</i></p>

<pre>  $memc = $class-&gt;new; # same as memcached_create()
</pre>
<p><i>errstr</i></p>

<pre>  $errstr = $memc-&gt;errstr;
</pre>
<p>Returns the error message and code from the most recent call to any libmemcached function that returns a &quot;memcached_return&quot;, which most do.</p>
<p>The return value is a <i>dualvar</i>, like $!, which means it has separate numeric and string values. The numeric value is the memcached_return integer value, and the string value is the corresponding error message what <b>memcached_strerror()</b> would return.</p>
<p>As a special case, if the memcached_return is MEMCACHED_ERRNO, indicating a system call error, then the string returned by <b>strerror()</b> is appended.</p>
<p>This method is also currently callable as <b>memcached_errstr()</b> for compatibility with an earlier version, but that deprecated alias will start warning and then cease to exist in future versions.</p>
<p><i>mget_into_hashref</i></p>

<pre>  $memc-&gt;mget_into_hashref( \@keys, \%dest_hash); # keys from array
  $memc-&gt;mget_into_hashref( \%keys, \%dest_hash); # keys from hash
</pre>
<p>Combines <b>memcached_mget()</b> and a <b>memcached_fetch()</b> loop into a single highly efficient call.</p>
<p>Fetched values are stored in \%dest_hash, updating existing values or adding new ones as appropriate.</p>
<p>This method is also currently callable as <b>memcached_mget_into_hashref()</b> for compatibility with an earlier version, but that deprecated alias will start warning and then cease to exist in future versions.</p>
<p><i>get_multi</i></p>

<pre>  $hash_ref = $memc-&gt;get_multi( @keys );
</pre>
<p>Effectively the same as:</p>

<pre>  $memc-&gt;mget_into_hashref( \@keys, $hash_ref = { } )
</pre>
<p>So it's very similar to &quot;mget_into_hashref&quot; but less efficient for large numbers of keys (because the keys have to be pushed onto the argument stack) and less flexible (because you can't add/update elements into an existing hash).</p>
<p>This method is provided to optimize subclasses that want to provide a Cache::Memcached compatible API with maximum efficiency. Note, however, that &quot;get_multi&quot; does <i>not</i> support the Cache::Memcached feature where a key can be a reference to an array [ $master_key, $key ]. Use &quot;memcached_mget_by_key&quot; directly if you need that feature.</p>
<p><i>get</i></p>

<pre>  $value = $memc-&gt;get( $key );
</pre>
<p>Effectively the same as:</p>

<pre>  $value = memcached_get( $memc, $key );
</pre>
<p>The &quot;get&quot; method also supports the Cache::Memcached feature where $key can be a reference to an array [ $master_key, $key ]. In which case the call is effectively the same as:</p>

<pre>  $value = memcached_get_by_key( $memc, $key-&gt;[0], $key-&gt;[1] )
</pre>
<p><i>set_callback_coderefs</i></p>

<pre>  $memc-&gt;set_callback_coderefs(\&amp;set_callback, \&amp;get_callback);
</pre>
<p>This interface is <i>experimental</i> and <i>likely to change</i>. (It's also currently used by Cache::Memcached::libmemcached, so don't use it if you're using that module.)</p>
<p>Specify functions which will be executed when values are set and/or get using $memc.</p>
<p>When the callbacks are executed $_ is the value and the arguments are the key and flags value. Both $_ and the flags may be modified.</p>
<p>Currently the functions must return an empty list.</p>
<p>This method is also currently callable as <b>memcached_set_callback_coderefs()</b> for compatibility with an earlier version, but that deprecated alias will start warning and then cease to exist in future versions.</p>
<p><i>walk_stats</i></p>

<pre>  $memc-&gt;walk_stats( $stats_args, \&amp;my_stats_callback );
</pre>
<p>This interface is <i>experimental</i> and <i>likely to change</i>.</p>
<p>Calls the <b>memcached_stat_execute()</b> function to issue a &quot;STAT $stats_args&quot; command to the connected memcached servers. The $stats_args argument is usually an empty string.</p>
<p>The callback function is called for each return value from each server. The callback will be passed at least these parameters:</p>

<pre>  sub my_stats_callback {
    my ($key, $value, $hostport) = @_;
    # Do what you like with the above!
    return;
  }
</pre>
<p>Currently the callback <i>must</i> return an empty list.</p>
<p>Prior to version 0.4402 the callback was passed a fourth argument which was a copy of the $stats_args value. That is no longer the case. As a <i>temporary</i> aid to migration, the &quot;walk_stats&quot; method does &quot;local $_ = $stats_args&quot; and passes $_ as the forth argument. That will work so long as the code in the callback doesn't alter $_. If your callback code requires $stats_args you should change it to be a closure instead.</p> <h3>trace_level</h3>
<pre>    $memc-&gt;trace_level($trace_level);
    $trace_level = $memc-&gt;trace_level;
</pre>
<p>Sets the trace level (see &quot;Tracing Execution&quot;). Returns the previous trace level.</p>
<p><i>get_server_for_key</i></p>

<pre>  $memc-&gt;get_server_for_key( $key )
</pre>
<p>This method uses <i>memcached_server_by_key</i> to get information about which server should contain the specified $key.</p>
<p>It returns a string containing the hostname:port of the appropriate server, or undef on failure.</p> <h2>EXTRA INFORMATION</h2> <h3>Tracing Execution</h3>
<pre>    $memc-&gt;trace_level($trace_level);
</pre>
<p>If set &gt;= 1 then any non-success memcached_return value will be logged via <b>warn()</b>.</p>
<p>If set &gt;= 2 or more then some data types will list conversions of input and output values for function calls.</p>
<p>The &quot;PERL_LIBMEMCACHED_TRACE&quot; environment variable provides a default. The value is read when memcached_create is called.</p> <h3>Type Mapping</h3>
<p>For pointer arguments, undef is mapped to null on input and null is mapped to undef on output.</p>
<p>XXX expand with details from typemap file</p> <h3>Deprecated Functions</h3>
<p>The following functions are available but deprecated in this release. In the next release they'll generate warnings. In a future release they'll be removed.</p>
<p><i>memcached_errstr</i></p>
<p>Use &quot;errstr&quot; instead.</p>
<p><i>memcached_mget_into_hashref</i></p>
<p>Use &quot;mget_into_hashref&quot; instead.</p>
<p><i>memcached_set_callback_coderefs</i></p>
<p>Use &quot;set_callback_coderefs&quot; instead.</p> <h2>AUTHOR EMERITUS</h2>
<p>Tim Bunce, &quot;&lt;Tim.Bunce@pobox.com&gt;&quot; with help from Patrick Galbraith and Daisuke Maki.</p>
<p>&lt;http://www.tim.bunce.name&gt;</p> <h2>CURRENT MAINTAINER</h2>
<p>Matthew Horsfall (alh) &quot;&lt;wolfsage@gmail.com&gt;&quot;</p>
<p>Daisuke Maki &quot;&lt;daisuke@endeworks.jp&gt;&quot; with occasional bursts of input from Tim Bunce.</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Larry Wall for Perl, Brad Fitzpatrick for memcached, Brian Aker for libmemcached, and Patrick Galbraith and Daisuke Maki for helping with the implementation.</p> <h2>PORTABILITY</h2>
<p>See Slaven Rezic's excellent CPAN Testers Matrix at &lt;http://matrix.cpantesters.org/?dist=Memcached-libmemcached&gt;</p>
<p>Along with Dave Cantrell's excellent CPAN Dependency tracker at &lt;http://deps.cpantesters.org/?module=Memcached%3A%3Alibmemcached&amp;perl=any+version&amp;os=any+OS&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to the GitHub issue tracker at &lt;https://github.com/timbunce/Memcached-libmemcached/issues&gt;. We will be notified, and then you'll automatically be notified of progress on your bug as we make changes.</p> <h2>CONTRIBUTING</h2>
<p>The source is hosted at github: &lt;https://github.com/timbunce/Memcached-libmemcached&gt; Patches and volunteers always welcome.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2008 Tim Bunce, All Rights Reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
