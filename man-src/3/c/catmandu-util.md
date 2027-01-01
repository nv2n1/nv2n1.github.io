---
title: "Catmandu::Util(3)"
name: "catmandu-util"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-util/"
description: "Catmandu::Util – A collection of utility functions"
---

<p>Catmandu::Util – A collection of utility functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Catmandu::Util qw(:string);
    $str = trim($str);</code></pre><h2>FUNCTIONS</h2> <h3>IO functions</h3>
<pre>    use Catmandu::Util qw(:io);
</pre>
<dl> 
<dt>io($io, %opts)</dt> 
<dd>Takes a file path, glob, glob reference, scalar reference or IO::Handle object and returns an opened IO::Handle object.  <pre>    my $fh = io '/path/to/file';
    my $fh = io *STDIN;
    my $fh = io \*STDOUT, mode =&gt; 'w', binmode =&gt; ':crlf';
    my $write_cb = sub { my $str = $_[0]; ... };
    my $fh = io $write_cb, mode =&gt; 'w';
    my $scalar = &quot;&quot;;
    my $fh = io \$scalar, mode =&gt; 'w';
    $fh-&gt;print(&quot;some text&quot;);
    </pre> <p>Options are:</p> </dd>
</dl> <dl> 
<dt>mode</dt> 
<dd>Default is &quot;r&quot;.</dd> 
<dt>binmode</dt> 
<dd>Default is &quot;:encoding(UTF-8)&quot;.</dd> 
<dt>encoding</dt> 
<dd>Alias for &quot;binmode&quot;.</dd>
</dl> 
<dl> 
<dt>read_file($path);</dt> 
<dd>[deprecated]: use tools like Path::Tiny instead. <p>Reads the file at $path into a string.</p>  <pre>    my $str = read_file('/path/to/file.txt');
    </pre> <p>Throws a Catmandu::Error on failure.</p> </dd> 
<dt>read_io($io)</dt> 
<dd>Reads an IO::Handle into a string.  <pre>   my $str = read_file($fh);
    </pre> </dd> 
<dt>write_file($path, $str);</dt> 
<dd>[deprecated]: use tools like use tools like File::Slurp::Tiny instead. <p>Writes the string $str to a file at $path.</p>  <pre>    write_file('/path/to/file.txt', &quot;contents&quot;);
    </pre> <p>Throws a Catmandu::Error on failure.</p> </dd> 
<dt>read_yaml($path);</dt> 
<dd>Reads the YAML file at $path into a Perl hash.  <pre>    my $cfg = read_yaml($path);
    </pre> <p>Dies on failure reading the file or parsing the YAML.</p> </dd> 
<dt>read_json($path);</dt> 
<dd>Reads the JSON file at $path into a Perl hash.  <pre>    my $cfg = read_json($path);
    </pre> <p>Dies on failure reading the file or parsing the JSON.</p> </dd> 
<dt>join_path(@path);</dt> 
<dd>Joins relative paths into an absolute path.  <pre>    join_path('/path/..', './to', 'file.txt');
    # =&gt; &quot;/to/file.txt&quot;
    </pre> </dd> 
<dt>normalize_path($path);</dt> 
<dd>Normalizes a relative path to an absolute path.  <pre>    normalize_path('/path/../to/./file.txt');
    # =&gt; &quot;/to/file.txt&quot;
    </pre> </dd> 
<dt>segmented_path($path);</dt> 
<dd> <pre>    my $id = &quot;FB41144C-F0ED-11E1-A9DE-61C894A0A6B4&quot;;
    segmented_path($id, segment_size =&gt; 4);
    # =&gt; &quot;FB41/144C/F0ED/11E1/A9DE/61C8/94A0/A6B4&quot;
    segmented_path($id, segment_size =&gt; 2, base_path =&gt; &quot;/files&quot;);
    # =&gt; &quot;/files/FB/41/14/4C/F0/ED/11/E1/A9/DE/61/C8/94/A0/A6/B4&quot;
    </pre> </dd> 
<dt>content_type($filename);</dt> 
<dd>Guess the content type of a file name.  <pre>    content_type(&quot;book.pdf&quot;);
    # =&gt; &quot;application/pdf&quot;
    </pre> </dd>
</dl> <h3>Hash functions</h3>
<pre>    use Catmandu::Util qw(:hash);
</pre>
<p>A collection of functions that operate on hash references.</p>
<dl> 
<dt>hash_merge($hash1, $hash2, ... , $hashN)</dt> 
<dd>Merge &lt;hash1&gt; through &lt;hashN&gt;, with the nth-most (rightmost) hash taking precedence. Returns a new hash reference representing the merge.  <pre>    hash_merge({a =&gt; 1}, {b =&gt; 2}, {a =&gt; 3});
    # =&gt; { a =&gt; 3 , b =&gt; 2}
    </pre> </dd>
</dl> <h3>Array functions</h3>
<pre>    use Catmandu::Util qw(:array);
</pre>
<p>A collection of functions that operate on array references.</p>
<dl> 
<dt>array_exists($array, $index)</dt> 
<dd>Returns 1 if $index is in the bounds of $array  <pre>    array_exists([&quot;a&quot;, &quot;b&quot;], 2);
    # =&gt; 0
    array_exists([&quot;a&quot;, &quot;b&quot;], 1);
    # =&gt; 1
    </pre> </dd> 
<dt>array_group_by($array, $key)</dt> 
<dd> <pre>    my $list = [{color =&gt; 'black', id =&gt; 1},
                {color =&gt; 'white', id =&gt; 2},
                {id =&gt; 3},
                {color =&gt; 'black', id =&gt; 4}];
    array_group_by($list, 'color');
    # =&gt; {black =&gt; [{color =&gt; 'black', id =&gt; 1}, {color =&gt; 'black', id =&gt; 4}],
    #     white =&gt; [{color =&gt; 'white', id =&gt; 2}]}
    </pre> </dd> 
<dt>array_pluck($array, $key)</dt> 
<dd> <pre>    my $list = [{id =&gt; 1}, {}, {id =&gt; 3}];
    array_pluck($list, 'id');
    # =&gt; [1, undef, 3]
    </pre> </dd> 
<dt>array_to_sentence($array)</dt> 
 
<dt>array_to_sentence($array, $join)</dt> 
 
<dt>array_to_sentence($array, $join, $join_last)</dt> 
<dd> <pre>    array_to_sentence([1,2,3]);
    # =&gt; &quot;1, 2 and 3&quot;
    array_to_sentence([1,2,3], &quot;,&quot;);
    # =&gt; &quot;1,2 and 3&quot;
    array_to_sentence([1,2,3], &quot;,&quot;, &quot; &amp; &quot;);
    # =&gt; &quot;1,2 &amp; 3&quot;
    </pre> </dd> 
<dt>array_sum($array)</dt> 
<dd> <pre>    array_sum([1,2,3]);
    # =&gt; 6
    </pre> </dd> 
<dt>array_includes($array, $val)</dt> 
<dd>Returns 1 if $array includes a value that is deeply equal to $val, 0 otherwise. Comparison is done with is_same().  <pre>    array_includes([{color =&gt; 'black'}], {color =&gt; 'white'});
    # =&gt; 0
    array_includes([{color =&gt; 'black'}], {color =&gt; 'black'});
    # =&gt; 1
    </pre> </dd> 
<dt>array_any($array, \&amp;sub)</dt> 
<dd> <pre>    array_any([&quot;green&quot;, &quot;blue&quot;], sub { my $color = $_[0]; $color eq &quot;blue&quot; });
    # =&gt; 1
    </pre> </dd> 
<dt>array_rest($array)</dt> 
<dd>Returns a copy of $array without the head.  <pre>    array_rest([1,2,3,4]);
    # =&gt; [2,3,4]
    array_rest([1]);
    # =&gt; []
    </pre> </dd> 
<dt>array_uniq($array)</dt> 
<dd>Returns a copy of $array with all duplicates removed.</dd> 
<dt>array_split($array | $string)</dt> 
<dd>Returns $array or a new array by splitting $string at commas.</dd>
</dl> <h3>String functions</h3>
<pre>    use Catmandu::Util qw(:string);
</pre>
<dl> 
<dt>as_utf8($str)</dt> 
<dd>Returns a copy of $str flagged as UTF-8.</dd> 
<dt>trim($str)</dt> 
<dd>Returns a copy of $str with leading and trailing whitespace removed.</dd> 
<dt>capitalize($str)</dt> 
<dd>Equivalent to &quot;ucfirst lc as_utf8 $str&quot;.</dd>
</dl> <h3>Is functions</h3>
<pre>    use Catmandu::Util qw(:is);
    is_number(42) ? &quot;it's numeric&quot; : &quot;it's not numeric&quot;;
    is_maybe_hash_ref({});
    # =&gt; 1
    is_maybe_hash_ref(undef);
    # =&gt; 1
    is_maybe_hash_ref([]);
    # =&gt; 0
</pre>
<p>A collection of predicate functions that test the type or value of argument $val. Each function (except is_same() and &quot;is_different&quot;) also has a <i>maybe</i> variant that also tests true if $val is undefined. Returns 1 or 0.</p>
<dl> 
<dt>is_invocant($val)</dt> 
 
<dt>is_maybe_invocant($val)</dt> 
<dd>Tests if $val is callable (is an existing package or blessed object).</dd> 
<dt>is_able($val, @method_names)</dt> 
 
<dt>is_maybe_able($val, @method_names)</dt> 
<dd>Tests if $val is callable and has all methods in @method_names.</dd> 
<dt>is_instance($val, @class_names)</dt> 
 
<dt>is_maybe_instance($val, @class_names)</dt> 
<dd>Tests if $val is a blessed object and an instance of all the classes in @class_names.</dd> 
<dt>is_ref($val)</dt> 
 
<dt>is_maybe_ref($val)</dt> 
<dd>Tests if $val is a reference. Equivalent to &quot;ref $val ? 1 : 0&quot;.</dd> 
<dt>is_scalar_ref($val)</dt> 
 
<dt>is_maybe_scalar_ref($val)</dt> 
<dd>Tests if $val is a scalar reference.</dd> 
<dt>is_array_ref($val)</dt> 
 
<dt>is_maybe_array_ref($val)</dt> 
<dd>Tests if $val is an array reference.</dd> 
<dt>is_hash_ref($val)</dt> 
 
<dt>is_maybe_hash_ref($val)</dt> 
<dd>Tests if $val is a hash reference.</dd> 
<dt>is_code_ref($val)</dt> 
 
<dt>is_maybe_code_ref($val)</dt> 
<dd>Tests if $val is a subroutine reference.</dd> 
<dt>is_regex_ref($val)</dt> 
 
<dt>is_maybe_regex_ref($val)</dt> 
<dd>Tests if $val is a regular expression reference generated by the &quot;qr//&quot; operator.</dd> 
<dt>is_glob_ref($val)</dt> 
 
<dt>is_maybe_glob_ref($val)</dt> 
<dd>Tests if $val is a glob reference.</dd> 
<dt>is_value($val)</dt> 
 
<dt>is_maybe_value($val)</dt> 
<dd>Tests if $val is a real value (defined, not a reference and not a glob.</dd> 
<dt>is_string($val)</dt> 
 
<dt>is_maybe_string($val)</dt> 
<dd>Tests if $val is a non-empty string. Equivalent to &quot;is_value($val) &amp;&amp; length($val) &gt; 0&quot;.</dd> 
<dt>is_number($val)</dt> 
 
<dt>is_maybe_number($val)</dt> 
<dd>Tests if $val is a number.</dd> 
<dt>is_integer($val)</dt> 
 
<dt>is_maybe_integer($val)</dt> 
<dd>Tests if $val is an integer.</dd> 
<dt>is_natural($val)</dt> 
 
<dt>is_maybe_natural($val)</dt> 
<dd>Tests if $val is a non-negative integer. Equivalent to &quot;is_integer($val) &amp;&amp; $val &gt;= 0&quot;.</dd> 
<dt>is_positive($val)</dt> 
 
<dt>is_maybe_positive($val)</dt> 
<dd>Tests if $val is a positive integer. Equivalent to &quot;is_integer($val) &amp;&amp; $val &gt;= 1&quot;.</dd> 
<dt>is_float($val)</dt> 
 
<dt>is_maybe_float($val)</dt> 
<dd>Tests if $val is a floating point number.</dd> 
<dt>is_same($val, $other_val)</dt> 
<dd>Tests if $val is deeply equal to $other_val.</dd> 
<dt>is_different($val, $other_val)</dt> 
<dd>The opposite of is_same().</dd>
</dl> <h3>Check functions</h3>
<pre>    use Catmandu::Util qw(:check);
    check_hash_ref({color =&gt; 'red'});
    # =&gt; {color =&gt; 'red'}
    check_hash_ref([]);
    # dies
</pre>
<p>A group of assert functions similar to the &quot;:is&quot; group, but instead of returning true or false they return their argument or die.</p>
<dl> 
<dt>check_invocant($val)</dt> 
 
<dt>check_maybe_invocant($val)</dt> 
 
<dt>check_able($val, @method_names)</dt> 
 
<dt>check_maybe_able($val, @method_names)</dt> 
 
<dt>check_instance($val, @class_names)</dt> 
 
<dt>check_maybe_instance($val, @class_names)</dt> 
 
<dt>check_ref($val)</dt> 
 
<dt>check_maybe_ref($val)</dt> 
 
<dt>check_scalar_ref($val)</dt> 
 
<dt>check_maybe_scalar_ref($val)</dt> 
 
<dt>check_array_ref($val)</dt> 
 
<dt>check_maybe_array_ref($val)</dt> 
 
<dt>check_hash_ref($val)</dt> 
 
<dt>check_maybe_hash_ref($val)</dt> 
 
<dt>check_code_ref($val)</dt> 
 
<dt>check_maybe_code_ref($val)</dt> 
 
<dt>check_regex_ref($val)</dt> 
 
<dt>check_maybe_regex_ref($val)</dt> 
 
<dt>check_glob_ref($val)</dt> 
 
<dt>check_maybe_glob_ref($val)</dt> 
 
<dt>check_value($val)</dt> 
 
<dt>check_maybe_value($val)</dt> 
 
<dt>check_string($val)</dt> 
 
<dt>check_maybe_string($val)</dt> 
 
<dt>check_number($val)</dt> 
 
<dt>check_maybe_number($val)</dt> 
 
<dt>check_integer($val)</dt> 
 
<dt>check_maybe_integer($val)</dt> 
 
<dt>check_natural($val)</dt> 
 
<dt>check_maybe_natural($val)</dt> 
 
<dt>check_positive($val)</dt> 
 
<dt>check_maybe_positive($val)</dt> 
 
<dt>check_float($val)</dt> 
 
<dt>check_maybe_float($val)</dt> 
 
<dt>check_same($val, $other_val)</dt> 
 
<dt>check_different($val, $other_val)</dt> 

</dl> <h3>Human output functions</h3>
<pre>    use Catmandu::Util qw(:human);
</pre>
<dl> 
<dt>human_number($num)</dt> 
<dd>Insert a comma a 3-digit intervals to make $num more readable. Only works with <i>integers</i> for now.  <pre>    human_number(64354);
    # =&gt; &quot;64,354&quot;
    </pre> </dd> 
<dt>human_byte_size($size)</dt> 
<dd> <pre>    human_byte_size(64);
    # =&gt; &quot;64 bytes&quot;
    human_byte_size(10005000);
    # =&gt; &quot;10.01 MB&quot;
    </pre> </dd> 
<dt>human_content_type($content_type)</dt> 
 
<dt>human_content_type($content_type, $default)</dt> 
<dd> <pre>    human_content_type('application/x-dos_ms_excel');
    # =&gt; &quot;Excel&quot;
    human_content_type('application/zip');
    # =&gt; &quot;ZIP archive&quot;
    human_content_type('foo/x-unknown');
    # =&gt; &quot;foo/x-unknown&quot;
    human_content_type('foo/x-unknown', 'Unknown');
    # =&gt; &quot;Unknown&quot;
    </pre> </dd>
</dl> <h3>XML functions</h3>
<pre>    use Catmandu::Util qw(:xml);
</pre>
<dl> 
<dt><b>xml_declaration()</b></dt> 
<dd>Returns &quot;qq(&lt;?xml version=&quot;1.0&quot; encoding=&quot;UTF-8&quot;?&gt;\n)&quot;.</dd> 
<dt>xml_escape($str)</dt> 
<dd>Returns an XML escaped copy of $str.</dd>
</dl> <h3>Miscellaneous functions</h3>
<dl> 
<dt>require_package($pkg)</dt> 
 
<dt>require_package($pkg, $namespace)</dt> 
<dd>Load package $pkg at runtime with &quot;require&quot; and return it's full name.  <pre>    my $pkg = require_package('File::Spec');
    my $dir = $pkg-&gt;tmpdir();
    require_package('Util', 'Catmandu');
    # =&gt; &quot;Catmandu::Util&quot;
    require_package('Catmandu::Util', 'Catmandu');
    # =&gt; &quot;Catmandu::Util&quot;
    </pre> <p>Throws a Catmandu::Error on failure.</p> </dd> 
<dt>use_lib(@dirs)</dt> 
<dd>Add directories to @INC at runtime. <p>Throws a Catmandu::Error on failure.</p> </dd> 
<dt>pod_section($package_or_file, $section [, @options] )</dt> 
<dd>Get documentation of a package for a selected section. Additional options are passed to Pod::Usage.</dd> 
<dt>now($format)</dt> 
<dd>Returns the current datetime as a string. $formatcan be any &quot;strftime&quot; format. There are also 2 builtin formats, &quot;iso_date_time&quot; and &quot;iso_date_time_millis&quot;. &quot;iso_date_time&quot; is equivalent to &quot;%Y-%m-%dT%H:%M:%SZ&quot;. &quot;iso_date_time_millis&quot; is the same, but with added milliseconds.  <pre>    now('%Y/%m/%d');
    now('iso_date_time_millis');
    </pre> <p>The default format is &quot;iso_date_time&quot;;</p> </dd>
</dl>
