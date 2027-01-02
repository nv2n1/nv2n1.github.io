---
title: "MR::Tarantool::Box(3)"
name: "mr-tarantool-box"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mr-tarantool-box/"
description: "MR::Tarantool::Box – A driver for an efficient Tarantool/Box NoSQL in-memory storage."
---

<p>MR::Tarantool::Box – A driver for an efficient Tarantool/Box NoSQL in-memory storage.</p> <h2>SYNOPSIS</h2>
<pre><code>    my $box = MR::Tarantool::Box-&gt;new({
        servers =&gt; "127.0.0.1:33013",
        name    =&gt; "My Box",              # mostly used for debug purposes
        spaces =&gt; [ {
            indexes =&gt; [ {
                index_name   =&gt; 'idx1',
                keys         =&gt; [0],
            }, {
                index_name   =&gt; 'idx2',
                keys         =&gt; [1,2],
            }, ],
            space         =&gt; 1,               # space id, as set in Tarantool/Box config
            name          =&gt; "primary",       # self-descriptive space-id
            format        =&gt; "QqLlSsCc&amp;$",    # pack()-compatible, Qq must be supported by perl itself,
                                              # &amp; stands for byte-string, $ stands for utf8 string.
            default_index =&gt; 'idx1',
            fields        =&gt; [qw/ id f2 field3 f4 f5 f6 f7 f8 misc_string /], # turn each tuple into hash, field names according to format
        }, {
            #...
        } ],
        default_space =&gt; "primary",
        timeout   =&gt; 1.0,                 # seconds
        retry     =&gt; 3,
        debug     =&gt; 9,                   # output to STDERR some debugging info
        raise     =&gt; 0,                   # don't raise an exception in case of error
    });
    my $bool  = $box-&gt;Insert(1, 2,3, 4,5,6,7,8,"asdf")                            or die $box-&gt;ErrorStr;
    my $bool  = $box-&gt;Insert(2, 2,4, 4,5,6,7,8,"asdf",{space =&gt; "primary"})       or die $box-&gt;ErrorStr;
    my $tuple = $box-&gt;Insert(3, 3,3, 4,5,6,7,8,"asdf",{want_inserted_tuple =&gt; 1}) or die $box-&gt;ErrorStr;
    # Select by single-field key
    my $tuple  = $box-&gt;Select(1);                                                 # scalar context - scalar result: $tuple
    my @tuples = $box-&gt;Select(1,2,3);                                             # list   context - list   result: ($tuple, $tuple, ...)
    my $tuples = $box-&gt;Select([1,2,3],{space =&gt; "primary", use_index =&gt; "idx1"}); #                arrayref result: [$tuple, $tuple, ...]
    # Select by multi-field key
    my $tuples = $box-&gt;Select([[2,3]],{use_index =&gt; "idx2"}); # by full key
    my $tuples = $box-&gt;Select([[2]]  ,{use_index =&gt; "idx2"}); # by partial key
    my $bool  = $box-&gt;UpdateMulti(1,[ f4 =&gt; add =&gt; 3 ]);
    my $bool  = $box-&gt;UpdateMulti(2,[ f4 =&gt; add =&gt; 3 ],{space =&gt; "primary"});
    my $tuple = $box-&gt;UpdateMulti(3,[ f4 =&gt; add =&gt; 3 ],{want_updated_tuple =&gt; 1});
    my $bool  = $box-&gt;Delete(1);
    my $tuple = $box-&gt;Delete(2, {want_deleted_tuple =&gt; 1});</code></pre><h2>DESCRIPTION</h2> <h3>METHODS</h3>
<p><i>new</i></p>

<pre>    my $box = $class-&gt;new(\%args);
</pre>
<p>%args:</p>
<dl> 
<dt><b>spaces</b> =&gt; [ \%space, ... ]</dt> 
<dd>%space:</dd>
</dl> <dl> 
<dt><b>space</b> =&gt; $space_id_uint32</dt> 
<dd>Space id as set in Tarantool/Box config.</dd> 
<dt><b>name</b> =&gt; $space_name_string</dt> 
<dd>Self-descriptive space id, which will be mapped into &quot;space&quot;.</dd> 
<dt><b>format</b> =&gt; $format_string</dt> 
<dd>&quot;pack()&quot;-compatible tuple format string, allowed formats: &quot;QqLlSsC(c&amp;$)*&quot;, where &quot;&amp;&quot; stands for bytestring, &quot;$&quot; stands for &quot;utf8&quot; string. &quot;Qq&quot; usable only if perl supports int64 itself. Tuples' fields are packed/unpacked according to this &quot;format&quot;. &quot;*&quot; at the end of &quot;format&quot; enables &quot;LongTuple&quot;.</dd> 
<dt><b>hashify</b> =&gt; <b></b><b>$coderef</b><b></b></dt> 
<dd>Specify a callback to turn each tuple into a good-looking hash. It receives &quot;space&quot; id and resultset as arguments. No return value needed.  <pre>    $coderef = sub {
        my ($space_id, $resultset) = @_;
        $_ = { FieldName1 =&gt; $_-&gt;[0], FieldName2 =&gt; $_-&gt;[1], ... } for @$resultset;
    };
    </pre> </dd> 
<dt><b>fields</b> =&gt; <b></b><b>$arrayref</b><b></b></dt> 
<dd>Specify an arrayref of fields names according to &quot;format&quot; to turn each tuple into a good-looking hash. Names must begin with &quot;[A-Za-z]&quot;. If &quot;LongTuple&quot; enabled, last field will be used to fold tailing fields.</dd> 
<dt><b>long_fields</b> =&gt; <b></b><b>$arrayref</b><b></b></dt> 
<dd>Specify an arrayref of fields names according to &quot;(xxx)*&quot; to turn tailing fields into a good-looking array of hashes. Names must begin with &quot;[A-Za-z]&quot;. Works with &quot;LongTuple&quot; enabled only.</dd> 
<dt><b>indexes</b> =&gt; [ \%index, ... ]</dt> 
<dd>%index:</dd>
</dl> <dl> 
<dt><b>id</b> =&gt; $index_id_uint32</dt> 
<dd>Index id as set in Tarantool/Box config within current &quot;space&quot;. If not set, order position in &quot;indexes&quot; is theated as &quot;id&quot;.</dd> 
<dt><b>name</b> =&gt; $index_name_string</dt> 
<dd>Self-descriptive index id, which will be mapped into &quot;index_id&quot;.</dd> 
<dt><b>keys</b> =&gt; [ $field_no_uint32, ... ]</dt> 
<dd>Properly ordered arrayref of fields' numbers which are indexed.</dd>
</dl> 
<dl> 
<dt><b>default_index</b> =&gt; $default_index_name_string_or_id_uint32</dt> 
<dd>Index &quot;id&quot; or &quot;name&quot; to be used by default for the current &quot;space&quot; in <b>select</b> operations. Must be set if there are more than one &quot;\%index&quot;es.</dd> 
<dt><b>primary_key_index</b> =&gt; $primary_key_name_string_or_id_uint32</dt> 
<dd>Index &quot;id&quot; or &quot;name&quot; to be used by default for the current &quot;space&quot; in <b>update</b> operations. It is set to &quot;default_index&quot; by default.</dd>
</dl> 
<dl> 
<dt><b>default_space</b> =&gt; $default_space_name_string_or_id_uint32</dt> 
<dd>Space &quot;space&quot; or &quot;name&quot; to be used by default. Must be set if there are more than one &quot;\%space&quot;s.</dd> 
<dt><b>timeout</b> =&gt; $timeout_fractional_seconds_float || 23</dt> 
<dd>A common timeout for network operations.</dd> 
<dt><b>select_timeout</b> =&gt; $select_timeout_fractional_seconds_float || 2</dt> 
<dd>Select queries timeout for network operations. See &quot;select_retry&quot;.</dd> 
<dt><b>retry</b> =&gt; $retry_int || 1</dt> 
<dd>A common retries number for network operations.</dd> 
<dt><b>select_retry</b> =&gt; $select_retry_int || 3</dt> 
<dd>Select queries retries number for network operations. <p>Sometimes we need short timeout for select's and long timeout for <b>critical</b> update's, because in case of timeout we <b>don't know if the update has succeeded</b>. For the same reason we <b>can't retry</b> update operation.</p> <p>So increasing &quot;timeout&quot; and setting &quot;retry =&gt; 1&quot; for updates lowers possibility of such situations (but, of course, does not exclude them at all), and guarantees that we don't do the same more then once.</p> </dd> 
<dt><b>soft_retry</b> =&gt; $soft_retry_int || 3</dt> 
<dd>A common retries number for Tarantool/Box <b>temporary errors</b> (these marked by 1 in the lowest byte of &quot;error_code&quot;). In that case we <b>know for sure</b> that the <b>request was</b> <b>declined</b> by Tarantool/Box for some reason (a tuple was locked for another update, for example), and we <b>can</b> try it again. <p>This is also limited by &quot;retry&quot;/&quot;select_retry&quot; (depending on query type).</p> </dd> 
<dt><b>retry_delay</b> =&gt; $retry_delay_fractional_seconds_float || 1</dt> 
<dd>Specify a delay between retries for network operations.</dd> 
<dt><b>raise</b> =&gt; $raise_bool || 1</dt> 
<dd>Should we raise an exceptions? If so, exceptions are raised when no more retries left and all tries failed (with timeout, fatal, or temporary error).</dd> 
<dt><b>debug</b> =&gt; $debug_level_int || 0</dt> 
<dd>Debug level, 0 - print nothing, 9 - print everything</dd> 
<dt><b>name</b> =&gt; $name</dt> 
<dd>A string used for self-description. Mainly used for debugging purposes.</dd>
</dl>
<p><i>Error</i></p>
<p>Last error code, or 'fail' for some network reason, oftenly a timeout.</p>

<pre>    $box-&gt;Insert(@tuple) or die sprintf &quot;Error %X&quot;, $box-&gt;Error; # die &quot;Error 202&quot;
</pre>
<p><i>ErrorStr</i></p>
<p>Last error code and description in a single string.</p>

<pre>    $box-&gt;Insert(@tuple) or die $box-&gt;ErrorStr;                  # die &quot;Error 00000202: Illegal Parameters&quot;
</pre>
<p><i>Call</i></p>
<p>Call a stored procedure. Returns an arrayref of the result tuple(s) upon success.</p>

<pre>    my $results = $box-&gt;Call('stored_procedure_name', \@procedure_params, \%options) or die $box-&gt;ErrorStr; # Call failed
    my $result_tuple = @$results &amp;&amp; $results-&gt;[0] or warn &quot;Call succeeded, but returned nothing&quot;;
</pre>
<dl> 
<dt><b></b><b>@procedure_params</b><b></b></dt> 
<dd>An array of bytestrings to be passed as is to the procecedure.</dd> 
<dt><b></b><b>%options</b><b></b></dt> 

</dl> <dl> 
<dt><b>unpack_format</b></dt> 
<dd>Format to unpack the result tuple, the same as &quot;format&quot; option for &quot;new()&quot;</dd>
</dl> 
<p><i>Add, Insert, Replace</i></p>

<pre>    $box-&gt;Add(@tuple) or die $box-&gt;ErrorStr;         # only store a new tuple
    $box-&gt;Replace(@tuple, { space =&gt; &quot;secondary&quot; }); # only store an existing tuple
    $box-&gt;Insert(@tuple, { space =&gt; &quot;main&quot; });       # store anyway
</pre>
<p>Insert a @tuple into the storage into $options{space} or &quot;default_space&quot; space. All of them return &quot;true&quot; upon success.</p>
<p>All of them have the same parameters:</p>
<dl> 
<dt><b></b><b>@tuple</b><b></b></dt> 
<dd>A tuple to insert. All fields must be defined. All fields will be &quot;pack()&quot;ed according to &quot;format&quot; (see &quot;new&quot;)</dd> 
<dt><b></b><b>%options</b><b></b></dt> 

</dl> <dl> 
<dt><b>space</b> =&gt; $space_id_uint32_or_name_string</dt> 
<dd>Specify storage space to work on.</dd>
</dl> 
<p>The difference between them is the behaviour concerning tuple with the same primary key:</p>
<ul> <li><b>Add</b> will succeed if and only if duplicate-key tuple <b>does not exist</b></li> <li><b>Replace</b> will succeed if and only if a duplicate-key tuple <b>exists</b></li> <li><b>Insert</b> will succeed <b>anyway</b>. Duplicate-key tuple will be <b>overwritten</b></li>
</ul>
<p><i>Select</i></p>
<p>Select tuple(s) from storage</p>

<pre>    my $key = $id;
    my $key = [ $firstname, $lastname ];
    my @keys = ($key, ...);
    my $tuple  = $box-&gt;Select($key)              or $box-&gt;Error &amp;&amp; die $box-&gt;ErrorStr;
    my $tuple  = $box-&gt;Select($key, \%options)   or $box-&gt;Error &amp;&amp; die $box-&gt;ErrorStr;
    my @tuples = $box-&gt;Select(@keys)             or $box-&gt;Error &amp;&amp; die $box-&gt;ErrorStr;
    my @tuples = $box-&gt;Select(@keys, \%options)  or $box-&gt;Error &amp;&amp; die $box-&gt;ErrorStr;
    my $tuples = $box-&gt;Select(\@keys)            or die $box-&gt;ErrorStr;
    my $tuples = $box-&gt;Select(\@keys, \%options) or die $box-&gt;ErrorStr;
</pre>
<dl> 
<dt><b></b><b>$key</b><b></b>, <b></b><b>@keys</b><b></b>, <b>\@keys</b></dt> 
<dd>Specify keys to select. All keys must be defined. <p>Contextual behaviour:</p> </dd>
</dl> <ul> <li>In scalar context, you can select one $key, and the resulting tuple will be returned. Check &quot;$box-&gt;Error&quot; to see if there was an error or there is just no such key in the storage</li> <li>In list context, you can select several @keys, and the resulting tuples will be returned. Check &quot;$box-&gt;Error&quot; to see if there was an error or there is just no such keys in the storage</li> <li>If you select &quot;\@keys&quot; then &quot;\@tuples&quot; will be returned upon success. @tuples will be empty if there are no such keys, and false will be returned in case of error.</li>
</ul> <p>Other notes:</p>
<dl> 
<dt>•</dt> 
<dd>If you select using index on multiple fields each $key should be given as a key-tuple &quot;$key = [ $key_field1, $key_field2, ... ]&quot;.</dd>
</dl> 
<dl> 
<dt><b></b><b>%options</b><b></b></dt> 

</dl> <dl> 
<dt><b>space</b> =&gt; $space_id_uint32_or_name_string</dt> 
<dd>Specify storage (by id or name) space to select from.</dd> 
<dt><b>use_index</b> =&gt; $index_id_uint32_or_name_string</dt> 
<dd>Specify index (by id or name) to use.</dd> 
<dt><b>limit</b> =&gt; $limit_uint32</dt> 
<dd>Max tuples to select. It is set to &quot;MAX_INT32&quot; by default.</dd> 
<dt><b>raw</b> =&gt; $bool</dt> 
<dd>Don't &quot;hashify&quot; (see &quot;new&quot;), disable &quot;utf8&quot; processing.</dd> 
<dt><b>hash_by</b> =&gt; $by</dt> 
<dd>Return a hashref of the resultset. If you &quot;hashify&quot; the result set, then $by must be a field name of the hash you return, otherwise it must be a number of field of the tuple. &quot;False&quot; will be returned in case of error.</dd>
</dl> 
<p><i>Delete</i></p>
<p>Delete tuple from storage. Return false upon error.</p>

<pre>    my $n_deleted = $box-&gt;Delete($key) or die $box-&gt;ErrorStr;
    my $n_deleted = $box-&gt;Delete($key, \%options) or die $box-&gt;ErrorStr;
    warn &quot;Nothing was deleted&quot; unless int $n_deleted;
    my $deleted_tuple_set = $box-&gt;Delete($key, { want_deleted_tuples =&gt; 1 }) or die $box-&gt;ErrorStr;
    warn &quot;Nothing was deleted&quot; unless @$deleted_tuple_set;
</pre>
<dl> 
<dt><b></b><b>%options</b><b></b></dt> 

</dl> <dl> 
<dt><b>space</b> =&gt; $space_id_uint32_or_name_string</dt> 
<dd>Specify storage space (by id or name) to work on.</dd> 
<dt><b>want_deleted_tuple</b> =&gt; $bool</dt> 
<dd>if $bool then return deleted tuple.</dd>
</dl> 
<p><i>UpdateMulti</i></p>
<p>Apply several update operations to a tuple.</p>

<pre>    my @op = ([ f1 =&gt; add =&gt; 10 ], [ f1 =&gt; and =&gt; 0xFF], [ f2 =&gt; set =&gt; time() ], [ misc_string =&gt; cutend =&gt; 3 ]);
    my $n_updated = $box-&gt;UpdateMulti($key, @op) or die $box-&gt;ErrorStr;
    my $n_updated = $box-&gt;UpdateMulti($key, @op, \%options) or die $box-&gt;ErrorStr;
    warn &quot;Nothing was updated&quot; unless int $n_updated;
    my $updated_tuple_set = $box-&gt;UpdateMulti($key, @op, { want_result =&gt; 1 }) or die $box-&gt;ErrorStr;
    warn &quot;Nothing was updated&quot; unless @$updated_tuple_set;
</pre>
<p>Different fields can be updated at one shot. The same field can be updated more than once. All update operations are done atomically. Returns false upon error.</p>
<dl> 
<dt><b></b><b>@op</b><b></b> = ([ $field =&gt; $op =&gt; $value ], ...)</dt> 

</dl> <dl> 
<dt><b></b><b>$field</b><b></b></dt> 
<dd>Field-to-update number or name (see &quot;fields&quot;, &quot;LongTuple&quot;).</dd> 
<dt><b></b><b>$op</b><b></b></dt> 

</dl> <dl> 
<dt><b>set</b></dt> 
<dd>Set $field to $value</dd> 
<dt><b>add</b>, <b>and</b>, <b>xor</b>, <b>or</b></dt> 
<dd>Apply an arithmetic operation to $field with argument $value Currently arithmetic operations are supported only for int32 (4-byte length) fields (and $values too)</dd> 
<dt><b>splice</b>, <b>substr</b></dt> 
<dd>Apply a perl-like splice operation to $field. <b></b><b>$value</b><b></b> = [$OFFSET, $LENGTH, $REPLACE_WITH]. substr is just an alias.</dd> 
<dt><b>append</b>, <b>prepend</b></dt> 
<dd>Append or prepend $field with $value string.</dd> 
<dt><b>cutbeg</b>, <b>cutend</b></dt> 
<dd>Cut $value bytes from beginning or end of $field.</dd>
</dl>  
<dl> 
<dt><b></b><b>%options</b><b></b></dt> 

</dl> <dl> 
<dt><b>space</b> =&gt; $space_id_uint32_or_name_string</dt> 
<dd>Specify storage space (by id or name) to work on.</dd> 
<dt><b>want_updated_tuple</b> =&gt; $bool</dt> 
<dd>if $bool then return updated tuple.</dd>
</dl>  <h3>AnyEvent</h3>
<p>&quot;Insert, UpdateMulti, Select, Delete, Call&quot; methods can be given the following options:</p>
<dl> 
<dt><b>callback</b> =&gt; sub { my ($data, $error) = @_; }</dt> 
<dd>Do an async request using AnyEvent. $data contains unpacked and processed according to request options data. $error contains a message string in case of error. Set up &quot;raise =&gt; 0&quot; to use this option.</dd>
</dl> <h3>&quot;Continuations&quot;</h3>
<p>&quot;Select&quot; methods can be given the following options:</p>
<dl> 
<dt><b>return_fh</b> =&gt; 1</dt> 
<dd>The request does only send operation on network, and returns &quot;{ fh =&gt; $IO_Handle, continue =&gt; $code }&quot; or false if send operation failed. $code reads data from network, unpacks, processes according to options and returns it. <p>You should handle timeouts and retries manually (using <b>select()</b> call for example). Usage example:</p>  <pre>    my $continuation = $box-&gt;Select(13,{ return_fh =&gt; 1 });
    ok $continuation, &quot;select/continuation&quot;;
    my $rin = '';
    vec($rin,$continuation-&gt;{fh}-&gt;fileno,1) = 1;
    my $ein = $rin;
    ok 0 &lt;= select($rin,undef,$ein,2), &quot;select/continuation/select&quot;;
    my $res = $continuation-&gt;{continue}-&gt;();
    use Data::Dumper;
    is_deeply $res, [13, 'some_email@test.mail.ru', 1, 2, 3, 4, '123456789'], &quot;select/continuation/result&quot;;
    </pre> </dd>
</dl> <h3>LongTuple</h3>
<p>If &quot;format&quot; given to &quot;new&quot;, or &quot;unpack_format&quot; given to &quot;Call&quot; ends with a star (&quot;*&quot;) <i>long tuple</i> is enabled. Last field or group of fields of &quot;format&quot; represent variable-length tail of the tuple. &quot;long_fields&quot; option given to &quot;new&quot; will fold the tail into array of hashes.</p>

<pre>    $box-&gt;Insert(1,&quot;2&quot;,3);         #1
    $box-&gt;Insert(3,&quot;2&quot;,3,4,5);     #2
    $box-&gt;Insert(5,&quot;2&quot;,3,4,5,6,7); #3
</pre>
<p>If we set up</p>

<pre>    format =&gt; &quot;L&amp;CL*&quot;,
    fields =&gt; [qw/ a b c d /], # d is the folding field here
    # no long_fields - no folding into hash
</pre>
<p>we'll get:</p>

<pre>    $result = $box-&gt;Select([1,2,3,4,5]);
    $result = [
        { a =&gt; 1, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [] },        #1
        { a =&gt; 3, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [4,5] },     #2
        { a =&gt; 5, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [4,5,6,7] }, #3
    ];
</pre>
<p>And if we set up</p>

<pre>    format =&gt; &quot;L&amp;C(LL)*&quot;,
    fields =&gt; [qw/ a b c d /], # d is the folding field here
    long_fields =&gt; [qw/ d1 d2 /],
</pre>
<p>we'll get:</p>

<pre>    $result = [
        { a =&gt; 1, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [] },                               #1
        { a =&gt; 3, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [{d1=&gt;4, d2=&gt;5}] },                 #2
        { a =&gt; 5, b =&gt; &quot;2&quot;, c =&gt; 3, d =&gt; [{d1=&gt;4, d2=&gt;5}, {d1=&gt;6, d2=&gt;7}] }, #3
    ];
</pre>
<p>&quot;UpdateMulti&quot; can be given a field number in several ways:</p>
<dl> 
<dt>$linear_index_int</dt> 
<dd> <pre>    $box-&gt;UpdateMulti(5, [ 5 =&gt; set =&gt; $val ]) #3: set 6 to $val
    </pre> </dd> 
<dt>an arrayref of [$index_of_folded_subtuple_int, $long_field_name_str_or_index_int]</dt> 
<dd> <pre>    $box-&gt;UpdateMulti(5, [ [1,0]    =&gt; set =&gt; $val ]) #3: set 6 to $val
    $box-&gt;UpdateMulti(5, [ [1,'d1'] =&gt; set =&gt; $val ]) #3: set 6 to $val
    </pre> </dd>
</dl> <h3>utf8</h3>
<p>Utf8 strings are supported very simply. When pushing any data to tarantool (with any query, read or write), the utf8 flag is set off, so all data is pushed as bytestring. When reading response, for fields marked a dollar sign &quot;$&quot; (see &quot;new&quot;) (including such in &quot;LongTuple&quot; tail) utf8 flag is set on. That's all. Validity is on your own.</p> <h2>LICENCE AND COPYRIGHT</h2>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>SEE ALSO</h2>
<ul> <li>&lt;http://tarantool.org&gt;</li> <li>MR::Tarantool::Box::Singleton</li>
</ul>
