---
title: "File::KDBX::Util(3)"
name: "file-kdbx-util"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-kdbx-util/"
description: "File::KDBX::Util – Utility functions for working with KDBX files"
---

<p>File::KDBX::Util – Utility functions for working with KDBX files</p> <h2>VERSION</h2>
<p>version 0.906</p> <h2>FUNCTIONS</h2> <h3>load_xs</h3>
<pre>    $bool = load_xs();
    $bool = load_xs($version);
</pre>
<p>Attempt to load File::KDBX::XS. Return truthy if it is loaded. If $version is given, it will check that at least the given version is loaded.</p> <h3>assert</h3>
<pre>    assert { ... };
</pre>
<p>Write an executable comment. Only executed if &quot;DEBUG&quot; is set in the environment.</p> <h3>can_fork</h3>
<pre>    $bool = can_fork;
</pre>
<p>Determine if perl can fork, with logic lifted from &quot;CAN_FORK&quot; in Test2::Util.</p> <h3>clone</h3>
<pre>    $clone = clone($thing);
</pre>
<p>Clone deeply. This is an unadorned alias to Storable &quot;dclone&quot;.</p> <h3>clone_nomagic</h3>
<pre>    $clone = clone_nomagic($thing);
</pre>
<p>Clone deeply without keeping [most of] the magic.</p>
<p><b>WARNING:</b> At the moment the implementation is naïve and won't respond well to nontrivial data or recursive structures.</p> <h3>DEBUG</h3>
<p>Constant number indicating the level of debuggingness.</p> <h3>dumper</h3>
<pre>    $str = dumper $thing;
    dumper $thing;  # in void context, prints to STDERR
</pre>
<p>Like Data::Dumper but slightly terser in some cases relevent to File::KDBX.</p> <h3>empty</h3> <h3>nonempty</h3>
<pre>    $bool = empty $thing;
    $bool = nonempty $thing;
</pre>
<p>Test whether a thing is empty (or nonempty). An empty thing is one of these:</p>
<ul> <li>nonexistent</li> <li>&quot;undef&quot;</li> <li>zero-length string</li> <li>zero-length array</li> <li>hash with zero keys</li> <li>reference to an empty thing (recursive)</li>
</ul>
<p>Note in particular that zero 0 is not considered empty because it is an actual value.</p> <h3>erase</h3>
<pre>    erase($string, ...);
    erase(\$string, ...);
</pre>
<p>Overwrite the memory used by one or more string.</p> <h3>erase_scoped</h3>
<pre>    $scope_guard = erase_scoped($string, ...);
    $scope_guard = erase_scoped(\$string, ...);
    undef $scope_guard; # erase happens here
</pre>
<p>Get a scope guard that will cause scalars to be erased later (i.e. when the scope ends). This is useful if you want to make sure a string gets erased after you're done with it, even if the scope ends abnormally.</p>
<p>See &quot;erase&quot;.</p> <h3>extends</h3>
<pre>    extends $class;
</pre>
<p>Set up the current module to inheret from another module.</p> <h3>has</h3>
<pre>    has $name =&gt; %options;
</pre>
<p>Create an attribute getter/setter. Possible options:</p>
<ul> <li>&quot;is&quot; - Either &quot;rw&quot; (default) or &quot;ro&quot;</li> <li>&quot;default&quot; - Default value</li> <li>&quot;coerce&quot; - Coercive function</li>
</ul> <h3>format_uuid</h3>
<pre>    $string_uuid = format_uuid($raw_uuid);
    $string_uuid = format_uuid($raw_uuid, $delimiter);
</pre>
<p>Format a 128-bit UUID (given as a string of 16 octets) into a hexidecimal string, optionally with a delimiter to break up the UUID visually into five parts. Examples:</p>

<pre>    my $uuid = uuid('01234567-89AB-CDEF-0123-456789ABCDEF');
    say format_uuid($uuid);         # -&gt; 0123456789ABCDEF0123456789ABCDEF
    say format_uuid($uuid, '-');    # -&gt; 01234567-89AB-CDEF-0123-456789ABCDEF
</pre>
<p>This is the inverse of &quot;uuid&quot;.</p> <h3>generate_uuid</h3>
<pre>    $uuid = generate_uuid;
    $uuid = generate_uuid(\%set);
    $uuid = generate_uuid(\&amp;test_uuid);
</pre>
<p>Generate a new random UUID. It's pretty unlikely that this will generate a repeat, but if you're worried about that you can provide either a set of existing UUIDs (as a hashref where the keys are the elements of a set) or a function to check for existing UUIDs, and this will be sure to not return a UUID already in provided set. Perhaps an example will make it clear:</p>

<pre>    my %uuid_set = (
        uuid('12345678-9ABC-DEFG-1234-56789ABCDEFG') =&gt; 'whatever',
    );
    $uuid = generate_uuid(\%uuid_set);
    # OR
    $uuid = generate_uuid(sub { !$uuid_set{$_} });
</pre>
<p>Here, $uuid can't be &quot;12345678-9ABC-DEFG-1234-56789ABCDEFG&quot;. This example uses &quot;uuid&quot; to easily pack a 16-byte UUID from a literal, but it otherwise is not a consequential part of the example.</p> <h3>gunzip</h3>
<pre>    $unzipped = gunzip($string);
</pre>
<p>Decompress an octet stream.</p> <h3>gzip</h3>
<pre>    $zipped = gzip($string);
</pre>
<p>Compress an octet stream.</p> <h3>int64</h3>
<pre>    $int = int64($string);
</pre>
<p>Get a scalar integer capable of holding 64-bit values, initialized with a given default value. On a 64-bit perl, it will return a regular SvIV. On a 32-bit perl it will return a Math::BigInt.</p> <h3>pack_Ql</h3>
<pre>    $bytes = pack_Ql($int);
</pre>
<p>Like &quot;pack('Q&lt;', $int)&quot;, but also works on 32-bit perls.</p> <h3>pack_ql</h3>
<pre>    $bytes = pack_ql($int);
</pre>
<p>Like &quot;pack('q&lt;', $int)&quot;, but also works on 32-bit perls.</p> <h3>unpack_Ql</h3>
<pre>    $int = unpack_Ql($bytes);
</pre>
<p>Like &quot;unpack('Q&lt;', $bytes)&quot;, but also works on 32-bit perls.</p> <h3>unpack_ql</h3>
<pre>    $int = unpack_ql($bytes);
</pre>
<p>Like &quot;unpack('q&lt;', $bytes)&quot;, but also works on 32-bit perls.</p> <h3>is_uuid</h3>
<pre>    $bool = is_uuid($thing);
</pre>
<p>Check if a thing is a UUID (i.e. scalar string of length 16).</p> <h3>list_attributes</h3>
<pre>    @attributes = list_attributes($package);
</pre>
<p>Get a list of attributes for a class.</p> <h3>load_optional</h3>
<pre>    $package = load_optional($package);
</pre>
<p>Load a module that isn't required but can provide extra functionality. Throw if the module is not available.</p> <h3>memoize</h3>
<pre>    \&amp;memoized_code = memoize(\&amp;code, ...);
</pre>
<p>Memoize a function. Extra arguments are passed through to &amp;code when it is called.</p> <h3>pad_pkcs7</h3>
<pre>    $padded_string = pad_pkcs7($string, $block_size),
</pre>
<p>Pad a block using the PKCS#7 method.</p> <h3>query</h3>
<pre>    $query = query(@where);
    $query-&gt;(\%data);
</pre>
<p>Generate a function that will run a series of tests on a passed hashref and return true or false depending on if the data record in the hash matched the specified logic.</p>
<p>The logic can be specified in a manner similar to &quot;WHERE CLAUSES&quot; in SQL::Abstract which was the inspiration for this function, but this code is distinct, supporting an overlapping but not identical feature set and having its own bugs.</p>
<p>See &quot;Declarative Syntax&quot; in File::KDBX for examples.</p> <h3>query_any</h3>
<p>Get either a &quot;query&quot; or &quot;simple_expression_query&quot;, depending on the arguments.</p> <h3>read_all</h3>
<pre>    $size = read_all($fh, my $buffer, $size);
    $size = read_all($fh, my $buffer, $size, $offset);
</pre>
<p>Like &quot;read FILEHANDLE,SCALAR,LENGTH,OFFSET&quot; in perlfunc but returns &quot;undef&quot; if not all $size bytes are read. This is considered an error, distinguishable from other errors by $! not being set.</p> <h3>recurse_limit</h3>
<pre>    \&amp;limited_code = recurse_limit(\&amp;code);
    \&amp;limited_code = recurse_limit(\&amp;code, $max_depth);
    \&amp;limited_code = recurse_limit(\&amp;code, $max_depth, \&amp;error_handler);
</pre>
<p>Wrap a function with a guard to prevent deep recursion.</p> <h3>search</h3>
<pre>    # Generate a query on-the-fly:
    \@matches = search(\@records, @where);
    # Use a pre-compiled query:
    $query = query(@where);
    \@matches = search(\@records, $query);
    # Use a simple expression:
    \@matches = search(\@records, \'query terms', @fields);
    \@matches = search(\@records, \'query terms', $operator, @fields);
    # Use your own subroutine:
    \@matches = search(\@records, \&amp;query);
    \@matches = search(\@records, sub { $record = shift; ... });
</pre>
<p>Execute a linear search over an array of records using a &quot;query&quot;. A &quot;record&quot; is usually a hash.</p> <h3>simple_expression_query</h3>
<pre>    $query = simple_expression_query($expression, @fields);
    $query = simple_expression_query($expression, $operator, @fields);
</pre>
<p>Generate a query, like &quot;query&quot;, to be used with &quot;search&quot; but built from a &quot;simple expression&quot; as described here &lt;https://keepass.info/help/base/search.html#mode_se&gt;.</p>
<p>An expression is a string with one or more space-separated terms. Terms with spaces can be enclosed in double quotes. Terms are negated if they are prefixed with a minus sign. A record must match every term on at least one of the given fields.</p> <h3>snakify</h3>
<pre>    $string = snakify($string);
</pre>
<p>Turn a CamelCase string into snake_case.</p> <h3>split_url</h3>
<pre>    ($scheme, $auth, $host, $port, $path, $query, $hash, $usename, $password) = split_url($url);
</pre>
<p>Split a URL into its parts.</p>
<p>For example, &quot;http://user:pass@localhost:4000/path?query#hash&quot; gets split like:</p>
<ul> <li>&quot;http&quot;</li> <li>&quot;user:pass&quot;</li> <li>&quot;host&quot;</li> <li>4000</li> <li>&quot;/path&quot;</li> <li>&quot;?query&quot;</li> <li>&quot;#hash&quot;</li> <li>&quot;user&quot;</li> <li>&quot;pass&quot;</li>
</ul> <h3>to_bool</h3> <h3>to_number</h3> <h3>to_string</h3> <h3>to_time</h3> <h3>to_tristate</h3> <h3>to_uuid</h3>
<p>Various typecasting / coercive functions.</p> <h3>trim</h3>
<pre>    $string = trim($string);
</pre>
<p>The ubiquitous &quot;trim&quot; function. Removes all whitespace from both ends of a string.</p> <h3>try_load_optional</h3>
<pre>    $package = try_load_optional($package);
</pre>
<p>Try to load a module that isn't required but can provide extra functionality, and return true if successful.</p> <h3>uri_escape_utf8</h3>
<pre>    $string = uri_escape_utf8($string);
</pre>
<p>Percent-encode arbitrary text strings, like for a URI.</p> <h3>uri_unescape_utf8</h3>
<pre>    $string = uri_unescape_utf8($string);
</pre>
<p>Inverse of &quot;uri_escape_utf8&quot;.</p> <h3>uuid</h3>
<pre>    $raw_uuid = uuid($string_uuid);
</pre>
<p>Pack a 128-bit UUID (given as a hexidecimal string with optional &quot;-&quot;'s, like &quot;12345678-9ABC-DEFG-1234-56789ABCDEFG&quot;) into a string of exactly 16 octets.</p>
<p>This is the inverse of &quot;format_uuid&quot;.</p> <h3>UUID_NULL</h3>
<p>Get the null UUID (i.e. string of 16 null bytes).</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests on the bugtracker website &lt;https://github.com/chazmcgarvey/File-KDBX/issues&gt;</p>
<p>When submitting a bug or request, please include a test-file or a patch to an existing test-file that illustrates the bug or desired feature.</p> <h2>AUTHOR</h2>
<p>Charles McGarvey &lt;ccm@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2022 by Charles McGarvey.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
