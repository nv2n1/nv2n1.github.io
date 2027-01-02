---
title: "Cache::Memcached::Fast(3)"
name: "cache-memcached-fast"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cache-memcached-fast/"
description: "Cache::Memcached::Fast – Perl client for memcached, in C language"
---

<p>Cache::Memcached::Fast – Perl client for memcached, in C language</p> <h2>SYNOPSIS</h2>
<pre><code>    use Cache::Memcached::Fast;
  my $memd = Cache::Memcached::Fast-&gt;new({
      servers =&gt; [ { address =&gt; 'localhost:11211', weight =&gt; 2.5 },
                   '192.168.254.2:11211',
                   { address =&gt; '/path/to/unix.sock', noreply =&gt; 1 } ],
      namespace =&gt; 'my:',
      connect_timeout =&gt; 0.2,
      io_timeout =&gt; 0.5,
      close_on_error =&gt; 1,
      compress_threshold =&gt; 100_000,
      compress_ratio =&gt; 0.9,
      compress_methods =&gt; [ \&amp;IO::Compress::Gzip::gzip,
                            \&amp;IO::Uncompress::Gunzip::gunzip ],
      max_failures =&gt; 3,
      failure_timeout =&gt; 2,
      ketama_points =&gt; 150,
      nowait =&gt; 1,
      hash_namespace =&gt; 1,
      serialize_methods =&gt; [ \&amp;Storable::freeze, \&amp;Storable::thaw ],
      utf8 =&gt; 1,
      max_size =&gt; 512 * 1024,
  });
  # Get server versions.
  my $versions = $memd-&gt;server_versions;
  while (my ($server, $version) = each %$versions) {
      #...
  }
  # Store scalars.
  $memd-&gt;add('skey', 'text');
  $memd-&gt;add_multi(['skey2', 'text2'], ['skey3', 'text3', 10]);
  $memd-&gt;replace('skey', 'val');
  $memd-&gt;replace_multi(['skey2', 'val2'], ['skey3', 'val3']);
  $memd-&gt;set('nkey', 5);
  $memd-&gt;set_multi(['nkey2', 10], ['skey3', 'text', 5]);
  # Store arbitrary Perl data structures.
  my %hash = (a =&gt; 1, b =&gt; 2);
  my @list = (1, 2);
  $memd-&gt;set('hash', \%hash);
  $memd-&gt;set_multi(['scalar', 1], ['list', \@list]);
  # Add to strings.
  $memd-&gt;prepend('skey', 'This is a ');
  $memd-&gt;prepend_multi(['skey2', 'This is a '], ['skey3', 'prefix ']);
  $memd-&gt;append('skey', 'ue.');
  $memd-&gt;append_multi(['skey2', 'ue.'], ['skey3', ' suffix']);
  # Do arithmetic.
  $memd-&gt;incr('nkey', 10);
  print "OK\n" if $memd-&gt;decr('nkey', 3) == 12;
  my @counters = qw(c1 c2);
  $memd-&gt;set_multi(map { [$_, 0] } @counters, 'c3', 'c4');
  $memd-&gt;incr_multi(['c3', 2], @counters, ['c4', 10]);
  # Retrieve values.
  my $val = $memd-&gt;get('skey');
  print "OK\n" if $val eq 'This is a value.';
  my $href = $memd-&gt;get_multi('hash', 'nkey');
  print "OK\n" if $href-&gt;{hash}-&gt;{b} == 2 and $href-&gt;{nkey} == 12;
  # Do atomic test-and-set operations.
  my $cas_val = $memd-&gt;gets('nkey');
  $$cas_val[1] = 0 if $$cas_val[1] == 12;
  if ($memd-&gt;cas('nkey', @$cas_val)) {
      print "OK, value updated\n";
  } else {
      print "Update failed, probably another client"
          . " has updated the value\n";
  }
  # Delete some data.
  $memd-&gt;delete('skey');
  my @keys = qw(k1 k2 k3);
  $memd-&gt;delete_multi(@keys);
  # Wait for all commands that were executed in nowait mode.
  $memd-&gt;nowait_push;
  # Wipe out all cached data.
  $memd-&gt;flush_all;</code></pre><h2>DESCRIPTION</h2>
<p><b>Cache::Memcached::Fast</b> is a Perl client for <b>memcached</b>, a memory cache daemon (&lt;http://www.memcached.org&gt;). Module core is implemented in C and tries hard to minimize number of system calls and to avoid any key/value copying for speed. As a result, it has very low CPU consumption.</p>
<p>API is largely compatible with Cache::Memcached, original pure Perl client, most users of the original module may start using this module by installing it and adding <i>&quot;::Fast&quot;</i> to the old name in their scripts (see &quot;Compatibility with Cache::Memcached&quot; below for full details).</p> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd> <pre>  my $memd = Cache::Memcached::Fast-&gt;new($params);
    </pre> <p>Create new client object. <i>$params</i><i></i> is a reference to a hash with client parameters. Currently recognized keys are:</p> </dd>
</dl> <dl> 
<dt><i>servers</i></dt> 
<dd> <pre>  servers =&gt; [ { address =&gt; 'localhost:11211', weight =&gt; 2.5 },
               '192.168.254.2:11211',
               { address =&gt; '/path/to/unix.sock', noreply =&gt; 1 } ],
  (default: none)
    </pre> <p>The value is a reference to an array of server addresses. Each address is either a scalar, a hash reference, or an array reference (for compatibility with Cache::Memcached, deprecated). If hash reference, the keys are <i>address</i> (scalar), <i>weight</i> (positive rational number), and <i>noreply</i> (boolean flag). The server address is in the form <i>host:port</i> for network TCP connections, or <i>/path/to/unix.sock</i> for local Unix socket connections. When weight is not given, 1 is assumed. Client will distribute keys across servers proportionally to server weights.</p> <p>If you want to get key distribution compatible with Cache::Memcached, all server weights should be integer, and their sum should be less than 32768.</p> <p>When <i>noreply</i> is enabled, commands executed in a void context will instruct the server to not send the reply. Compare with &quot;nowait&quot; below. <b>memcached</b> server implements <i>noreply</i> starting with version 1.2.5. If you enable <i>noreply</i> for earlier server versions, things will go wrongly, and the client will eventually block. Use with care.</p> </dd> 
<dt><i>namespace</i></dt> 
<dd> <pre>  namespace =&gt; 'my::'
  (default: '')
    </pre> <p>The value is a scalar that will be prepended to all key names passed to the <b>memcached</b> server. By using different namespaces clients avoid interference with each other.</p> </dd> 
<dt><i>hash_namespace</i></dt> 
<dd> <pre>  hash_namespace =&gt; 1
  (default: disabled)
    </pre> <p>The value is a boolean which enables (true) or disables (false) the hashing of the namespace key prefix. By default for compatibility with <b>Cache::Memcached</b> namespace prefix is not hashed along with the key. Thus</p>  <pre>  namespace =&gt; 'prefix/',
  ...
  $memd-&gt;set('key', $val);
    </pre> <p>may use different <b>memcached</b> server than</p>  <pre>  namespace =&gt; '',
  ...
  $memd-&gt;set('prefix/key', $val);
    </pre> <p>because hash values of <i>'key'</i> and <i>'prefix/key'</i> may be different.</p> <p>However sometimes is it necessary to hash the namespace prefix, for instance for interoperability with other clients that do not have the notion of the namespace. When <i>hash_namespace</i> is enabled, both examples above will use the same server, the one that <i>'prefix/key'</i> is mapped to. Note that there's no performance penalty then, as namespace prefix is hashed only once. See &quot;namespace&quot;.</p> </dd> 
<dt><i>nowait</i></dt> 
<dd> <pre>  nowait =&gt; 1
  (default: disabled)
    </pre> <p>The value is a boolean which enables (true) or disables (false) <i>nowait</i> mode. If enabled, when you call a method that only returns its success status (like &quot;set&quot;), <b><i>in a void context</i></b><b></b>, it sends the request to the server and returns immediately, not waiting the reply. This avoids the round-trip latency at a cost of uncertain command outcome.</p> <p>Internally there is a counter of how many outstanding replies there should be, and on any command the client reads and discards any replies that have already arrived. When you later execute some method in a non-void context, all outstanding replies will be waited for, and then the reply for this command will be read and returned.</p> </dd> 
<dt><i>connect_timeout</i></dt> 
<dd> <pre>  connect_timeout =&gt; 0.7
  (default: 0.25 seconds)
    </pre> <p>The value is a non-negative rational number of seconds to wait for connection to establish. Applies only to network connections. Zero disables timeout, but keep in mind that operating systems have their own heuristic connect timeout.</p> <p>Note that network connect process consists of several steps: destination host address lookup, which may return several addresses in general case (especially for IPv6, see &lt;http://people.redhat.com/drepper/linux-rfc3484.html&gt; and &lt;http://people.redhat.com/drepper/userapi-ipv6.html&gt;), then the attempt to connect to one of those addresses. <i>connect_timeout</i> applies only to one such connect, i.e. to one <b><i>connect</i></b><i>(2)</i> call. Thus overall connect process may take longer than <i>connect_timeout</i> seconds, but this is unavoidable.</p> </dd> 
<dt><i>io_timeout</i> (or deprecated <i>select_timeout</i>)</dt> 
<dd> <pre>  io_timeout =&gt; 0.5
  (default: 1.0 seconds)
    </pre> <p>The value is a non-negative rational number of seconds to wait before giving up on communicating with the server(s). Zero disables timeout.</p> <p>Note that for commands that communicate with more than one server (like &quot;get_multi&quot;) the timeout applies per server set, not per each server. Thus it won't expire if one server is quick enough to communicate, even if others are silent. But if some servers are dead those alive will finish communication, and then dead servers would timeout.</p> </dd> 
<dt><i>close_on_error</i></dt> 
<dd> <pre>  close_on_error =&gt; 0
  (default: enabled)
    </pre> <p>The value is a boolean which enables (true) or disables (false) <i>close_on_error</i> mode. When enabled, any error response from the <b>memcached</b> server would make client close the connection. Note that such &quot;error response&quot; is different from &quot;negative response&quot;. The latter means the server processed the command and yield negative result. The former means the server failed to process the command for some reason. <i>close_on_error</i> is enabled by default for safety. Consider the following scenario:</p> </dd>
</dl> <dl> 
<dt>1 Client want to set some value, but mistakenly sends malformed command (this can't happen with current module of course ;)):</dt> 
<dd> <pre>  set key 10\r\n
  value_data\r\n
    </pre> </dd> 
<dt>2 Memcached server reads first line, 'set key 10', and can't parse it, because there's wrong number of tokens in it. So it sends</dt> 
<dd> <pre>  ERROR\r\n
    </pre> </dd> 
<dt>3 Then the server reads 'value_data' while it is in accept-command state! It can't parse it either (hopefully), and sends another</dt> 
<dd> <pre>  ERROR\r\n
    </pre> </dd>
</dl> <p>But the client expects one reply per command, so after sending the next command it will think that the second 'ERROR' is a reply for this new command. This means that all replies will shift, including replies for &quot;get&quot; commands! By closing the connection we eliminate such possibility.</p>
<p>When connection dies, or the client receives the reply that it can't understand, it closes the socket regardless the <i>close_on_error</i> setting.</p> <dl> 
<dt><i>compress_threshold</i></dt> 
<dd> <pre>  compress_threshold =&gt; 10_000
  (default: -1)
    </pre> <p>The value is an integer. When positive it denotes the threshold size in bytes: data with the size equal or larger than this should be compressed. See &quot;compress_ratio&quot; and &quot;compress_methods&quot; below.</p> <p>Negative value disables compression.</p> </dd> 
<dt><i>compress_ratio</i></dt> 
<dd> <pre>  compress_ratio =&gt; 0.9
  (default: 0.8)
    </pre> <p>The value is a fractional number between 0 and 1. When &quot;compress_threshold&quot; triggers the compression, compressed size should be less or equal to (original-size * <i>compress_ratio</i>). Otherwise the data will be stored uncompressed.</p> </dd> 
<dt><i>compress_methods</i></dt> 
<dd> <pre>  compress_methods =&gt; [ \&amp;IO::Compress::Gzip::gzip,
                        \&amp;IO::Uncompress::Gunzip::gunzip ]
  (default: [ sub { ${$_[1]} = Compress::Zlib::memGzip(${$_[0]}) },
              sub { ${$_[1]} = Compress::Zlib::memGunzip(${$_[0]}) } ]
   when Compress::Zlib is available)
    </pre> <p>The value is a reference to an array holding two code references for compression and decompression routines respectively.</p> <p>Compression routine is called when the size of the <i>$value</i><i></i> passed to &quot;set&quot; method family is greater than or equal to &quot;compress_threshold&quot; (also see &quot;compress_ratio&quot;). The fact that compression was performed is remembered along with the data, and decompression routine is called on data retrieval with &quot;get&quot; method family. The interface of these routines should be the same as for <b>IO::Compress</b> family (for instance see IO::Compress::Gzip::gzip and IO::Uncompress::Gunzip::gunzip). I.e. compression routine takes a reference to scalar value and a reference to scalar where compressed result will be stored. Decompression routine takes a reference to scalar with compressed data and a reference to scalar where uncompressed result will be stored. Both routines should return true on success, and false on error.</p> <p>By default we use Compress::Zlib because as of this writing it appears to be much faster than IO::Uncompress::Gunzip.</p> </dd> 
<dt><i>max_failures</i></dt> 
<dd> <pre>  max_failures =&gt; 3
  (default: 0)
    </pre> <p>The value is a non-negative integer. When positive, if there happened <i>max_failures</i> in <i>failure_timeout</i> seconds, the client does not try to connect to this particular server for another <i>failure_timeout</i> seconds. Value of zero disables this behaviour.</p> </dd> 
<dt><i>failure_timeout</i></dt> 
<dd> <pre>  failure_timeout =&gt; 30
  (default: 10 seconds)
    </pre> <p>The value is a positive integer number of seconds. See &quot;max_failures&quot;.</p> </dd> 
<dt><i>ketama_points</i></dt> 
<dd> <pre>  ketama_points =&gt; 150
  (default: 0)
    </pre> <p>The value is a non-negative integer. When positive, enables the <b>Ketama</b> consistent hashing algorithm (&lt;http://www.last.fm/user/RJ/journal/2007/04/10/392555/&gt;), and specifies the number of points the server with weight 1 will be mapped to. Thus each server will be mapped to <i>ketama_points</i> * <i>weight</i> points in continuum. Larger value will result in more uniform distribution. Note that the number of internal bucket structures, and hence memory consumption, will be proportional to sum of such products. But bucket structures themselves are small (two integers each), so you probably shouldn't worry.</p> <p>Zero value disables the Ketama algorithm. See also server weight in &quot;servers&quot; above.</p> </dd> 
<dt><i>serialize_methods</i></dt> 
<dd> <pre>  serialize_methods =&gt; [ \&amp;Storable::freeze, \&amp;Storable::thaw ],
  (default: [ \&amp;Storable::nfreeze, \&amp;Storable::thaw ])
    </pre> <p>The value is a reference to an array holding two code references for serialization and deserialization routines respectively.</p> <p>Serialization routine is called when the <i>$value</i><i></i> passed to &quot;set&quot; method family is a reference. The fact that serialization was performed is remembered along with the data, and deserialization routine is called on data retrieval with &quot;get&quot; method family. The interface of these routines should be the same as for Storable::nfreeze and Storable::thaw. I.e. serialization routine takes a reference and returns a scalar string; it should not fail. Deserialization routine takes scalar string and returns a reference; if deserialization fails (say, wrong data format) it should throw an exception (call <i>die</i>). The exception will be caught by the module and &quot;get&quot; will then pretend that the key hasn't been found.</p> </dd> 
<dt><i>utf8</i></dt> 
<dd> <pre>  utf8 =&gt; 1
  (default: disabled)
    </pre> <p>The value is a boolean which enables (true) or disables (false) the conversion of Perl character strings to octet sequences in UTF-8 encoding on store, and the reverse conversion on fetch (when the retrieved data is marked as being UTF-8 octet sequence). See perlunicode.</p> </dd> 
<dt><i>max_size</i></dt> 
<dd> <pre>  max_size =&gt; 512 * 1024
  (default: 1024 * 1024)
    </pre> <p>The value is a maximum size of an item to be stored in memcached. When trying to set a key to a value longer than <i>max_size</i> bytes (after serialization and compression) nothing is sent to the server, and <i>set</i> methods return <i>undef</i>.</p> <p>Note that the real maximum on the server is less than 1MB, and depends on key length among other things. So some values in the range <i>[1MB - N bytes, 1MB]</i>, where N is several hundreds, will still be sent to the server, and rejected there. You may set <i>max_size</i> to a smaller value to avoid this.</p> </dd> 
<dt><i>check_args</i></dt> 
<dd> <pre>  check_args =&gt; 'skip'
  (default: not 'skip')
    </pre> <p>The value is a string. Currently the only recognized string is <i>'skip'</i>.</p> <p>By default all constructor parameter names are checked to be recognized, and a warning is given for unknown parameter. This will catch spelling errors that otherwise might go unnoticed.</p> <p>When set to <i>'skip'</i>, the check will be bypassed. This may be desired when you share the same argument hash among different client versions, or among different clients.</p> </dd>
</dl>  <h2>METHODS</h2>
<dl> 
<dt>&quot;enable_compress&quot;</dt> 
<dd> <pre>  $memd-&gt;enable_compress($enable);
    </pre> <p>Enable compression when boolean <i>$enable</i><i></i> is true, disable when false.</p> <p>Note that you can enable compression only when you set &quot;compress_threshold&quot; to some positive value and &quot;compress_methods&quot; is set.</p> <p><i>Return:</i> none.</p> </dd> 
<dt>&quot;namespace&quot;</dt> 
<dd> <pre>  $memd-&gt;namespace;
  $memd-&gt;namespace($string);
    </pre> <p>Without the argument return the current namespace prefix. With the argument set the namespace prefix to <i>$string</i><i></i>, and return the old prefix.</p> <p><i>Return:</i> scalar, the namespace prefix that was in effect before the call.</p> </dd> 
<dt>&quot;set&quot;</dt> 
<dd> <pre>  $memd-&gt;set($key, $value);
  $memd-&gt;set($key, $value, $expiration_time);
    </pre> <p>Store the <i>$value</i><i></i> on the server under the <i></i><i>$key</i><i></i>. <i></i><i>$key</i><i></i> should be a scalar. <i></i><i>$value</i><i></i> should be defined and may be of any Perl data type. When it is a reference, the referenced Perl data structure will be transparently serialized by routines specified with &quot;serialize_methods&quot;, which see.</p> <p>Optional <i>$expiration_time</i><i></i> is a positive integer number of seconds after which the value will expire and wouldn't be accessible any longer.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;set_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;set_multi(
      [$key, $value],
      [$key, $value, $expiration_time],
      ...
  );
    </pre> <p>Like &quot;set&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$value</i><i></i> and optional <i></i><i>$expiration_time</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;set&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;cas&quot;</dt> 
<dd> <pre>  $memd-&gt;cas($key, $cas, $value);
  $memd-&gt;cas($key, $cas, $value, $expiration_time);
    </pre> <p>Store the <i>$value</i><i></i> on the server under the <i></i><i>$key</i><i></i>, but only if CAS (<i>Consistent Access Storage</i>) value associated with this key is equal to <i></i><i>$cas</i><i></i>. <i></i><i>$cas</i><i></i> is an opaque object returned with &quot;gets&quot; or &quot;gets_multi&quot; or &quot;gats&quot; or &quot;gats_multi&quot;.</p> <p>See &quot;set&quot; for <i>$key</i><i></i>, <i></i><i>$value</i><i></i>, <i></i><i>$expiration_time</i><i></i> parameters description.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error. Thus if the key exists on the server, false would mean that some other client has updated the value, and &quot;gets&quot;, &quot;gats&quot;, &quot;cas&quot; command sequence should be repeated.</p> <p><b>cas</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;cas_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;cas_multi(
      [$key, $cas, $value],
      [$key, $cas, $value, $expiration_time],
      ...
  );
    </pre> <p>Like &quot;cas&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$cas</i><i></i>, <i></i><i>$value</i><i></i> and optional <i></i><i>$expiration_time</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;cas&quot; to learn what the result value is.</p> <p><b>cas</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;add&quot;</dt> 
<dd> <pre>  $memd-&gt;add($key, $value);
  $memd-&gt;add($key, $value, $expiration_time);
    </pre> <p>Store the <i>$value</i><i></i> on the server under the <i></i><i>$key</i><i></i>, but only if the key <b>doesn't</b> exists on the server.</p> <p>See &quot;set&quot; for <i>$key</i><i></i>, <i></i><i>$value</i><i></i>, <i></i><i>$expiration_time</i><i></i> parameters description.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;add_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;add_multi(
      [$key, $value],
      [$key, $value, $expiration_time],
      ...
  );
    </pre> <p>Like &quot;add&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$value</i><i></i> and optional <i></i><i>$expiration_time</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;add&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;replace&quot;</dt> 
<dd> <pre> $memd-&gt;replace($key, $value);
 $memd-&gt;replace($key, $value, $expiration_time);
    </pre> <p>Store the <i>$value</i><i></i> on the server under the <i></i><i>$key</i><i></i>, but only if the key <b>does</b> exists on the server.</p> <p>See &quot;set&quot; for <i>$key</i><i></i>, <i></i><i>$value</i><i></i>, <i></i><i>$expiration_time</i><i></i> parameters description.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;replace_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;replace_multi(
      [$key, $value],
      [$key, $value, $expiration_time],
      ...
  );
    </pre> <p>Like &quot;replace&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$value</i><i></i> and optional <i></i><i>$expiration_time</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;replace&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;append&quot;</dt> 
<dd> <pre>  $memd-&gt;append($key, $value);
    </pre> <p><b>Append</b> the <i>$value</i><i></i> to the current value on the server under the <i></i><i>$key</i><i></i>.</p> <p><i>$key</i><i></i> and <i></i><i>$value</i><i></i> should be scalars, as well as current value on the server. &quot;append&quot; doesn't affect expiration time of the value.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> <p><b>append</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;append_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;append_multi(
      [$key, $value],
      ...
  );
    </pre> <p>Like &quot;append&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$value</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;append&quot; to learn what the result value is.</p> <p><b>append</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;prepend&quot;</dt> 
<dd> <pre>  $memd-&gt;prepend($key, $value);
    </pre> <p><b>Prepend</b> the <i>$value</i><i></i> to the current value on the server under the <i></i><i>$key</i><i></i>.</p> <p><i>$key</i><i></i> and <i></i><i>$value</i><i></i> should be scalars, as well as current value on the server. &quot;prepend&quot; doesn't affect expiration time of the value.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> <p><b>prepend</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;prepend_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;prepend_multi(
      [$key, $value],
      ...
  );
    </pre> <p>Like &quot;prepend&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i>, <i></i><i>$value</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;prepend&quot; to learn what the result value is.</p> <p><b>prepend</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;get&quot;</dt> 
<dd> <pre>  $memd-&gt;get($key);
    </pre> <p>Retrieve the value for a <i>$key</i><i></i>. <i></i><i>$key</i><i></i> should be a scalar.</p> <p><i>Return:</i> value associated with the <i>$key</i><i></i>, or nothing.</p> </dd> 
<dt>&quot;get_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;get_multi(@keys);
    </pre> <p>Retrieve several values associated with <i>@keys</i><i></i>. <i></i><i>@keys</i><i></i> should be an array of scalars.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$key}</i> holds corresponding value.</p> </dd> 
<dt>&quot;gets&quot;</dt> 
<dd> <pre>  $memd-&gt;gets($key);
    </pre> <p>Retrieve the value and its CAS for a <i>$key</i><i></i>. <i></i><i>$key</i><i></i> should be a scalar.</p> <p><i>Return:</i> reference to an array <i>[$cas, </i><i>$value</i><i>]</i>, or nothing. You may conveniently pass it back to &quot;cas&quot; with <i>@$res</i>:</p>  <pre>  my $cas_val = $memd-&gt;gets($key);
  # Update value.
  if (defined $cas_val) {
      $$cas_val[1] = 3;
      $memd-&gt;cas($key, @$cas_val);
  }
    </pre> <p><b>gets</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;gets_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;gets_multi(@keys);
    </pre> <p>Retrieve several values and their CASs associated with <i>@keys</i><i></i>. <i></i><i>@keys</i><i></i> should be an array of scalars.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$key}</i> holds a reference to an array <i>[$cas, </i><i>$value</i><i>]</i>. Compare with &quot;gets&quot;.</p> <p><b>gets</b> command first appeared in <b>memcached</b> 1.2.4.</p> </dd> 
<dt>&quot;incr&quot;</dt> 
<dd> <pre>  $memd-&gt;incr($key);
  $memd-&gt;incr($key, $increment);
    </pre> <p>Increment the value for the <i>$key</i><i></i>. Starting with <b>memcached</b> 1.3.3 <i></i><i>$key</i><i></i> should be set to a number or the command will fail. An optional <i></i><i>$increment</i><i></i> should be a positive integer, when not given 1 is assumed. Note that the server doesn't check for overflow.</p> <p><i>Return:</i> unsigned integer, new value for the <i>$key</i><i></i>, or false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;incr_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;incr_multi(
      @keys,
      [$key],
      [$key, $increment],
      ...
  );
    </pre> <p>Like &quot;incr&quot;, but operates on more than one key. Takes the list of keys and references to arrays each holding <i>$key</i><i></i> and optional <i></i><i>$increment</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;incr&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;decr&quot;</dt> 
<dd> <pre>  $memd-&gt;decr($key);
  $memd-&gt;decr($key, $decrement);
    </pre> <p>Decrement the value for the <i>$key</i><i></i>. Starting with <b>memcached</b> 1.3.3 <i></i><i>$key</i><i></i> should be set to a number or the command will fail. An optional <i></i><i>$decrement</i><i></i> should be a positive integer, when not given 1 is assumed. Note that the server <i>does</i> check for underflow, attempt to decrement the value below zero would set the value to zero. Similar to DBI, zero is returned as <i>&quot;0E0&quot;</i>, and evaluates to true in a boolean context.</p> <p><i>Return:</i> unsigned integer, new value for the <i>$key</i><i></i>, or false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;decr_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;decr_multi(
      @keys,
      [$key],
      [$key, $decrement],
      ...
  );
    </pre> <p>Like &quot;decr&quot;, but operates on more than one key. Takes the list of keys and references to arrays each holding <i>$key</i><i></i> and optional <i></i><i>$decrement</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;decr&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;delete&quot;</dt> 
<dd> <pre>  $memd-&gt;delete($key);
    </pre> <p>Delete <i>$key</i><i></i> and its value from the cache.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;remove&quot; (<b>deprecated</b>)</dt> 
<dd>Alias for &quot;delete&quot;, for compatibility with <b>Cache::Memcached</b>.</dd> 
<dt>&quot;delete_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;delete_multi(@keys);
    </pre> <p>Like &quot;delete&quot;, but operates on more than one key. Takes the list of keys.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;delete&quot; to learn what the result value is.</p> </dd> 
<dt>&quot;touch&quot;</dt> 
<dd> <pre>  $memd-&gt;touch($key, $expiration_time);
    </pre> <p>Update the expiration time of <i>$key</i><i></i> without fetching it.</p> <p>Optional <i>$expiration_time</i><i></i> is a positive integer number of seconds after which the value will expire and wouldn't be accessible any longer.</p> <p><i>Return:</i> boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> <p><b>touch</b> command first appeared in <b>memcached</b> 1.4.8.</p> </dd> 
<dt>&quot;touch_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;touch_multi(
      [$key],
      [$key, $expiration_time],
      ...
  );
    </pre> <p>Like &quot;touch&quot;, but operates on more than one key. Takes the list of references to arrays each holding <i>$key</i><i></i> and optional <i></i><i>$expiration_time</i><i></i>.</p> <p>Note that multi commands are not all-or-nothing, some operations may succeed, while others may fail.</p> <p><i>Return:</i> in list context returns the list of results, each <i>$list</i><i>[$index]</i> is the result value corresponding to the argument at position <i></i><i>$index</i><i></i>. In scalar context, hash reference is returned, where <i></i><i>$href</i><i>-&gt;{$key}</i> holds the result value. See &quot;touch&quot; to learn what the result value is.</p> <p><b>touch</b> command first appeared in <b>memcached</b> 1.4.8.</p> </dd> 
<dt>&quot;gat&quot;</dt> 
<dd> <pre>  $memd-&gt;gat($expiration_time, $key);
    </pre> <p>Update the expiration time and retrieve the value for a <i>$key</i><i></i>.</p> <p><i>$key</i><i></i> should be a scalar. <i></i><i>$expiration_time</i><i></i> is a positive integer number of seconds after which the value will expire and wouldn't be accessible any longer.</p> <p><i>Return:</i> value associated with the <i>$key</i><i></i>, or nothing.</p> <p><b>gat</b> command first appeared in <b>memcached</b> 1.5.3.</p> </dd> 
<dt>&quot;gat_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;gat_multi($expiration_time, @keys);
    </pre> <p>Update the expiration time of the <i>@keys</i><i></i> and get the associated values. <i></i><i>@keys</i><i></i> should be an array of scalars.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$key}</i> holds corresponding value.</p> <p><b>gat</b> command first appeared in <b>memcached</b> 1.5.3.</p> </dd> 
<dt>&quot;gats&quot;</dt> 
<dd> <pre>  $memd-&gt;gats($expiration_time, $key);
    </pre> <p>Update the expiration time and Retrieve the value and its CAS for a <i>$key</i><i></i>.</p> <p><i>Return:</i> reference to an array <i>[$cas, </i><i>$value</i><i>]</i>, or nothing. You may conveniently pass it back to &quot;cas&quot; with <i>@$res</i>:</p>  <pre>  my $cas_val = $memd-&gt;gats($expiration_time, $key);
  # Update value.
  if (defined $cas_val) {
      $$cas_val[1] = 3;
      $memd-&gt;cas($key, @$cas_val);
  }
    </pre> <p><b>gat</b> command first appeared in <b>memcached</b> 1.5.3.</p> </dd> 
<dt>&quot;gats_multi&quot;</dt> 
<dd> <pre>  $memd-&gt;gats_multi($expiration_time, @keys);
    </pre> <p>Update the expiration time and retrieve several values and their CASs associated with <i>@keys</i><i></i>. <i></i><i>@keys</i><i></i> should be an array of scalars.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$key}</i> holds a reference to an array <i>[$cas, </i><i>$value</i><i>]</i>. Compare with &quot;gats&quot;.</p> <p><b>gat</b> command first appeared in <b>memcached</b> 1.5.3.</p> </dd> 
<dt>&quot;flush_all&quot;</dt> 
<dd> <pre>  $memd-&gt;flush_all;
  $memd-&gt;flush_all($delay);
    </pre> <p>Flush all caches the client knows about. This command invalidates all items in the caches, none of them will be returned on subsequent retrieval command. <i>$delay</i><i></i> is an optional non-negative integer number of seconds to delay the operation. The delay will be distributed across the servers. For instance, when you have three servers, and call flush_all(30), the servers would get 30, 15, 0 seconds delays respectively. When omitted, zero is assumed, i.e. flush immediately.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$server}</i> holds corresponding result value. <i></i><i>$server</i><i></i> is either <i>host:port</i> or <i>/path/to/unix.sock</i>, as described in &quot;servers&quot;. Result value is a boolean, true for positive server reply, false for negative server reply, or <i>undef</i> in case of some error.</p> </dd> 
<dt>&quot;nowait_push&quot;</dt> 
<dd> <pre>  $memd-&gt;nowait_push;
    </pre> <p>Push all pending requests to the server(s), and wait for all replies. When &quot;nowait&quot; mode is enabled, the requests issued in a void context may not reach the server(s) immediately (because the reply is not waited for). Instead they may stay in the send queue on the local host, or in the receive queue on the remote host(s), for quite a long time. This method ensures that they are delivered to the server(s), processed there, and the replies have arrived (or some error has happened that caused some connection(s) to be closed).</p> <p>Destructor will call this method to ensure that all requests are processed before the connection is closed.</p> <p><i>Return:</i> nothing.</p> </dd> 
<dt>&quot;server_versions&quot;</dt> 
<dd> <pre>  $memd-&gt;server_versions;
    </pre> <p>Get server versions.</p> <p><i>Return:</i> reference to hash, where <i>$href</i><i>-&gt;{$server}</i> holds corresponding server version. <i></i><i>$server</i><i></i> is either <i>host:port</i> or <i>/path/to/unix.sock</i>, as described in &quot;servers&quot;.</p> </dd> 
<dt>&quot;disconnect_all&quot;</dt> 
<dd> <pre>  $memd-&gt;disconnect_all;
    </pre> <p>Closes all open sockets to memcached servers. Must be called after &quot;fork&quot; in perlfunc if the parent process has open sockets to memcacheds (as the child process inherits the socket and thus two processes end up using the same socket which leads to protocol errors.)</p> <p><i>Return:</i> nothing.</p> </dd>
</dl> <h2>Compatibility with Cache::Memcached</h2>
<p>This module is designed to be a drop in replacement for Cache::Memcached. Where constructor parameters are the same as in Cache::Memcached, the default values are also the same, and new parameters are disabled by default (the exception is &quot;close_on_error&quot;, which is absent in Cache::Memcached and enabled by default in this module, and &quot;check_args&quot;, which see). Internally Cache::Memcached::Fast uses the same hash function as Cache::Memcached, and thus should distribute the keys across several servers the same way. So both modules may be used interchangeably. Most users of the original module should be able to use this module after replacing <i>&quot;Cache::Memcached&quot;</i> with <i>&quot;Cache::Memcached::Fast&quot;</i>, without further code modifications. However, as of this release, the following features of Cache::Memcached are not supported by Cache::Memcached::Fast (and some of them will never be):</p> <h3>Constructor parameters</h3>
<dl> 
<dt><i>no_rehash</i></dt> 
<dd>Current implementation never rehashes keys, instead &quot;max_failures&quot; and &quot;failure_timeout&quot; are used. <p>If the client would rehash the keys, a consistency problem would arise: when the failure occurs the client can't tell whether the server is down, or there's a (transient) network failure. While some clients might fail to reach a particular server, others may still reach it, so some clients will start rehashing, while others will not, and they will no longer agree which key goes where.</p> </dd> 
<dt><i>readonly</i></dt> 
<dd>Not supported. Easy to add. However I'm not sure about the demand for it, and it will slow down things a bit (because from design point of view it's better to add it on Perl side rather than on XS side).</dd> 
<dt><i>debug</i></dt> 
<dd>Not supported. Since the implementation is different, there can't be any compatibility on <i>debug</i> level.</dd>
</dl> <h3>Methods</h3>
<dl> 
<dt>Passing keys</dt> 
<dd>Every key should be a scalar. The syntax when key is a reference to an array <i>[$precomputed_hash, </i><i>$key</i><i>]</i> is not supported.</dd> 
<dt>&quot;set_servers&quot;</dt> 
<dd>Not supported. Server set should not change after client object construction.</dd> 
<dt>&quot;set_debug&quot;</dt> 
<dd>Not supported. See &quot;debug&quot;.</dd> 
<dt>&quot;set_readonly&quot;</dt> 
<dd>Not supported. See &quot;readonly&quot;.</dd> 
<dt>&quot;set_norehash&quot;</dt> 
<dd>Not supported. See &quot;no_rehash&quot;.</dd> 
<dt>&quot;set_compress_threshold&quot;</dt> 
<dd>Not supported. Easy to add. Currently you specify <i>compress_threshold</i> during client object construction.</dd> 
<dt>&quot;stats&quot;</dt> 
<dd>Not supported. Perhaps will appear in the future releases.</dd>
</dl> <h2>Tainted data</h2>
<p>In current implementation tainted flag is neither tested nor preserved, storing tainted data and retrieving it back would clear tainted flag. See perlsec.</p> <h2>Threads</h2>
<p>This module is thread-safe when used with Perl &gt;= 5.7.2. As with other Perl data each thread gets its own copy of Cache::Memcached::Fast object that is in scope when the thread is created. Such copies share no state, and may be used concurrently. For example:</p>

<pre>  use threads;
  my $memd = Cache::Memcached::Fast-&gt;new({...});
  sub thread_job {
    $memd-&gt;set(&quot;key&quot;, &quot;thread value&quot;);
  }
  threads-&gt;new(\&amp;thread_job);
  $memd-&gt;set(&quot;key&quot;, &quot;main value&quot;);
</pre>
<p>Here both &quot;set&quot;s will be executed concurrently, and the value of <i>key</i> will be either <i>main value</i> or <i>thread value</i>, depending on the timing of operations. Note that $memd inside &quot;thread_job&quot; internally refers to a different Cache::Memcached::Fast object than $memd from the outer scope. Each object has its own connections to servers, its own counter of outstanding replies for &quot;nowait&quot; mode, etc.</p>
<p>New object copy is created with the same constructor arguments, but initially is not connected to any server (even when master copy has open connections). No file descriptor is allocated until the command is executed through this new object.</p>
<p>You may safely create Cache::Memcached::Fast object from threads other than main thread, and/or pass them as parameters to <b>threads::new()</b>. However you can't return the object from top-level thread function. I.e., the following won't work:</p>

<pre>  use threads;
  sub thread_job {
    return Cache::Memcached::Fast-&gt;new({...});
  }
  my $thread = threads-&gt;new(\&amp;thread_job);
  my $memd = $thread-&gt;join;  # The object will be destroyed here.
</pre>
<p>This is a Perl limitation (see &quot;BUGS AND LIMITATIONS&quot; in threads).</p> <h2>SUPPORT</h2>
<p>The code repository is available for public review and contribution at &lt;https://github.com/JRaspass/Cache-Memcached-Fast&gt;.</p>
<p>Please report any bugs or feature requests through the issue tracker at &lt;https://github.com/JRaspass/Cache-Memcached-Fast/issues&gt;.</p> <h2>SEE ALSO</h2>
<ul> <li>Cache::Memcached - original pure Perl <b>memcached</b> client.</li> <li>&lt;https://memcached.org&gt; - <b>memcached</b> website.</li>
</ul> <h2>AUTHORS</h2>
<ul> <li>Tomash Brechko &lt;tomash.brechko@gmail.com&gt; - design and implementation.</li> <li>Michael Monashev &lt;postmaster@softsearch.ru&gt; - project management, design suggestions, testing.</li> <li>James Raspass &lt;jraspass@gmail.com&gt; - recent additions and current maintenance.</li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>Development of this module was sponsored by Monashev Co. Ltd.</p>
<p>Thanks to Peter J. Holzer for enlightening on UTF-8 support.</p>
<p>Thanks to Yasuhiro Matsumoto for the initial Win32 patch.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright © 2007-2010 Tomash Brechko. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
