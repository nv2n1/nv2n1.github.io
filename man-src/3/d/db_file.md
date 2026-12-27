---
title: "DB_File(3)"
name: "db_file"
section: "3"
letter: "d"
url: "/docs/linux/man/3-db_file/"
description: "DB_File – Perl5 access to Berkeley DB version 1.x"
---

<p>DB_File – Perl5 access to Berkeley DB version 1.x</p> <h2>SYNOPSIS</h2>
<pre><code> use DB_File;
 [$X =] tie %hash,  'DB_File', [$filename, $flags, $mode, $DB_HASH] ;
 [$X =] tie %hash,  'DB_File', $filename, $flags, $mode, $DB_BTREE ;
 [$X =] tie @array, 'DB_File', $filename, $flags, $mode, $DB_RECNO ;
 $status = $X-&gt;del($key [, $flags]) ;
 $status = $X-&gt;put($key, $value [, $flags]) ;
 $status = $X-&gt;get($key, $value [, $flags]) ;
 $status = $X-&gt;seq($key, $value, $flags) ;
 $status = $X-&gt;sync([$flags]) ;
 $status = $X-&gt;fd ;
 # BTREE only
 $count = $X-&gt;get_dup($key) ;
 @list  = $X-&gt;get_dup($key) ;
 %list  = $X-&gt;get_dup($key, 1) ;
 $status = $X-&gt;find_dup($key, $value) ;
 $status = $X-&gt;del_dup($key, $value) ;
 # RECNO only
 $a = $X-&gt;length;
 $a = $X-&gt;pop ;
 $X-&gt;push(list);
 $a = $X-&gt;shift;
 $X-&gt;unshift(list);
 @r = $X-&gt;splice(offset, length, elements);
 # DBM Filters
 $old_filter = $db-&gt;filter_store_key  ( sub { ... } ) ;
 $old_filter = $db-&gt;filter_store_value( sub { ... } ) ;
 $old_filter = $db-&gt;filter_fetch_key  ( sub { ... } ) ;
 $old_filter = $db-&gt;filter_fetch_value( sub { ... } ) ;
 untie %hash ;
 untie @array ;</code></pre><h2>DESCRIPTION</h2>
<p><b>DB_File</b> is a module which allows Perl programs to make use of the facilities provided by Berkeley DB version 1.x (if you have a newer version of DB, see &quot;Using DB_File with Berkeley DB version 2 or greater&quot;). It is assumed that you have a copy of the Berkeley DB manual pages at hand when reading this documentation. The interface defined here mirrors the Berkeley DB interface closely.</p>
<p>Berkeley DB is a C library which provides a consistent interface to a number of database formats. <b>DB_File</b> provides an interface to all three of the database types currently supported by Berkeley DB.</p>
<p>The file types are:</p>
<dl> 
<dt><b>DB_HASH</b></dt> 
<dd>This database type allows arbitrary key/value pairs to be stored in data files. This is equivalent to the functionality provided by other hashing packages like DBM, NDBM, ODBM, GDBM, and SDBM. Remember though, the files created using DB_HASH are not compatible with any of the other packages mentioned. <p>A default hashing algorithm, which will be adequate for most applications, is built into Berkeley DB. If you do need to use your own hashing algorithm it is possible to write your own in Perl and have <b>DB_File</b> use it instead.</p> </dd> 
<dt><b>DB_BTREE</b></dt> 
<dd>The btree format allows arbitrary key/value pairs to be stored in a sorted, balanced binary tree. <p>As with the DB_HASH format, it is possible to provide a user defined Perl routine to perform the comparison of keys. By default, though, the keys are stored in lexical order.</p> </dd> 
<dt><b>DB_RECNO</b></dt> 
<dd>DB_RECNO allows both fixed-length and variable-length flat text files to be manipulated using the same key/value pair interface as in DB_HASH and DB_BTREE. In this case the key will consist of a record (line) number.</dd>
</dl> <h3>Using DB_File with Berkeley DB version 2 or greater</h3>
<p>Although <b>DB_File</b> is intended to be used with Berkeley DB version 1, it can also be used with version 2, 3 or 4. In this case the interface is limited to the functionality provided by Berkeley DB 1.x. Anywhere the version 2 or greater interface differs, <b>DB_File</b> arranges for it to work like version 1. This feature allows <b>DB_File</b> scripts that were built with version 1 to be migrated to version 2 or greater without any changes.</p>
<p>If you want to make use of the new features available in Berkeley DB 2.x or greater, use the Perl module BerkeleyDB &lt;https://metacpan.org/pod/BerkeleyDB&gt; instead.</p>
<p><b>Note:</b> The database file format has changed multiple times in Berkeley DB version 2, 3 and 4. If you cannot recreate your databases, you must dump any existing databases with either the &quot;db_dump&quot; or the &quot;db_dump185&quot; utility that comes with Berkeley DB. Once you have rebuilt DB_File to use Berkeley DB version 2 or greater, your databases can be recreated using &quot;db_load&quot;. Refer to the Berkeley DB documentation for further details.</p>
<p>Please read &quot;COPYRIGHT&quot; before using version 2.x or greater of Berkeley DB with DB_File.</p> <h3>Interface to Berkeley DB</h3>
<p><b>DB_File</b> allows access to Berkeley DB files using the <b>tie()</b> mechanism in Perl 5 (for full details, see &quot;<b>tie()</b>&quot; in perlfunc). This facility allows <b>DB_File</b> to access Berkeley DB files using either an associative array (for DB_HASH &amp; DB_BTREE file types) or an ordinary array (for the DB_RECNO file type).</p>
<p>In addition to the <b>tie()</b> interface, it is also possible to access most of the functions provided in the Berkeley DB API directly. See &quot;THE API INTERFACE&quot;.</p> <h3>Opening a Berkeley DB Database File</h3>
<p>Berkeley DB uses the function <b>dbopen()</b> to open or create a database. Here is the C prototype for <b>dbopen()</b>:</p>

<pre>      DB*
      dbopen (const char * file, int flags, int mode,
              DBTYPE type, const void * openinfo)
</pre>
<p>The parameter &quot;type&quot; is an enumeration which specifies which of the 3 interface methods (DB_HASH, DB_BTREE or DB_RECNO) is to be used. Depending on which of these is actually chosen, the final parameter, <i>openinfo</i> points to a data structure which allows tailoring of the specific interface method.</p>
<p>This interface is handled slightly differently in <b>DB_File</b>. Here is an equivalent call using <b>DB_File</b>:</p>

<pre>        tie %array, 'DB_File', $filename, $flags, $mode, $DB_HASH ;
</pre>
<p>The &quot;filename&quot;, &quot;flags&quot; and &quot;mode&quot; parameters are the direct equivalent of their <b>dbopen()</b> counterparts. The final parameter $DB_HASH performs the function of both the &quot;type&quot; and &quot;openinfo&quot; parameters in <b>dbopen()</b>.</p>
<p>In the example above $DB_HASH is actually a pre-defined reference to a hash object. <b>DB_File</b> has three of these pre-defined references. Apart from $DB_HASH, there is also $DB_BTREE and $DB_RECNO.</p>
<p>The keys allowed in each of these pre-defined references is limited to the names used in the equivalent C structure. So, for example, the $DB_HASH reference will only allow keys called &quot;bsize&quot;, &quot;cachesize&quot;, &quot;ffactor&quot;, &quot;hash&quot;, &quot;lorder&quot; and &quot;nelem&quot;.</p>
<p>To change one of these elements, just assign to it like this:</p>

<pre>        $DB_HASH-&gt;{'cachesize'} = 10000 ;
</pre>
<p>The three predefined variables $DB_HASH, $DB_BTREE and $DB_RECNO are usually adequate for most applications. If you do need to create extra instances of these objects, constructors are available for each file type.</p>
<p>Here are examples of the constructors and the valid options available for DB_HASH, DB_BTREE and DB_RECNO respectively.</p>

<pre>     $a = DB_File::HASHINFO-&gt;new();
     $a-&gt;{'bsize'} ;
     $a-&gt;{'cachesize'} ;
     $a-&gt;{'ffactor'};
     $a-&gt;{'hash'} ;
     $a-&gt;{'lorder'} ;
     $a-&gt;{'nelem'} ;
     $b = DB_File::BTREEINFO-&gt;new();
     $b-&gt;{'flags'} ;
     $b-&gt;{'cachesize'} ;
     $b-&gt;{'maxkeypage'} ;
     $b-&gt;{'minkeypage'} ;
     $b-&gt;{'psize'} ;
     $b-&gt;{'compare'} ;
     $b-&gt;{'prefix'} ;
     $b-&gt;{'lorder'} ;
     $c = DB_File::RECNOINFO-&gt;new();
     $c-&gt;{'bval'} ;
     $c-&gt;{'cachesize'} ;
     $c-&gt;{'psize'} ;
     $c-&gt;{'flags'} ;
     $c-&gt;{'lorder'} ;
     $c-&gt;{'reclen'} ;
     $c-&gt;{'bfname'} ;
</pre>
<p>The values stored in the hashes above are mostly the direct equivalent of their C counterpart. Like their C counterparts, all are set to a default values - that means you don't have to set <i>all</i> of the values when you only want to change one. Here is an example:</p>

<pre>     $a = DB_File::HASHINFO-&gt;new();
     $a-&gt;{'cachesize'} =  12345 ;
     tie %y, 'DB_File', &quot;filename&quot;, $flags, 0777, $a ;
</pre>
<p>A few of the options need extra discussion here. When used, the C equivalent of the keys &quot;hash&quot;, &quot;compare&quot; and &quot;prefix&quot; store pointers to C functions. In <b>DB_File</b> these keys are used to store references to Perl subs. Below are templates for each of the subs:</p>

<pre>    sub hash
    {
        my ($data) = @_ ;
        ...
        # return the hash value for $data
        return $hash ;
    }
    sub compare
    {
        my ($key, $key2) = @_ ;
        ...
        # return  0 if $key1 eq $key2
        #        -1 if $key1 lt $key2
        #         1 if $key1 gt $key2
        return (-1 , 0 or 1) ;
    }
    sub prefix
    {
        my ($key, $key2) = @_ ;
        ...
        # return number of bytes of $key2 which are
        # necessary to determine that it is greater than $key1
        return $bytes ;
    }
</pre>
<p>See &quot;Changing the BTREE sort order&quot; for an example of using the &quot;compare&quot; template.</p>
<p>If you are using the DB_RECNO interface and you intend making use of &quot;bval&quot;, you should check out &quot;The 'bval' Option&quot;.</p> <h3>Default Parameters</h3>
<p>It is possible to omit some or all of the final 4 parameters in the call to &quot;tie&quot; and let them take default values. As DB_HASH is the most common file format used, the call:</p>

<pre>    tie %A, &quot;DB_File&quot;, &quot;filename&quot; ;
</pre>
<p>is equivalent to:</p>

<pre>    tie %A, &quot;DB_File&quot;, &quot;filename&quot;, O_CREAT|O_RDWR, 0666, $DB_HASH ;
</pre>
<p>It is also possible to omit the filename parameter as well, so the call:</p>

<pre>    tie %A, &quot;DB_File&quot; ;
</pre>
<p>is equivalent to:</p>

<pre>    tie %A, &quot;DB_File&quot;, undef, O_CREAT|O_RDWR, 0666, $DB_HASH ;
</pre>
<p>See &quot;In Memory Databases&quot; for a discussion on the use of &quot;undef&quot; in place of a filename.</p> <h3>In Memory Databases</h3>
<p>Berkeley DB allows the creation of in-memory databases by using NULL (that is, a &quot;(char *)0&quot; in C) in place of the filename. <b>DB_File</b> uses &quot;undef&quot; instead of NULL to provide this functionality.</p> <h2>DB_HASH</h2>
<p>The DB_HASH file format is probably the most commonly used of the three file formats that <b>DB_File</b> supports. It is also very straightforward to use.</p> <h3>A Simple Example</h3>
<p>This example shows how to create a database, add key/value pairs to the database, delete keys/value pairs and finally how to enumerate the contents of the database.</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    our (%h, $k, $v) ;
    unlink &quot;fruit&quot; ;
    tie %h, &quot;DB_File&quot;, &quot;fruit&quot;, O_RDWR|O_CREAT, 0666, $DB_HASH
        or die &quot;Cannot open file 'fruit': $!\n&quot;;
    # Add a few key/value pairs to the file
    $h{&quot;apple&quot;} = &quot;red&quot; ;
    $h{&quot;orange&quot;} = &quot;orange&quot; ;
    $h{&quot;banana&quot;} = &quot;yellow&quot; ;
    $h{&quot;tomato&quot;} = &quot;red&quot; ;
    # Check for existence of a key
    print &quot;Banana Exists\n\n&quot; if $h{&quot;banana&quot;} ;
    # Delete a key/value pair.
    delete $h{&quot;apple&quot;} ;
    # print the contents of the file
    while (($k, $v) = each %h)
      { print &quot;$k -&gt; $v\n&quot; }
    untie %h ;
</pre>
<p>here is the output:</p>

<pre>    Banana Exists
    orange -&gt; orange
    tomato -&gt; red
    banana -&gt; yellow
</pre>
<p>Note that the like ordinary associative arrays, the order of the keys retrieved is in an apparently random order.</p> <h2>DB_BTREE</h2>
<p>The DB_BTREE format is useful when you want to store data in a given order. By default the keys will be stored in lexical order, but as you will see from the example shown in the next section, it is very easy to define your own sorting function.</p> <h3>Changing the BTREE sort order</h3>
<p>This script shows how to override the default sorting algorithm that BTREE uses. Instead of using the normal lexical ordering, a case insensitive compare function will be used.</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my %h ;
    sub Compare
    {
        my ($key1, $key2) = @_ ;
        &quot;\L$key1&quot; cmp &quot;\L$key2&quot; ;
    }
    # specify the Perl sub that will do the comparison
    $DB_BTREE-&gt;{'compare'} = \&amp;Compare ;
    unlink &quot;tree&quot; ;
    tie %h, &quot;DB_File&quot;, &quot;tree&quot;, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open file 'tree': $!\n&quot; ;
    # Add a key/value pair to the file
    $h{'Wall'} = 'Larry' ;
    $h{'Smith'} = 'John' ;
    $h{'mouse'} = 'mickey' ;
    $h{'duck'}  = 'donald' ;
    # Delete
    delete $h{&quot;duck&quot;} ;
    # Cycle through the keys printing them in order.
    # Note it is not necessary to sort the keys as
    # the btree will have kept them in order automatically.
    foreach (keys %h)
      { print &quot;$_\n&quot; }
    untie %h ;
</pre>
<p>Here is the output from the code above.</p>

<pre>    mouse
    Smith
    Wall
</pre>
<p>There are a few point to bear in mind if you want to change the ordering in a BTREE database:</p>
<dl> 
<dt>1.</dt> 
<dd>The new compare function must be specified when you create the database.</dd> 
<dt>2.</dt> 
<dd>You cannot change the ordering once the database has been created. Thus you must use the same compare function every time you access the database.</dd> 
<dt>3.</dt> 
<dd>Duplicate keys are entirely defined by the comparison function. In the case-insensitive example above, the keys: 'KEY' and 'key' would be considered duplicates, and assigning to the second one would overwrite the first. If duplicates are allowed for (with the R_DUP flag discussed below), only a single copy of duplicate keys is stored in the database --- so (again with example above) assigning three values to the keys: 'KEY', 'Key', and 'key' would leave just the first key: 'KEY' in the database with three values. For some situations this results in information loss, so care should be taken to provide fully qualified comparison functions when necessary. For example, the above comparison routine could be modified to additionally compare case-sensitively if two keys are equal in the case insensitive comparison:  <pre>    sub compare {
        my($key1, $key2) = @_;
        lc $key1 cmp lc $key2 ||
        $key1 cmp $key2;
    }
    </pre> <p>And now you will only have duplicates when the keys themselves are truly the same. (note: in versions of the db library prior to about November 1996, such duplicate keys were retained so it was possible to recover the original keys in sets of keys that compared as equal).</p> </dd>
</dl> <h3>Handling Duplicate Keys</h3>
<p>The BTREE file type optionally allows a single key to be associated with an arbitrary number of values. This option is enabled by setting the flags element of $DB_BTREE to R_DUP when creating the database.</p>
<p>There are some difficulties in using the tied hash interface if you want to manipulate a BTREE database with duplicate keys. Consider this code:</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my ($filename, %h) ;
    $filename = &quot;tree&quot; ;
    unlink $filename ;
    # Enable duplicate records
    $DB_BTREE-&gt;{'flags'} = R_DUP ;
    tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    # Add some key/value pairs to the file
    $h{'Wall'} = 'Larry' ;
    $h{'Wall'} = 'Brick' ; # Note the duplicate key
    $h{'Wall'} = 'Brick' ; # Note the duplicate key and value
    $h{'Smith'} = 'John' ;
    $h{'mouse'} = 'mickey' ;
    # iterate through the associative array
    # and print each key/value pair.
    foreach (sort keys %h)
      { print &quot;$_  -&gt; $h{$_}\n&quot; }
    untie %h ;
</pre>
<p>Here is the output:</p>

<pre>    Smith   -&gt; John
    Wall    -&gt; Larry
    Wall    -&gt; Larry
    Wall    -&gt; Larry
    mouse   -&gt; mickey
</pre>
<p>As you can see 3 records have been successfully created with key &quot;Wall&quot; - the only thing is, when they are retrieved from the database they <i>seem</i> to have the same value, namely &quot;Larry&quot;. The problem is caused by the way that the associative array interface works. Basically, when the associative array interface is used to fetch the value associated with a given key, it will only ever retrieve the first value.</p>
<p>Although it may not be immediately obvious from the code above, the associative array interface can be used to write values with duplicate keys, but it cannot be used to read them back from the database.</p>
<p>The way to get around this problem is to use the Berkeley DB API method called &quot;seq&quot;. This method allows sequential access to key/value pairs. See &quot;THE API INTERFACE&quot; for details of both the &quot;seq&quot; method and the API in general.</p>
<p>Here is the script above rewritten using the &quot;seq&quot; API method.</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my ($filename, $x, %h, $status, $key, $value) ;
    $filename = &quot;tree&quot; ;
    unlink $filename ;
    # Enable duplicate records
    $DB_BTREE-&gt;{'flags'} = R_DUP ;
    $x = tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    # Add some key/value pairs to the file
    $h{'Wall'} = 'Larry' ;
    $h{'Wall'} = 'Brick' ; # Note the duplicate key
    $h{'Wall'} = 'Brick' ; # Note the duplicate key and value
    $h{'Smith'} = 'John' ;
    $h{'mouse'} = 'mickey' ;
    # iterate through the btree using seq
    # and print each key/value pair.
    $key = $value = 0 ;
    for ($status = $x-&gt;seq($key, $value, R_FIRST) ;
         $status == 0 ;
         $status = $x-&gt;seq($key, $value, R_NEXT) )
      {  print &quot;$key -&gt; $value\n&quot; }
    undef $x ;
    untie %h ;
</pre>
<p>that prints:</p>

<pre>    Smith   -&gt; John
    Wall    -&gt; Brick
    Wall    -&gt; Brick
    Wall    -&gt; Larry
    mouse   -&gt; mickey
</pre>
<p>This time we have got all the key/value pairs, including the multiple values associated with the key &quot;Wall&quot;.</p>
<p>To make life easier when dealing with duplicate keys, <b>DB_File</b> comes with a few utility methods.</p> <h3>The <b>get_dup()</b> Method</h3>
<p>The &quot;get_dup&quot; method assists in reading duplicate values from BTREE databases. The method can take the following forms:</p>

<pre>    $count = $x-&gt;get_dup($key) ;
    @list  = $x-&gt;get_dup($key) ;
    %list  = $x-&gt;get_dup($key, 1) ;
</pre>
<p>In a scalar context the method returns the number of values associated with the key, $key.</p>
<p>In list context, it returns all the values which match $key. Note that the values will be returned in an apparently random order.</p>
<p>In list context, if the second parameter is present and evaluates TRUE, the method returns an associative array. The keys of the associative array correspond to the values that matched in the BTREE and the values of the array are a count of the number of times that particular value occurred in the BTREE.</p>
<p>So assuming the database created above, we can use &quot;get_dup&quot; like this:</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my ($filename, $x, %h) ;
    $filename = &quot;tree&quot; ;
    # Enable duplicate records
    $DB_BTREE-&gt;{'flags'} = R_DUP ;
    $x = tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    my $cnt  = $x-&gt;get_dup(&quot;Wall&quot;) ;
    print &quot;Wall occurred $cnt times\n&quot; ;
    my %hash = $x-&gt;get_dup(&quot;Wall&quot;, 1) ;
    print &quot;Larry is there\n&quot; if $hash{'Larry'} ;
    print &quot;There are $hash{'Brick'} Brick Walls\n&quot; ;
    my @list = sort $x-&gt;get_dup(&quot;Wall&quot;) ;
    print &quot;Wall =&gt;      [@list]\n&quot; ;
    @list = $x-&gt;get_dup(&quot;Smith&quot;) ;
    print &quot;Smith =&gt;     [@list]\n&quot; ;
    @list = $x-&gt;get_dup(&quot;Dog&quot;) ;
    print &quot;Dog =&gt;       [@list]\n&quot; ;
</pre>
<p>and it will print:</p>

<pre>    Wall occurred 3 times
    Larry is there
    There are 2 Brick Walls
    Wall =&gt;     [Brick Brick Larry]
    Smith =&gt;    [John]
    Dog =&gt;      []
</pre> <h3>The <b>find_dup()</b> Method</h3>
<pre>    $status = $X-&gt;find_dup($key, $value) ;
</pre>
<p>This method checks for the existence of a specific key/value pair. If the pair exists, the cursor is left pointing to the pair and the method returns 0. Otherwise the method returns a non-zero value.</p>
<p>Assuming the database from the previous example:</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my ($filename, $x, %h, $found) ;
    $filename = &quot;tree&quot; ;
    # Enable duplicate records
    $DB_BTREE-&gt;{'flags'} = R_DUP ;
    $x = tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    $found = ( $x-&gt;find_dup(&quot;Wall&quot;, &quot;Larry&quot;) == 0 ? &quot;&quot; : &quot;not&quot;) ;
    print &quot;Larry Wall is $found there\n&quot; ;
    $found = ( $x-&gt;find_dup(&quot;Wall&quot;, &quot;Harry&quot;) == 0 ? &quot;&quot; : &quot;not&quot;) ;
    print &quot;Harry Wall is $found there\n&quot; ;
    undef $x ;
    untie %h ;
</pre>
<p>prints this</p>

<pre>    Larry Wall is  there
    Harry Wall is not there
</pre> <h3>The <b>del_dup()</b> Method</h3>
<pre>    $status = $X-&gt;del_dup($key, $value) ;
</pre>
<p>This method deletes a specific key/value pair. It returns 0 if they exist and have been deleted successfully. Otherwise the method returns a non-zero value.</p>
<p>Again assuming the existence of the &quot;tree&quot; database</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my ($filename, $x, %h, $found) ;
    $filename = &quot;tree&quot; ;
    # Enable duplicate records
    $DB_BTREE-&gt;{'flags'} = R_DUP ;
    $x = tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    $x-&gt;del_dup(&quot;Wall&quot;, &quot;Larry&quot;) ;
    $found = ( $x-&gt;find_dup(&quot;Wall&quot;, &quot;Larry&quot;) == 0 ? &quot;&quot; : &quot;not&quot;) ;
    print &quot;Larry Wall is $found there\n&quot; ;
    undef $x ;
    untie %h ;
</pre>
<p>prints this</p>

<pre>    Larry Wall is not there
</pre> <h3>Matching Partial Keys</h3>
<p>The BTREE interface has a feature which allows partial keys to be matched. This functionality is <i>only</i> available when the &quot;seq&quot; method is used along with the R_CURSOR flag.</p>

<pre>    $x-&gt;seq($key, $value, R_CURSOR) ;
</pre>
<p>Here is the relevant quote from the dbopen man page where it defines the use of the R_CURSOR flag with seq:</p>

<pre>    Note, for the DB_BTREE access method, the returned key is not
    necessarily an exact match for the specified key. The returned key
    is the smallest key greater than or equal to the specified key,
    permitting partial key matches and range searches.
</pre>
<p>In the example script below, the &quot;match&quot; sub uses this feature to find and print the first matching key/value pair given a partial key.</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    use Fcntl ;
    my ($filename, $x, %h, $st, $key, $value) ;
    sub match
    {
        my $key = shift ;
        my $value = 0;
        my $orig_key = $key ;
        $x-&gt;seq($key, $value, R_CURSOR) ;
        print &quot;$orig_key\t-&gt; $key\t-&gt; $value\n&quot; ;
    }
    $filename = &quot;tree&quot; ;
    unlink $filename ;
    $x = tie %h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_BTREE
        or die &quot;Cannot open $filename: $!\n&quot;;
    # Add some key/value pairs to the file
    $h{'mouse'} = 'mickey' ;
    $h{'Wall'} = 'Larry' ;
    $h{'Walls'} = 'Brick' ;
    $h{'Smith'} = 'John' ;
    $key = $value = 0 ;
    print &quot;IN ORDER\n&quot; ;
    for ($st = $x-&gt;seq($key, $value, R_FIRST) ;
         $st == 0 ;
         $st = $x-&gt;seq($key, $value, R_NEXT) )
      {  print &quot;$key    -&gt; $value\n&quot; }
    print &quot;\nPARTIAL MATCH\n&quot; ;
    match &quot;Wa&quot; ;
    match &quot;A&quot; ;
    match &quot;a&quot; ;
    undef $x ;
    untie %h ;
</pre>
<p>Here is the output:</p>

<pre>    IN ORDER
    Smith -&gt; John
    Wall  -&gt; Larry
    Walls -&gt; Brick
    mouse -&gt; mickey
    PARTIAL MATCH
    Wa -&gt; Wall  -&gt; Larry
    A  -&gt; Smith -&gt; John
    a  -&gt; mouse -&gt; mickey
</pre> <h2>DB_RECNO</h2>
<p>DB_RECNO provides an interface to flat text files. Both variable and fixed length records are supported.</p>
<p>In order to make RECNO more compatible with Perl, the array offset for all RECNO arrays begins at 0 rather than 1 as in Berkeley DB.</p>
<p>As with normal Perl arrays, a RECNO array can be accessed using negative indexes. The index -1 refers to the last element of the array, -2 the second last, and so on. Attempting to access an element before the start of the array will raise a fatal run-time error.</p> <h3>The 'bval' Option</h3>
<p>The operation of the bval option warrants some discussion. Here is the definition of bval from the Berkeley DB 1.85 recno manual page:</p>

<pre>    The delimiting byte to be used to mark  the  end  of  a
    record for variable-length records, and the pad charac-
    ter for fixed-length records.  If no  value  is  speci-
    fied,  newlines  (``\n'')  are  used to mark the end of
    variable-length records and  fixed-length  records  are
    padded with spaces.
</pre>
<p>The second sentence is wrong. In actual fact bval will only default to &quot;\n&quot; when the openinfo parameter in dbopen is NULL. If a non-NULL openinfo parameter is used at all, the value that happens to be in bval will be used. That means you always have to specify bval when making use of any of the options in the openinfo parameter. This documentation error will be fixed in the next release of Berkeley DB.</p>
<p>That clarifies the situation with regards Berkeley DB itself. What about <b>DB_File</b>? Well, the behavior defined in the quote above is quite useful, so <b>DB_File</b> conforms to it.</p>
<p>That means that you can specify other options (e.g. cachesize) and still have bval default to &quot;\n&quot; for variable length records, and space for fixed length records.</p>
<p>Also note that the bval option only allows you to specify a single byte as a delimiter.</p> <h3>A Simple Example</h3>
<p>Here is a simple example that uses RECNO (if you are using a version of Perl earlier than 5.004_57 this example won't work -- see &quot;Extra RECNO Methods&quot; for a workaround).</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my $filename = &quot;text&quot; ;
    unlink $filename ;
    my @h ;
    tie @h, &quot;DB_File&quot;, $filename, O_RDWR|O_CREAT, 0666, $DB_RECNO
        or die &quot;Cannot open file 'text': $!\n&quot; ;
    # Add a few key/value pairs to the file
    $h[0] = &quot;orange&quot; ;
    $h[1] = &quot;blue&quot; ;
    $h[2] = &quot;yellow&quot; ;
    push @h, &quot;green&quot;, &quot;black&quot; ;
    my $elements = scalar @h ;
    print &quot;The array contains $elements entries\n&quot; ;
    my $last = pop @h ;
    print &quot;popped $last\n&quot; ;
    unshift @h, &quot;white&quot; ;
    my $first = shift @h ;
    print &quot;shifted $first\n&quot; ;
    # Check for existence of a key
    print &quot;Element 1 Exists with value $h[1]\n&quot; if $h[1] ;
    # use a negative index
    print &quot;The last element is $h[-1]\n&quot; ;
    print &quot;The 2nd last element is $h[-2]\n&quot; ;
    untie @h ;
</pre>
<p>Here is the output from the script:</p>

<pre>    The array contains 5 entries
    popped black
    shifted white
    Element 1 Exists with value blue
    The last element is green
    The 2nd last element is yellow
</pre> <h3>Extra RECNO Methods</h3>
<p>If you are using a version of Perl earlier than 5.004_57, the tied array interface is quite limited. In the example script above &quot;push&quot;, &quot;pop&quot;, &quot;shift&quot;, &quot;unshift&quot; or determining the array length will not work with a tied array.</p>
<p>To make the interface more useful for older versions of Perl, a number of methods are supplied with <b>DB_File</b> to simulate the missing array operations. All these methods are accessed via the object returned from the tie call.</p>
<p>Here are the methods:</p>
<dl> 
<dt><b>$X</b><b>-&gt;push(list) ;</b></dt> 
<dd>Pushes the elements of &quot;list&quot; to the end of the array.</dd> 
<dt><b>$value</b><b> = </b><b>$X</b><b>-&gt;pop ;</b></dt> 
<dd>Removes and returns the last element of the array.</dd> 
<dt><b>$X</b><b>-&gt;shift</b></dt> 
<dd>Removes and returns the first element of the array.</dd> 
<dt><b>$X</b><b>-&gt;unshift(list) ;</b></dt> 
<dd>Pushes the elements of &quot;list&quot; to the start of the array.</dd> 
<dt><b>$X</b><b>-&gt;length</b></dt> 
<dd>Returns the number of elements in the array.</dd> 
<dt><b>$X</b><b>-&gt;splice(offset, length, elements);</b></dt> 
<dd>Returns a splice of the array.</dd>
</dl> <h3>Another Example</h3>
<p>Here is a more complete example that makes use of some of the methods described above. It also makes use of the API interface directly (see &quot;THE API INTERFACE&quot;).</p>

<pre>    use warnings ;
    use strict ;
    my (@h, $H, $file, $i) ;
    use DB_File ;
    use Fcntl ;
    $file = &quot;text&quot; ;
    unlink $file ;
    $H = tie @h, &quot;DB_File&quot;, $file, O_RDWR|O_CREAT, 0666, $DB_RECNO
        or die &quot;Cannot open file $file: $!\n&quot; ;
    # first create a text file to play with
    $h[0] = &quot;zero&quot; ;
    $h[1] = &quot;one&quot; ;
    $h[2] = &quot;two&quot; ;
    $h[3] = &quot;three&quot; ;
    $h[4] = &quot;four&quot; ;
    # Print the records in order.
    #
    # The length method is needed here because evaluating a tied
    # array in a scalar context does not return the number of
    # elements in the array.
    print &quot;\nORIGINAL\n&quot; ;
    foreach $i (0 .. $H-&gt;length - 1) {
        print &quot;$i: $h[$i]\n&quot; ;
    }
    # use the push &amp; pop methods
    $a = $H-&gt;pop ;
    $H-&gt;push(&quot;last&quot;) ;
    print &quot;\nThe last record was [$a]\n&quot; ;
    # and the shift &amp; unshift methods
    $a = $H-&gt;shift ;
    $H-&gt;unshift(&quot;first&quot;) ;
    print &quot;The first record was [$a]\n&quot; ;
    # Use the API to add a new record after record 2.
    $i = 2 ;
    $H-&gt;put($i, &quot;Newbie&quot;, R_IAFTER) ;
    # and a new record before record 1.
    $i = 1 ;
    $H-&gt;put($i, &quot;New One&quot;, R_IBEFORE) ;
    # delete record 3
    $H-&gt;del(3) ;
    # now print the records in reverse order
    print &quot;\nREVERSE\n&quot; ;
    for ($i = $H-&gt;length - 1 ; $i &gt;= 0 ; -- $i)
      { print &quot;$i: $h[$i]\n&quot; }
    # same again, but use the API functions instead
    print &quot;\nREVERSE again\n&quot; ;
    my ($s, $k, $v)  = (0, 0, 0) ;
    for ($s = $H-&gt;seq($k, $v, R_LAST) ;
             $s == 0 ;
             $s = $H-&gt;seq($k, $v, R_PREV))
      { print &quot;$k: $v\n&quot; }
    undef $H ;
    untie @h ;
</pre>
<p>and this is what it outputs:</p>

<pre>    ORIGINAL
    0: zero
    1: one
    2: two
    3: three
    4: four
    The last record was [four]
    The first record was [zero]
    REVERSE
    5: last
    4: three
    3: Newbie
    2: one
    1: New One
    0: first
    REVERSE again
    5: last
    4: three
    3: Newbie
    2: one
    1: New One
    0: first
</pre>
<p>Notes:</p>
<dl> 
<dt>1.</dt> 
<dd>Rather than iterating through the array, @h like this:  <pre>    foreach $i (@h)
    </pre> <p>it is necessary to use either this:</p>  <pre>    foreach $i (0 .. $H-&gt;length - 1)
    </pre> <p>or this:</p>  <pre>    for ($a = $H-&gt;get($k, $v, R_FIRST) ;
         $a == 0 ;
         $a = $H-&gt;get($k, $v, R_NEXT) )
    </pre> </dd> 
<dt>2.</dt> 
<dd>Notice that both times the &quot;put&quot; method was used the record index was specified using a variable, $i, rather than the literal value itself. This is because &quot;put&quot; will return the record number of the inserted line via that parameter.</dd>
</dl> <h2>THE API INTERFACE</h2>
<p>As well as accessing Berkeley DB using a tied hash or array, it is also possible to make direct use of most of the API functions defined in the Berkeley DB documentation.</p>
<p>To do this you need to store a copy of the object returned from the tie.</p>

<pre>        $db = tie %hash, &quot;DB_File&quot;, &quot;filename&quot; ;
</pre>
<p>Once you have done that, you can access the Berkeley DB API functions as <b>DB_File</b> methods directly like this:</p>

<pre>        $db-&gt;put($key, $value, R_NOOVERWRITE) ;
</pre>
<p><b>Important:</b> If you have saved a copy of the object returned from &quot;tie&quot;, the underlying database file will <i>not</i> be closed until both the tied variable is untied and all copies of the saved object are destroyed.</p>

<pre>    use DB_File ;
    $db = tie %hash, &quot;DB_File&quot;, &quot;filename&quot;
        or die &quot;Cannot tie filename: $!&quot; ;
    ...
    undef $db ;
    untie %hash ;
</pre>
<p>See &quot;The <b>untie()</b> Gotcha&quot; for more details.</p>
<p>All the functions defined in dbopen are available except for <b>close()</b> and <b>dbopen()</b> itself. The <b>DB_File</b> method interface to the supported functions have been implemented to mirror the way Berkeley DB works whenever possible. In particular note that:</p>
<ul> <li>The methods return a status value. All return 0 on success. All return -1 to signify an error and set $! to the exact error code. The return code 1 generally (but not always) means that the key specified did not exist in the database. <p>Other return codes are defined. See below and in the Berkeley DB documentation for details. The Berkeley DB documentation should be used as the definitive source.</p> </li> <li>Whenever a Berkeley DB function returns data via one of its parameters, the equivalent <b>DB_File</b> method does exactly the same.</li> <li>If you are careful, it is possible to mix API calls with the tied hash/array interface in the same piece of code. Although only a few of the methods used to implement the tied interface currently make use of the cursor, you should always assume that the cursor has been changed any time the tied hash/array interface is used. As an example, this code will probably not do what you expect:  <pre>    $X = tie %x, 'DB_File', $filename, O_RDWR|O_CREAT, 0777, $DB_BTREE
        or die &quot;Cannot tie $filename: $!&quot; ;
    # Get the first key/value pair and set  the cursor
    $X-&gt;seq($key, $value, R_FIRST) ;
    # this line will modify the cursor
    $count = scalar keys %x ;
    # Get the second key/value pair.
    # oops, it didn't, it got the last key/value pair!
    $X-&gt;seq($key, $value, R_NEXT) ;
    </pre> <p>The code above can be rearranged to get around the problem, like this:</p>  <pre>    $X = tie %x, 'DB_File', $filename, O_RDWR|O_CREAT, 0777, $DB_BTREE
        or die &quot;Cannot tie $filename: $!&quot; ;
    # this line will modify the cursor
    $count = scalar keys %x ;
    # Get the first key/value pair and set  the cursor
    $X-&gt;seq($key, $value, R_FIRST) ;
    # Get the second key/value pair.
    # worked this time.
    $X-&gt;seq($key, $value, R_NEXT) ;
    </pre> </li>
</ul>
<p>All the constants defined in dbopen for use in the flags parameters in the methods defined below are also available. Refer to the Berkeley DB documentation for the precise meaning of the flags values.</p>
<p>Below is a list of the methods available.</p>
<dl> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;get($key, </b><b>$value</b><b> [, </b><b>$flags</b><b>]) ;</b></dt> 
<dd>Given a key ($key) this method reads the value associated with it from the database. The value read from the database is returned in the $value parameter. <p>If the key does not exist the method returns 1.</p> <p>No flags are currently defined for this method.</p> </dd> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;put($key, </b><b>$value</b><b> [, </b><b>$flags</b><b>]) ;</b></dt> 
<dd>Stores the key/value pair in the database. <p>If you use either the R_IAFTER or R_IBEFORE flags, the $key parameter will have the record number of the inserted key/value pair set.</p> <p>Valid flags are R_CURSOR, R_IAFTER, R_IBEFORE, R_NOOVERWRITE and R_SETCURSOR.</p> </dd> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;del($key [, </b><b>$flags</b><b>]) ;</b></dt> 
<dd>Removes all key/value pairs with key $key from the database. <p>A return code of 1 means that the requested key was not in the database.</p> <p>R_CURSOR is the only valid flag at present.</p> </dd> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;fd ;</b></dt> 
<dd>Returns the file descriptor for the underlying database. <p>See &quot;Locking: The Trouble with fd&quot; for an explanation for why you should not use &quot;fd&quot; to lock your database.</p> </dd> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;seq($key, </b><b>$value</b><b>, </b><b>$flags</b><b>) ;</b></dt> 
<dd>This interface allows sequential retrieval from the database. See dbopen for full details. <p>Both the $key and $value parameters will be set to the key/value pair read from the database.</p> <p>The flags parameter is mandatory. The valid flag values are R_CURSOR, R_FIRST, R_LAST, R_NEXT and R_PREV.</p> </dd> 
<dt><b>$status</b><b> = </b><b>$X</b><b>-&gt;sync([$flags]) ;</b></dt> 
<dd>Flushes any cached buffers to disk. <p>R_RECNOSYNC is the only valid flag at present.</p> </dd>
</dl> <h2>DBM FILTERS</h2>
<p>A DBM Filter is a piece of code that is be used when you <i>always</i> want to make the same transformation to all keys and/or values in a DBM database. An example is when you need to encode your data in UTF-8 before writing to the database and then decode the UTF-8 when reading from the database file.</p>
<p>There are two ways to use a DBM Filter.</p>
<dl> 
<dt>1.</dt> 
<dd>Using the low-level API defined below.</dd> 
<dt>2.</dt> 
<dd>Using the DBM_Filter module. This module hides the complexity of the API defined below and comes with a number of &quot;canned&quot; filters that cover some of the common use-cases.</dd>
</dl>
<p>Use of the DBM_Filter module is recommended.</p> <h3>DBM Filter Low-level API</h3>
<p>There are four methods associated with DBM Filters. All work identically, and each is used to install (or uninstall) a single DBM Filter. Each expects a single parameter, namely a reference to a sub. The only difference between them is the place that the filter is installed.</p>
<p>To summarise:</p>
<dl> 
<dt><b>filter_store_key</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you write a key to a DBM database.</dd> 
<dt><b>filter_store_value</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you write a value to a DBM database.</dd> 
<dt><b>filter_fetch_key</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you read a key from a DBM database.</dd> 
<dt><b>filter_fetch_value</b></dt> 
<dd>If a filter has been installed with this method, it will be invoked every time you read a value from a DBM database.</dd>
</dl>
<p>You can use any combination of the methods, from none, to all four.</p>
<p>All filter methods return the existing filter, if present, or &quot;undef&quot; in not.</p>
<p>To delete a filter pass &quot;undef&quot; to it.</p> <h3>The Filter</h3>
<p>When each filter is called by Perl, a local copy of $_ will contain the key or value to be filtered. Filtering is achieved by modifying the contents of $_. The return code from the filter is ignored.</p> <h3>An Example -- the NULL termination problem.</h3>
<p>Consider the following scenario. You have a DBM database that you need to share with a third-party C application. The C application assumes that <i>all</i> keys and values are NULL terminated. Unfortunately when Perl writes to DBM databases it doesn't use NULL termination, so your Perl application will have to manage NULL termination itself. When you write to the database you will have to use something like this:</p>

<pre>    $hash{&quot;$key\0&quot;} = &quot;$value\0&quot; ;
</pre>
<p>Similarly the NULL needs to be taken into account when you are considering the length of existing keys/values.</p>
<p>It would be much better if you could ignore the NULL terminations issue in the main application code and have a mechanism that automatically added the terminating NULL to all keys and values whenever you write to the database and have them removed when you read from the database. As I'm sure you have already guessed, this is a problem that DBM Filters can fix very easily.</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my %hash ;
    my $filename = &quot;filt&quot; ;
    unlink $filename ;
    my $db = tie %hash, 'DB_File', $filename, O_CREAT|O_RDWR, 0666, $DB_HASH
      or die &quot;Cannot open $filename: $!\n&quot; ;
    # Install DBM Filters
    $db-&gt;filter_fetch_key  ( sub { s/\0$//    } ) ;
    $db-&gt;filter_store_key  ( sub { $_ .= &quot;\0&quot; } ) ;
    $db-&gt;filter_fetch_value( sub { s/\0$//    } ) ;
    $db-&gt;filter_store_value( sub { $_ .= &quot;\0&quot; } ) ;
    $hash{&quot;abc&quot;} = &quot;def&quot; ;
    my $a = $hash{&quot;ABC&quot;} ;
    # ...
    undef $db ;
    untie %hash ;
</pre>
<p>Hopefully the contents of each of the filters should be self-explanatory. Both &quot;fetch&quot; filters remove the terminating NULL, and both &quot;store&quot; filters add a terminating NULL.</p> <h3>Another Example -- Key is a C int.</h3>
<p>Here is another real-life example. By default, whenever Perl writes to a DBM database it always writes the key and value as strings. So when you use this:</p>

<pre>    $hash{12345} = &quot;something&quot; ;
</pre>
<p>the key 12345 will get stored in the DBM database as the 5 byte string &quot;12345&quot;. If you actually want the key to be stored in the DBM database as a C int, you will have to use &quot;pack&quot; when writing, and &quot;unpack&quot; when reading.</p>
<p>Here is a DBM Filter that does it:</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my %hash ;
    my $filename = &quot;filt&quot; ;
    unlink $filename ;
    my $db = tie %hash, 'DB_File', $filename, O_CREAT|O_RDWR, 0666, $DB_HASH
      or die &quot;Cannot open $filename: $!\n&quot; ;
    $db-&gt;filter_fetch_key  ( sub { $_ = unpack(&quot;i&quot;, $_) } ) ;
    $db-&gt;filter_store_key  ( sub { $_ = pack (&quot;i&quot;, $_) } ) ;
    $hash{123} = &quot;def&quot; ;
    # ...
    undef $db ;
    untie %hash ;
</pre>
<p>This time only two filters have been used -- we only need to manipulate the contents of the key, so it wasn't necessary to install any value filters.</p> <h2>HINTS AND TIPS</h2> <h3>Locking: The Trouble with fd</h3>
<p>Until version 1.72 of this module, the recommended technique for locking <b>DB_File</b> databases was to flock the filehandle returned from the &quot;fd&quot; function. Unfortunately this technique has been shown to be fundamentally flawed (Kudos to David Harris for tracking this down). Use it at your own peril!</p>
<p>The locking technique went like this.</p>

<pre>    $db = tie(%db, 'DB_File', 'foo.db', O_CREAT|O_RDWR, 0644)
        || die &quot;dbcreat foo.db $!&quot;;
    $fd = $db-&gt;fd;
    open(DB_FH, &quot;+&lt;&amp;=$fd&quot;) || die &quot;dup $!&quot;;
    flock (DB_FH, LOCK_EX) || die &quot;flock: $!&quot;;
    ...
    $db{&quot;Tom&quot;} = &quot;Jerry&quot; ;
    ...
    flock(DB_FH, LOCK_UN);
    undef $db;
    untie %db;
    close(DB_FH);
</pre>
<p>In simple terms, this is what happens:</p>
<dl> 
<dt>1.</dt> 
<dd>Use &quot;tie&quot; to open the database.</dd> 
<dt>2.</dt> 
<dd>Lock the database with fd &amp; flock.</dd> 
<dt>3.</dt> 
<dd>Read &amp; Write to the database.</dd> 
<dt>4.</dt> 
<dd>Unlock and close the database.</dd>
</dl>
<p>Here is the crux of the problem. A side-effect of opening the <b>DB_File</b> database in step 2 is that an initial block from the database will get read from disk and cached in memory.</p>
<p>To see why this is a problem, consider what can happen when two processes, say &quot;A&quot; and &quot;B&quot;, both want to update the same <b>DB_File</b> database using the locking steps outlined above. Assume process &quot;A&quot; has already opened the database and has a write lock, but it hasn't actually updated the database yet (it has finished step 2, but not started step 3 yet). Now process &quot;B&quot; tries to open the same database - step 1 will succeed, but it will block on step 2 until process &quot;A&quot; releases the lock. The important thing to notice here is that at this point in time both processes will have cached identical initial blocks from the database.</p>
<p>Now process &quot;A&quot; updates the database and happens to change some of the data held in the initial buffer. Process &quot;A&quot; terminates, flushing all cached data to disk and releasing the database lock. At this point the database on disk will correctly reflect the changes made by process &quot;A&quot;.</p>
<p>With the lock released, process &quot;B&quot; can now continue. It also updates the database and unfortunately it too modifies the data that was in its initial buffer. Once that data gets flushed to disk it will overwrite some/all of the changes process &quot;A&quot; made to the database.</p>
<p>The result of this scenario is at best a database that doesn't contain what you expect. At worst the database will corrupt.</p>
<p>The above won't happen every time competing process update the same <b>DB_File</b> database, but it does illustrate why the technique should not be used.</p> <h3>Safe ways to lock a database</h3>
<p>Starting with version 2.x, Berkeley DB has internal support for locking. The companion module to this one, BerkeleyDB &lt;https://metacpan.org/pod/BerkeleyDB&gt;, provides an interface to this locking functionality. If you are serious about locking Berkeley DB databases, I strongly recommend using BerkeleyDB &lt;https://metacpan.org/pod/BerkeleyDB&gt;.</p>
<p>If using BerkeleyDB &lt;https://metacpan.org/pod/BerkeleyDB&gt; isn't an option, there are a number of modules available on CPAN that can be used to implement locking. Each one implements locking differently and has different goals in mind. It is therefore worth knowing the difference, so that you can pick the right one for your application. Here are the three locking wrappers:</p>
<dl> 
<dt><b>Tie::DB_Lock</b></dt> 
<dd>A <b>DB_File</b> wrapper which creates copies of the database file for read access, so that you have a kind of a multiversioning concurrent read system. However, updates are still serial. Use for databases where reads may be lengthy and consistency problems may occur.</dd> 
<dt><b>Tie::DB_LockFile</b></dt> 
<dd>A <b>DB_File</b> wrapper that has the ability to lock and unlock the database while it is being used. Avoids the tie-before-flock problem by simply re-tie-ing the database when you get or drop a lock. Because of the flexibility in dropping and re-acquiring the lock in the middle of a session, this can be massaged into a system that will work with long updates and/or reads if the application follows the hints in the POD documentation.</dd> 
<dt><b>DB_File::Lock</b></dt> 
<dd>An extremely lightweight <b>DB_File</b> wrapper that simply flocks a lockfile before tie-ing the database and drops the lock after the untie. Allows one to use the same lockfile for multiple databases to avoid deadlock problems, if desired. Use for databases where updates are reads are quick and simple flock locking semantics are enough.</dd>
</dl> <h3>Sharing Databases With C Applications</h3>
<p>There is no technical reason why a Berkeley DB database cannot be shared by both a Perl and a C application.</p>
<p>The vast majority of problems that are reported in this area boil down to the fact that C strings are NULL terminated, whilst Perl strings are not. See &quot;DBM FILTERS&quot; for a generic way to work around this problem.</p>
<p>Here is a real example. Netscape 2.0 keeps a record of the locations you visit along with the time you last visited them in a DB_HASH database. This is usually stored in the file <i>~/.netscape/history.db</i>. The key field in the database is the location string and the value field is the time the location was last visited stored as a 4 byte binary value.</p>
<p>If you haven't already guessed, the location string is stored with a terminating NULL. This means you need to be careful when accessing the database.</p>
<p>Here is a snippet of code that is loosely based on Tom Christiansen's <i>ggh</i> script (available from your nearest CPAN archive in <i>authors/id/TOMC/scripts/nshist.gz</i>).</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    use Fcntl ;
    my ($dotdir, $HISTORY, %hist_db, $href, $binary_time, $date) ;
    $dotdir = $ENV{HOME} || $ENV{LOGNAME};
    $HISTORY = &quot;$dotdir/.netscape/history.db&quot;;
    tie %hist_db, 'DB_File', $HISTORY
        or die &quot;Cannot open $HISTORY: $!\n&quot; ;;
    # Dump the complete database
    while ( ($href, $binary_time) = each %hist_db ) {
        # remove the terminating NULL
        $href =~ s/\x00$// ;
        # convert the binary time into a user friendly string
        $date = localtime unpack(&quot;V&quot;, $binary_time);
        print &quot;$date $href\n&quot; ;
    }
    # check for the existence of a specific key
    # remember to add the NULL
    if ( $binary_time = $hist_db{&quot;http://mox.perl.com/\x00&quot;} ) {
        $date = localtime unpack(&quot;V&quot;, $binary_time) ;
        print &quot;Last visited mox.perl.com on $date\n&quot; ;
    }
    else {
        print &quot;Never visited mox.perl.com\n&quot;
    }
    untie %hist_db ;
</pre> <h3>The <b>untie()</b> Gotcha</h3>
<p>If you make use of the Berkeley DB API, it is <i>very</i> strongly recommended that you read &quot;The untie Gotcha&quot; in perltie.</p>
<p>Even if you don't currently make use of the API interface, it is still worth reading it.</p>
<p>Here is an example which illustrates the problem from a <b>DB_File</b> perspective:</p>

<pre>    use DB_File ;
    use Fcntl ;
    my %x ;
    my $X ;
    $X = tie %x, 'DB_File', 'tst.fil' , O_RDWR|O_TRUNC
        or die &quot;Cannot tie first time: $!&quot; ;
    $x{123} = 456 ;
    untie %x ;
    tie %x, 'DB_File', 'tst.fil' , O_RDWR|O_CREAT
        or die &quot;Cannot tie second time: $!&quot; ;
    untie %x ;
</pre>
<p>When run, the script will produce this error message:</p>

<pre>    Cannot tie second time: Invalid argument at bad.file line 14.
</pre>
<p>Although the error message above refers to the second <b>tie()</b> statement in the script, the source of the problem is really with the <b>untie()</b> statement that precedes it.</p>
<p>Having read perltie you will probably have already guessed that the error is caused by the extra copy of the tied object stored in $X. If you haven't, then the problem boils down to the fact that the <b>DB_File</b> destructor, DESTROY, will not be called until <i>all</i> references to the tied object are destroyed. Both the tied variable, %x, and $X above hold a reference to the object. The call to <b>untie()</b> will destroy the first, but $X still holds a valid reference, so the destructor will not get called and the database file <i>tst.fil</i> will remain open. The fact that Berkeley DB then reports the attempt to open a database that is already open via the catch-all &quot;Invalid argument&quot; doesn't help.</p>
<p>If you run the script with the &quot;-w&quot; flag the error message becomes:</p>

<pre>    untie attempted while 1 inner references still exist at bad.file line 12.
    Cannot tie second time: Invalid argument at bad.file line 14.
</pre>
<p>which pinpoints the real problem. Finally the script can now be modified to fix the original problem by destroying the API object before the untie:</p>

<pre>    ...
    $x{123} = 456 ;
    undef $X ;
    untie %x ;
    $X = tie %x, 'DB_File', 'tst.fil' , O_RDWR|O_CREAT
    ...
</pre> <h2>COMMON QUESTIONS</h2> <h3>Why is there Perl source in my database?</h3>
<p>If you look at the contents of a database file created by DB_File, there can sometimes be part of a Perl script included in it.</p>
<p>This happens because Berkeley DB uses dynamic memory to allocate buffers which will subsequently be written to the database file. Being dynamic, the memory could have been used for anything before DB malloced it. As Berkeley DB doesn't clear the memory once it has been allocated, the unused portions will contain random junk. In the case where a Perl script gets written to the database, the random junk will correspond to an area of dynamic memory that happened to be used during the compilation of the script.</p>
<p>Unless you don't like the possibility of there being part of your Perl scripts embedded in a database file, this is nothing to worry about.</p> <h3>How do I store complex data structures with DB_File?</h3>
<p>Although <b>DB_File</b> cannot do this directly, there is a module which can layer transparently over <b>DB_File</b> to accomplish this feat.</p>
<p>Check out the MLDBM module, available on CPAN in the directory <i>modules/by-module/MLDBM</i>.</p> <h3>What does &quot;wide character in subroutine entry&quot; mean?</h3>
<p>You will usually get this message if you are working with UTF-8 data and want to read/write it from/to a Berkeley DB database file.</p>
<p>The easist way to deal with this issue is to use the pre-defined &quot;utf8&quot; <b>DBM_Filter</b> (see DBM_Filter) that was designed to deal with this situation.</p>
<p>The example below shows what you need if <i>both</i> the key and value are expected to be in UTF-8.</p>

<pre>    use DB_File;
    use DBM_Filter;
    my $db = tie %h, 'DB_File', '/tmp/try.db', O_CREAT|O_RDWR, 0666, $DB_BTREE;
    $db-&gt;Filter_Key_Push('utf8');
    $db-&gt;Filter_Value_Push('utf8');
    my $key = &quot;\N{LATIN SMALL LETTER A WITH ACUTE}&quot;;
    my $value = &quot;\N{LATIN SMALL LETTER E WITH ACUTE}&quot;;
    $h{ $key } = $value;
</pre> <h3>What does &quot;Invalid Argument&quot; mean?</h3>
<p>You will get this error message when one of the parameters in the &quot;tie&quot; call is wrong. Unfortunately there are quite a few parameters to get wrong, so it can be difficult to figure out which one it is.</p>
<p>Here are a couple of possibilities:</p>
<dl> 
<dt>1.</dt> 
<dd>Attempting to reopen a database without closing it.</dd> 
<dt>2.</dt> 
<dd>Using the O_WRONLY flag.</dd>
</dl> <h3>What does &quot;Bareword 'DB_File' not allowed&quot; mean?</h3>
<p>You will encounter this particular error message when you have the &quot;strict 'subs'&quot; pragma (or the full strict pragma) in your script. Consider this script:</p>

<pre>    use warnings ;
    use strict ;
    use DB_File ;
    my %x ;
    tie %x, DB_File, &quot;filename&quot; ;
</pre>
<p>Running it produces the error in question:</p>

<pre>    Bareword &quot;DB_File&quot; not allowed while &quot;strict subs&quot; in use
</pre>
<p>To get around the error, place the word &quot;DB_File&quot; in either single or double quotes, like this:</p>

<pre>    tie %x, &quot;DB_File&quot;, &quot;filename&quot; ;
</pre>
<p>Although it might seem like a real pain, it is really worth the effort of having a &quot;use strict&quot; in all your scripts.</p> <h2>REFERENCES</h2>
<p>Articles that are either about <b>DB_File</b> or make use of it.</p>
<dl> 
<dt>1.</dt> 
<dd><i>Full-Text Searching in Perl</i>, Tim Kientzle (tkientzle@ddj.com), Dr. Dobb's Journal, Issue 295, January 1999, pp 34-41</dd>
</dl> <h2>HISTORY</h2>
<p>Moved to the Changes file.</p> <h2>BUGS</h2>
<p>Some older versions of Berkeley DB had problems with fixed length records using the RECNO file format. This problem has been fixed since version 1.85 of Berkeley DB.</p>
<p>I am sure there are bugs in the code. If you do find any, or can suggest any enhancements, I would welcome your comments.</p> <h2>SUPPORT</h2>
<p>General feedback/questions/bug reports should be sent to &lt;https://github.com/pmqs/DB_File/issues&gt; (preferred) or &lt;https://rt.cpan.org/Public/Dist/Display.html?Name=DB_File&gt;.</p> <h2>AVAILABILITY</h2>
<p><b>DB_File</b> comes with the standard Perl source distribution. Look in the directory <i>ext/DB_File</i>. Given the amount of time between releases of Perl the version that ships with Perl is quite likely to be out of date, so the most recent version can always be found on CPAN (see &quot;CPAN&quot; in perlmodlib for details), in the directory <i>modules/by-module/DB_File</i>.</p>
<p><b>DB_File</b> is designed to work with any version of Berkeley DB, but is limited to the functionality provided by version 1. If you want to make use of the new features available in Berkeley DB 2.x, or greater, use the Perl module BerkeleyDB &lt;https://metacpan.org/pod/BerkeleyDB&gt; instead.</p>
<p>The official web site for Berkeley DB is &lt;http://www.oracle.com/technology/products/berkeley-db/db/index.html&gt;. All versions of Berkeley DB are available there.</p>
<p>Alternatively, Berkeley DB version 1 is available at your nearest CPAN archive in <i>src/misc/db.1.85.tar.gz</i>.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1995-2023 Paul Marquess. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>Although <b>DB_File</b> is covered by the Perl license, the library it makes use of, namely Berkeley DB, is not. Berkeley DB has its own copyright and its own license. See AGPL &lt;https://www.oracle.com/downloads/licenses/berkeleydb-oslicense.html&gt; for more details. Please take the time to read the Berkeley DB license and decide how it impacts your use of this Perl module.</p> <h2>SEE ALSO</h2>
<p>perl, <b><a href="/docs/linux/man/3-dbopen/">dbopen</a></b>(3), <b><a href="/docs/linux/man/3-hash/">hash</a></b>(3), <b><a href="/docs/linux/man/3-recno/">recno</a></b>(3), <b><a href="/docs/linux/man/3-btree/">btree</a></b>(3), perldbmfilter, DBM_Filter</p> <h2>AUTHOR</h2>
<p>The DB_File interface was written by Paul Marquess &lt;pmqs@cpan.org&gt;.</p>
