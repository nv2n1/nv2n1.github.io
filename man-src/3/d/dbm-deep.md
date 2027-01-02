---
title: "DBM::Deep(3)"
name: "dbm-deep"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbm-deep/"
description: "DBM::Deep – A pure perl multi-level hash/array DBM that supports transactions"
---

<p>DBM::Deep – A pure perl multi-level hash/array DBM that supports transactions</p> <h2>SYNOPSIS</h2>
<pre><code>  use DBM::Deep;
  my $db = DBM::Deep-&gt;new( "foo.db" );
  $db-&gt;{key} = 'value';
  print $db-&gt;{key};
  $db-&gt;put('key' =&gt; 'value');
  print $db-&gt;get('key');
  # true multi-level support
  $db-&gt;{my_complex} = [
      'hello', { perl =&gt; 'rules' },
      42, 99,
  ];
  $db-&gt;begin_work;
  # Do stuff here
  $db-&gt;rollback;
  $db-&gt;commit;
  tie my %db, 'DBM::Deep', 'foo.db';
  $db{key} = 'value';
  print $db{key};
  tied(%db)-&gt;put('key' =&gt; 'value');
  print tied(%db)-&gt;get('key');</code></pre><h2>DESCRIPTION</h2>
<p>A unique flat-file database module, written in pure perl. True multi-level hash/array support (unlike MLDBM, which is faked), hybrid OO / <b>tie()</b> interface, cross-platform FTPable files, ACID transactions, and is quite fast. Can handle millions of keys and unlimited levels without significant slow-down. Written from the ground-up in pure perl -- this is NOT a wrapper around a C-based DBM. Out-of-the-box compatibility with Unix, Mac OS X and Windows.</p> <h2>VERSION DIFFERENCES</h2>
<p><b>NOTE</b>: 2.0000 introduces Unicode support in the File back end. This necessitates a change in the file format. The version 1.0003 format is still supported, though, so we have added a <b>db_version()</b> method. If you are using a database in the old format, you will have to upgrade it to get Unicode support.</p>
<p><b>NOTE</b>: 1.0020 introduces different engines which are backed by different types of storage. There is the original storage (called 'File') and a database storage (called 'DBI'). q.v. &quot;PLUGINS&quot; for more information.</p>
<p><b>NOTE</b>: 1.0000 has significant file format differences from prior versions. There is a backwards-compatibility layer at &quot;utils/upgrade_db.pl&quot;. Files created by 1.0000 or higher are <b>NOT</b> compatible with scripts using prior versions.</p> <h2>PLUGINS</h2>
<p>DBM::Deep is a wrapper around different storage engines. These are:</p> <h3>File</h3>
<p>This is the traditional storage engine, storing the data to a custom file format. The parameters accepted are:</p>
<ul> <li>file <p>Filename of the DB file to link the handle to. You can pass a full absolute filesystem path, partial path, or a plain filename if the file is in the current working directory. This is a required parameter (though q.v. fh).</p> </li> <li>fh <p>If you want, you can pass in the fh instead of the file. This is most useful for doing something like:</p>  <pre>  my $db = DBM::Deep-&gt;new( { fh =&gt; \*DATA } );
    </pre> <p>You are responsible for making sure that the fh has been opened appropriately for your needs. If you open it read-only and attempt to write, an exception will be thrown. If you open it write-only or append-only, an exception will be thrown immediately as DBM::Deep needs to read from the fh.</p> </li> <li>file_offset <p>This is the offset within the file that the DBM::Deep db starts. Most of the time, you will not need to set this. However, it's there if you want it.</p> <p>If you pass in fh and do not set this, it will be set appropriately.</p> </li> <li>locking <p>Specifies whether locking is to be enabled. DBM::Deep uses Perl's <b>flock()</b> function to lock the database in exclusive mode for writes, and shared mode for reads. Pass any true value to enable. This affects the base DB handle <i>and any child hashes or arrays</i> that use the same DB file. This is an optional parameter, and defaults to 1 (enabled). See &quot;LOCKING&quot; below for more.</p> </li>
</ul>
<p>When you open an existing database file, the version of the database format will stay the same. But if you are creating a new file, it will be in the latest format.</p> <h3>DBI</h3>
<p>This is a storage engine that stores the data in a relational database. Funnily enough, this engine doesn't work with transactions (yet) as InnoDB doesn't do what DBM::Deep needs it to do.</p>
<p>The parameters accepted are:</p>
<ul> <li>dbh <p>This is a DBH that's already been opened with &quot;connect&quot; in DBI.</p> </li> <li>dbi <p>This is a hashref containing:</p> </li>
</ul> <ul> <li>dsn</li> <li>username</li> <li>password</li> <li>connect_args</li>
</ul> <p>These correspond to the 4 parameters &quot;connect&quot; in DBI takes.</p> <p><b>NOTE</b>: This has only been tested with MySQL and SQLite (with disappointing results). I plan on extending this to work with PostgreSQL in the near future. Oracle, Sybase, and other engines will come later.</p> <h3>Planned engines</h3>
<p>There are plans to extend this functionality to (at least) the following:</p>
<ul> <li>BDB (and other hash engines like memcached)</li> <li>NoSQL engines (such as Tokyo Cabinet)</li> <li>DBIx::Class (and other ORMs)</li>
</ul> <h2>SETUP</h2>
<p>Construction can be done OO-style (which is the recommended way), or using Perl's <b>tie()</b> function. Both are examined here.</p> <h3>OO Construction</h3>
<p>The recommended way to construct a DBM::Deep object is to use the <b>new()</b> method, which gets you a blessed <i>and</i> tied hash (or array) reference.</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
</pre>
<p>This opens a new database handle, mapped to the file &quot;foo.db&quot;. If this file does not exist, it will automatically be created. DB files are opened in &quot;r+&quot; (read/write) mode, and the type of object returned is a hash, unless otherwise specified (see &quot;Options&quot; below).</p>
<p>You can pass a number of options to the constructor to specify things like locking, autoflush, etc. This is done by passing an inline hash (or hashref):</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file      =&gt; &quot;foo.db&quot;,
      locking   =&gt; 1,
      autoflush =&gt; 1
  );
</pre>
<p>Notice that the filename is now specified <i>inside</i> the hash with the &quot;file&quot; parameter, as opposed to being the sole argument to the constructor. This is required if any options are specified. See &quot;Options&quot; below for the complete list.</p>
<p>You can also start with an array instead of a hash. For this, you must specify the &quot;type&quot; parameter:</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo.db&quot;,
      type =&gt; DBM::Deep-&gt;TYPE_ARRAY
  );
</pre>
<p><b>Note:</b> Specifying the &quot;type&quot; parameter only takes effect when beginning a new DB file. If you create a DBM::Deep object with an existing file, the &quot;type&quot; will be loaded from the file header, and an error will be thrown if the wrong type is passed in.</p> <h3>Tie Construction</h3>
<p>Alternately, you can create a DBM::Deep handle by using Perl's built-in <b>tie()</b> function. The object returned from <b>tie()</b> can be used to call methods, such as <b>lock()</b> and <b>unlock()</b>. (That object can be retrieved from the tied variable at any time using <b>tied()</b> - please see perltie for more info.)</p>

<pre>  my %hash;
  my $db = tie %hash, &quot;DBM::Deep&quot;, &quot;foo.db&quot;;
  my @array;
  my $db = tie @array, &quot;DBM::Deep&quot;, &quot;bar.db&quot;;
</pre>
<p>As with the OO constructor, you can replace the DB filename parameter with a hash containing one or more options (see &quot;Options&quot; just below for the complete list).</p>

<pre>  tie %hash, &quot;DBM::Deep&quot;, {
      file =&gt; &quot;foo.db&quot;,
      locking =&gt; 1,
      autoflush =&gt; 1
  };
</pre> <h3>Options</h3>
<p>There are a number of options that can be passed in when constructing your DBM::Deep objects. These apply to both the OO- and tie- based approaches.</p>
<dl> 
<dt>•</dt> 
<dd>type <p>This parameter specifies what type of object to create, a hash or array. Use one of these two constants:</p> </dd>
</dl> <ul> <li>&quot;DBM::Deep-&gt;TYPE_HASH&quot;</li> <li>&quot;DBM::Deep-&gt;TYPE_ARRAY&quot;</li>
</ul> <p>This only takes effect when beginning a new file. This is an optional parameter, and defaults to &quot;DBM::Deep-&gt;TYPE_HASH&quot;.</p> <ul> <li>autoflush <p>Specifies whether autoflush is to be enabled on the underlying filehandle. This obviously slows down write operations, but is required if you may have multiple processes accessing the same DB file (also consider enable <i>locking</i>). Pass any true value to enable. This is an optional parameter, and defaults to 1 (enabled).</p> </li> <li>filter_* <p>See &quot;FILTERS&quot; below.</p> </li>
</ul>
<p>The following parameters may be specified in the constructor the first time the datafile is created. However, they will be stored in the header of the file and cannot be overridden by subsequent openings of the file - the values will be set from the values stored in the datafile's header.</p>
<ul> <li>num_txns <p>This is the number of transactions that can be running at one time. The default is one - the HEAD. The minimum is one and the maximum is 255. The more transactions, the larger and quicker the datafile grows.</p> <p>Simple access to a database, regardless of how many processes are doing it, already counts as one transaction (the HEAD). So, if you want, say, 5 processes to be able to call begin_work at the same time, &quot;num_txns&quot; must be at least 6.</p> <p>See &quot;TRANSACTIONS&quot; below.</p> </li> <li>max_buckets <p>This is the number of entries that can be added before a reindexing. The larger this number is made, the larger a file gets, but the better performance you will have. The default and minimum number this can be is 16. The maximum is 256, but more than 64 isn't recommended.</p> </li> <li>data_sector_size <p>This is the size in bytes of a given data sector. Data sectors will chain, so a value of any size can be stored. However, chaining is expensive in terms of time. Setting this value to something close to the expected common length of your scalars will improve your performance. If it is too small, your file will have a lot of chaining. If it is too large, your file will have a lot of dead space in it.</p> <p>The default for this is 64 bytes. The minimum value is 32 and the maximum is 256 bytes.</p> <p><b>Note:</b> There are between 6 and 10 bytes taken up in each data sector for bookkeeping. (It's 4 + the number of bytes in your &quot;pack_size&quot;.) This is included within the data_sector_size, thus the effective value is 6-10 bytes less than what you specified.</p> <p><b>Another note:</b> If your strings contain any characters beyond the byte range, they will be encoded as UTF-8 before being stored in the file. This will make all non-ASCII characters take up more than one byte each.</p> </li> <li>pack_size <p>This is the size of the file pointer used throughout the file. The valid values are:</p> </li>
</ul> <ul> <li>small <p>This uses 2-byte offsets, allowing for a maximum file size of 65 KB.</p> </li> <li>medium (default) <p>This uses 4-byte offsets, allowing for a maximum file size of 4 GB.</p> </li> <li>large <p>This uses 8-byte offsets, allowing for a maximum file size of 16 XB (exabytes). This can only be enabled if your Perl is compiled for 64-bit.</p> </li>
</ul> <p>See &quot;LARGEFILE SUPPORT&quot; for more information.</p> <dl> 
<dt>•</dt> 
<dd>external_refs <p>This is a boolean option. When enabled, it allows external references to database entries to hold on to those entries, even when they are deleted.</p> <p>To illustrate, if you retrieve a hash (or array) reference from the database,</p>  <pre>  $foo_hash = $db-&gt;{foo};
    </pre> <p>the hash reference is still tied to the database. So if you</p>  <pre>  delete $db-&gt;{foo};
    </pre> <p>$foo_hash will point to a location in the DB that is no longer valid (we call this a stale reference). So if you try to retrieve the data from $foo_hash,</p>  <pre>  for(keys %$foo_hash) {
    </pre> <p>you will get an error.</p> <p>The &quot;external_refs&quot; option causes $foo_hash to 'hang on' to the DB entry, so it will not be deleted from the database if there is still a reference to it in a running program. It will be deleted, instead, when the $foo_hash variable no longer exists, or is overwritten.</p> <p>This has the potential to cause database bloat if your program crashes, so it is not enabled by default. (See also the &quot;export&quot; method for an alternative workaround.)</p> </dd>
</dl> <h2>TIE INTERFACE</h2>
<p>With DBM::Deep you can access your databases using Perl's standard hash/array syntax. Because all DBM::Deep objects are <i>tied</i> to hashes or arrays, you can treat them as such (but see &quot;external_refs&quot;, above, and &quot;Stale References&quot;, below). DBM::Deep will intercept all reads/writes and direct them to the right place -- the DB file. This has nothing to do with the &quot;Tie Construction&quot; section above. This simply tells you how to use DBM::Deep using regular hashes and arrays, rather than calling functions like &quot;get()&quot; and &quot;put()&quot; (although those work too). It is entirely up to you how to want to access your databases.</p> <h3>Hashes</h3>
<p>You can treat any DBM::Deep object like a normal Perl hash reference. Add keys, or even nested hashes (or arrays) using standard Perl syntax:</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  $db-&gt;{mykey} = &quot;myvalue&quot;;
  $db-&gt;{myhash} = {};
  $db-&gt;{myhash}-&gt;{subkey} = &quot;subvalue&quot;;
  print $db-&gt;{myhash}-&gt;{subkey} . &quot;\n&quot;;
</pre>
<p>You can even step through hash keys using the normal Perl &quot;keys()&quot; function:</p>

<pre>  foreach my $key (keys %$db) {
      print &quot;$key: &quot; . $db-&gt;{$key} . &quot;\n&quot;;
  }
</pre>
<p>Remember that Perl's &quot;keys()&quot; function extracts <i>every</i> key from the hash and pushes them onto an array, all before the loop even begins. If you have an extremely large hash, this may exhaust Perl's memory. Instead, consider using Perl's &quot;each()&quot; function, which pulls keys/values one at a time, using very little memory:</p>

<pre>  while (my ($key, $value) = each %$db) {
      print &quot;$key: $value\n&quot;;
  }
</pre>
<p>Please note that when using &quot;each()&quot;, you should always pass a direct hash reference, not a lookup. Meaning, you should <b>never</b> do this:</p>

<pre>  # NEVER DO THIS
  while (my ($key, $value) = each %{$db-&gt;{foo}}) { # BAD
</pre>
<p>This causes an infinite loop, because for each iteration, Perl is calling <b>FETCH()</b> on the $db handle, resulting in a &quot;new&quot; hash for foo every time, so it effectively keeps returning the first key over and over again. Instead, assign a temporary variable to &quot;$db-&gt;{foo}&quot;, then pass that to <b>each()</b>.</p> <h3>Arrays</h3>
<p>As with hashes, you can treat any DBM::Deep object like a normal Perl array reference. This includes inserting, removing and manipulating elements, and the &quot;push()&quot;, &quot;pop()&quot;, &quot;shift()&quot;, &quot;unshift()&quot; and &quot;splice()&quot; functions. The object must have first been created using type &quot;DBM::Deep-&gt;TYPE_ARRAY&quot;, or simply be a nested array reference inside a hash. Example:</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo-array.db&quot;,
      type =&gt; DBM::Deep-&gt;TYPE_ARRAY
  );
  $db-&gt;[0] = &quot;foo&quot;;
  push @$db, &quot;bar&quot;, &quot;baz&quot;;
  unshift @$db, &quot;bah&quot;;
  my $last_elem   = pop @$db;   # baz
  my $first_elem  = shift @$db; # bah
  my $second_elem = $db-&gt;[1];   # bar
  my $num_elements = scalar @$db;
</pre> <h2>OO INTERFACE</h2>
<p>In addition to the <i></i><b><i>tie()</i></b><i></i> interface, you can also use a standard OO interface to manipulate all aspects of DBM::Deep databases. Each type of object (hash or array) has its own methods, but both types share the following common methods: &quot;put()&quot;, &quot;get()&quot;, &quot;exists()&quot;, &quot;delete()&quot; and &quot;clear()&quot;. &quot;fetch()&quot; and &quot;store()&quot; are aliases to &quot;put()&quot; and &quot;get()&quot;, respectively.</p>
<ul> <li><b>new()</b> / <b>clone()</b> <p>These are the constructor and copy-functions.</p> </li> <li><b>put()</b> / <b>store()</b> <p>Stores a new hash key/value pair, or sets an array element value. Takes two arguments, the hash key or array index, and the new value. The value can be a scalar, hash ref or array ref. Returns true on success, false on failure.</p>  <pre>  $db-&gt;put(&quot;foo&quot;, &quot;bar&quot;); # for hashes
  $db-&gt;put(1, &quot;bar&quot;); # for arrays
    </pre> </li> <li><b>get()</b> / <b>fetch()</b> <p>Fetches the value of a hash key or array element. Takes one argument: the hash key or array index. Returns a scalar, hash ref or array ref, depending on the data type stored.</p>  <pre>  my $value = $db-&gt;get(&quot;foo&quot;); # for hashes
  my $value = $db-&gt;get(1); # for arrays
    </pre> </li> <li><b>exists()</b> <p>Checks if a hash key or array index exists. Takes one argument: the hash key or array index. Returns true if it exists, false if not.</p>  <pre>  if ($db-&gt;exists(&quot;foo&quot;)) { print &quot;yay!\n&quot;; } # for hashes
  if ($db-&gt;exists(1)) { print &quot;yay!\n&quot;; } # for arrays
    </pre> </li> <li><b>delete()</b> <p>Deletes one hash key/value pair or array element. Takes one argument: the hash key or array index. Returns the data that the element used to contain (just like Perl's &quot;delete&quot; function), which is &quot;undef&quot; if it did not exist. For arrays, the remaining elements located after the deleted element are NOT moved over. The deleted element is essentially just undefined, which is exactly how Perl's internal arrays work.</p>  <pre>  $db-&gt;delete(&quot;foo&quot;); # for hashes
  $db-&gt;delete(1); # for arrays
    </pre> </li> <li><b>clear()</b> <p>Deletes <b>all</b> hash keys or array elements. Takes no arguments. No return value.</p>  <pre>  $db-&gt;clear(); # hashes or arrays
    </pre> </li> <li><b>lock()</b> / <b>unlock()</b> / <b>lock_exclusive()</b> / <b>lock_shared()</b> <p>q.v. &quot;LOCKING&quot; for more info.</p> </li> <li><b>optimize()</b> <p>This will compress the datafile so that it takes up as little space as possible. There is a freespace manager so that when space is freed up, it is used before extending the size of the datafile. But, that freespace just sits in the datafile unless &quot;optimize()&quot; is called.</p> <p>&quot;optimize&quot; basically copies everything into a new database, so, if it is in version 1.0003 format, it will be upgraded.</p> </li> <li><b>import()</b> <p>Unlike simple assignment, &quot;import()&quot; does not tie the right-hand side. Instead, a copy of your data is put into the DB. &quot;import()&quot; takes either an arrayref (if your DB is an array) or a hashref (if your DB is a hash). &quot;import()&quot; will die if anything else is passed in.</p> </li> <li><b>export()</b> <p>This returns a complete copy of the data structure at the point you do the export. This copy is in RAM, not on disk like the DB is.</p> </li> <li><b>begin_work()</b> / <b>commit()</b> / <b>rollback()</b> <p>These are the transactional functions. &quot;TRANSACTIONS&quot; for more information.</p> </li> <li>supports( $option ) <p>This returns a boolean indicating whether this instance of DBM::Deep supports that feature. $option can be one of:</p> </li>
</ul> <ul> <li>transactions</li> <li>unicode</li>
</ul> 
<dl> 
<dt>•</dt> 
<dd><b>db_version()</b> <p>This returns the version of the database format that the current database is in. This is specified as the earliest version of DBM::Deep that supports it.</p> <p>For the File back end, this will be 1.0003 or 2.</p> <p>For the DBI back end, it is currently always 1.0020.</p> </dd>
</dl> <h3>Hashes</h3>
<p>For hashes, DBM::Deep supports all the common methods described above, and the following additional methods: &quot;first_key()&quot; and &quot;next_key()&quot;.</p>
<ul> <li><b>first_key()</b> <p>Returns the &quot;first&quot; key in the hash. As with built-in Perl hashes, keys are fetched in an undefined order (which appears random). Takes no arguments, returns the key as a scalar value.</p>  <pre>  my $key = $db-&gt;first_key();
    </pre> </li> <li><b>next_key()</b> <p>Returns the &quot;next&quot; key in the hash, given the previous one as the sole argument. Returns undef if there are no more keys to be fetched.</p>  <pre>  $key = $db-&gt;next_key($key);
    </pre> </li>
</ul>
<p>Here are some examples of using hashes:</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  $db-&gt;put(&quot;foo&quot;, &quot;bar&quot;);
  print &quot;foo: &quot; . $db-&gt;get(&quot;foo&quot;) . &quot;\n&quot;;
  $db-&gt;put(&quot;baz&quot;, {}); # new child hash ref
  $db-&gt;get(&quot;baz&quot;)-&gt;put(&quot;buz&quot;, &quot;biz&quot;);
  print &quot;buz: &quot; . $db-&gt;get(&quot;baz&quot;)-&gt;get(&quot;buz&quot;) . &quot;\n&quot;;
  my $key = $db-&gt;first_key();
  while ($key) {
      print &quot;$key: &quot; . $db-&gt;get($key) . &quot;\n&quot;;
      $key = $db-&gt;next_key($key);
  }
  if ($db-&gt;exists(&quot;foo&quot;)) { $db-&gt;delete(&quot;foo&quot;); }
</pre> <h3>Arrays</h3>
<p>For arrays, DBM::Deep supports all the common methods described above, and the following additional methods: &quot;length()&quot;, &quot;push()&quot;, &quot;pop()&quot;, &quot;shift()&quot;, &quot;unshift()&quot; and &quot;splice()&quot;.</p>
<ul> <li><b>length()</b> <p>Returns the number of elements in the array. Takes no arguments.</p>  <pre>  my $len = $db-&gt;length();
    </pre> </li> <li><b>push()</b> <p>Adds one or more elements onto the end of the array. Accepts scalars, hash refs or array refs. No return value.</p>  <pre>  $db-&gt;push(&quot;foo&quot;, &quot;bar&quot;, {});
    </pre> </li> <li><b>pop()</b> <p>Fetches the last element in the array, and deletes it. Takes no arguments. Returns undef if array is empty. Returns the element value.</p>  <pre>  my $elem = $db-&gt;pop();
    </pre> </li> <li><b>shift()</b> <p>Fetches the first element in the array, deletes it, then shifts all the remaining elements over to take up the space. Returns the element value. This method is not recommended with large arrays -- see &quot;Large Arrays&quot; below for details.</p>  <pre>  my $elem = $db-&gt;shift();
    </pre> </li> <li><b>unshift()</b> <p>Inserts one or more elements onto the beginning of the array, shifting all existing elements over to make room. Accepts scalars, hash refs or array refs. No return value. This method is not recommended with large arrays -- see &lt;Large Arrays&gt; below for details.</p>  <pre>  $db-&gt;unshift(&quot;foo&quot;, &quot;bar&quot;, {});
    </pre> </li> <li><b>splice()</b> <p>Performs exactly like Perl's built-in function of the same name. See &quot;splice&quot; in perlfunc for usage -- it is too complicated to document here. This method is not recommended with large arrays -- see &quot;Large Arrays&quot; below for details.</p> </li>
</ul>
<p>Here are some examples of using arrays:</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo.db&quot;,
      type =&gt; DBM::Deep-&gt;TYPE_ARRAY
  );
  $db-&gt;push(&quot;bar&quot;, &quot;baz&quot;);
  $db-&gt;unshift(&quot;foo&quot;);
  $db-&gt;put(3, &quot;buz&quot;);
  my $len = $db-&gt;length();
  print &quot;length: $len\n&quot;; # 4
  for (my $k=0; $k&lt;$len; $k++) {
      print &quot;$k: &quot; . $db-&gt;get($k) . &quot;\n&quot;;
  }
  $db-&gt;splice(1, 2, &quot;biz&quot;, &quot;baf&quot;);
  while (my $elem = shift @$db) {
      print &quot;shifted: $elem\n&quot;;
  }
</pre> <h2>LOCKING</h2>
<p>Enable or disable automatic file locking by passing a boolean value to the &quot;locking&quot; parameter when constructing your DBM::Deep object (see &quot;SETUP&quot; above).</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo.db&quot;,
      locking =&gt; 1
  );
</pre>
<p>This causes DBM::Deep to &quot;flock()&quot; the underlying filehandle with exclusive mode for writes, and shared mode for reads. This is required if you have multiple processes accessing the same database file, to avoid file corruption. Please note that &quot;flock()&quot; does NOT work for files over NFS. See &quot;DB over NFS&quot; below for more.</p> <h3>Explicit Locking</h3>
<p>You can explicitly lock a database, so it remains locked for multiple actions. This is done by calling the &quot;lock_exclusive()&quot; method (for when you want to write) or the &quot;lock_shared()&quot; method (for when you want to read). This is particularly useful for things like counters, where the current value needs to be fetched, then incremented, then stored again.</p>

<pre>  $db-&gt;lock_exclusive();
  my $counter = $db-&gt;get(&quot;counter&quot;);
  $counter++;
  $db-&gt;put(&quot;counter&quot;, $counter);
  $db-&gt;unlock();
  # or...
  $db-&gt;lock_exclusive();
  $db-&gt;{counter}++;
  $db-&gt;unlock();
</pre> <h3>Win32/Cygwin</h3>
<p>Due to Win32 actually enforcing the read-only status of a shared lock, all locks on Win32 and cygwin are exclusive. This is because of how autovivification currently works. Hopefully, this will go away in a future release.</p> <h2>IMPORTING/EXPORTING</h2>
<p>You can import existing complex structures by calling the &quot;import()&quot; method, and export an entire database into an in-memory structure using the &quot;export()&quot; method. Both are examined here.</p> <h3>Importing</h3>
<p>Say you have an existing hash with nested hashes/arrays inside it. Instead of walking the structure and adding keys/elements to the database as you go, simply pass a reference to the &quot;import()&quot; method. This recursively adds everything to an existing DBM::Deep object for you. Here is an example:</p>

<pre>  my $struct = {
      key1 =&gt; &quot;value1&quot;,
      key2 =&gt; &quot;value2&quot;,
      array1 =&gt; [ &quot;elem0&quot;, &quot;elem1&quot;, &quot;elem2&quot; ],
      hash1 =&gt; {
          subkey1 =&gt; &quot;subvalue1&quot;,
          subkey2 =&gt; &quot;subvalue2&quot;
      }
  };
  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  $db-&gt;import( $struct );
  print $db-&gt;{key1} . &quot;\n&quot;; # prints &quot;value1&quot;
</pre>
<p>This recursively imports the entire $struct object into $db, including all nested hashes and arrays. If the DBM::Deep object contains existing data, keys are merged with the existing ones, replacing if they already exist. The &quot;import()&quot; method can be called on any database level (not just the base level), and works with both hash and array DB types.</p>
<p><b>Note:</b> Make sure your existing structure has no circular references in it. These will cause an infinite loop when importing. There are plans to fix this in a later release.</p> <h3>Exporting</h3>
<p>Calling the &quot;export()&quot; method on an existing DBM::Deep object will return a reference to a new in-memory copy of the database. The export is done recursively, so all nested hashes/arrays are all exported to standard Perl objects. Here is an example:</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  $db-&gt;{key1} = &quot;value1&quot;;
  $db-&gt;{key2} = &quot;value2&quot;;
  $db-&gt;{hash1} = {};
  $db-&gt;{hash1}-&gt;{subkey1} = &quot;subvalue1&quot;;
  $db-&gt;{hash1}-&gt;{subkey2} = &quot;subvalue2&quot;;
  my $struct = $db-&gt;export();
  print $struct-&gt;{key1} . &quot;\n&quot;; # prints &quot;value1&quot;
</pre>
<p>This makes a complete copy of the database in memory, and returns a reference to it. The &quot;export()&quot; method can be called on any database level (not just the base level), and works with both hash and array DB types. Be careful of large databases -- you can store a lot more data in a DBM::Deep object than an in-memory Perl structure.</p>
<p><b>Note:</b> Make sure your database has no circular references in it. These will cause an infinite loop when exporting. There are plans to fix this in a later release.</p> <h2>FILTERS</h2>
<p>DBM::Deep has a number of hooks where you can specify your own Perl function to perform filtering on incoming or outgoing data. This is a perfect way to extend the engine, and implement things like real-time compression or encryption. Filtering applies to the base DB level, and all child hashes / arrays. Filter hooks can be specified when your DBM::Deep object is first constructed, or by calling the &quot;set_filter()&quot; method at any time. There are four available filter hooks.</p> <h3><b>set_filter()</b></h3>
<p>This method takes two parameters - the filter type and the filter subreference. The four types are:</p>
<ul> <li>filter_store_key <p>This filter is called whenever a hash key is stored. It is passed the incoming key, and expected to return a transformed key.</p> </li> <li>filter_store_value <p>This filter is called whenever a hash key or array element is stored. It is passed the incoming value, and expected to return a transformed value.</p> </li> <li>filter_fetch_key <p>This filter is called whenever a hash key is fetched (i.e. via &quot;first_key()&quot; or &quot;next_key()&quot;). It is passed the transformed key, and expected to return the plain key.</p> </li> <li>filter_fetch_value <p>This filter is called whenever a hash key or array element is fetched. It is passed the transformed value, and expected to return the plain value.</p> </li>
</ul>
<p>Here are the two ways to setup a filter hook:</p>

<pre>  my $db = DBM::Deep-&gt;new(
      file =&gt; &quot;foo.db&quot;,
      filter_store_value =&gt; \&amp;my_filter_store,
      filter_fetch_value =&gt; \&amp;my_filter_fetch
  );
  # or...
  $db-&gt;set_filter( &quot;store_value&quot;, \&amp;my_filter_store );
  $db-&gt;set_filter( &quot;fetch_value&quot;, \&amp;my_filter_fetch );
</pre>
<p>Your filter function will be called only when dealing with SCALAR keys or values. When nested hashes and arrays are being stored/fetched, filtering is bypassed. Filters are called as static functions, passed a single SCALAR argument, and expected to return a single SCALAR value. If you want to remove a filter, set the function reference to &quot;undef&quot;:</p>

<pre>  $db-&gt;set_filter( &quot;store_value&quot;, undef );
</pre> <h3>Examples</h3>
<p>Please read DBM::Deep::Cookbook for examples of filters.</p> <h2>ERROR HANDLING</h2>
<p>Most DBM::Deep methods return a true value for success, and call <b>die()</b> on failure. You can wrap calls in an eval block to catch the die.</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; ); # create hash
  eval { $db-&gt;push(&quot;foo&quot;); }; # ILLEGAL -- push is array-only call
  print $@;           # prints error message
</pre> <h2>LARGEFILE SUPPORT</h2>
<p>If you have a 64-bit system, and your Perl is compiled with both LARGEFILE and 64-bit support, you <i>may</i> be able to create databases larger than 4 GB. DBM::Deep by default uses 32-bit file offset tags, but these can be changed by specifying the 'pack_size' parameter when constructing the file.</p>

<pre>  DBM::Deep-&gt;new(
      file      =&gt; $filename,
      pack_size =&gt; 'large',
  );
</pre>
<p>This tells DBM::Deep to pack all file offsets with 8-byte (64-bit) quad words instead of 32-bit longs. After setting these values your DB files have a theoretical maximum size of 16 XB (exabytes).</p>
<p>You can also use &quot;pack_size =&gt; 'small'&quot; in order to use 16-bit file offsets.</p>
<p><b>Note:</b> Changing these values will <b>NOT</b> work for existing database files. Only change this for new files. Once the value has been set, it is stored in the file's header and cannot be changed for the life of the file. These parameters are per-file, meaning you can access 32-bit and 64-bit files, as you choose.</p>
<p><b>Note:</b> We have not personally tested files larger than 4 GB -- all our systems have only a 32-bit Perl. However, we have received user reports that this does indeed work.</p> <h2>LOW-LEVEL ACCESS</h2>
<p>If you require low-level access to the underlying filehandle that DBM::Deep uses, you can call the &quot;_fh()&quot; method, which returns the handle:</p>

<pre>  my $fh = $db-&gt;_fh();
</pre>
<p>This method can be called on the root level of the database, or any child hashes or arrays. All levels share a <i>root</i> structure, which contains things like the filehandle, a reference counter, and all the options specified when you created the object. You can get access to this file object by calling the &quot;_storage()&quot; method.</p>

<pre>  my $file_obj = $db-&gt;_storage();
</pre>
<p>This is useful for changing options after the object has already been created, such as enabling/disabling locking. You can also store your own temporary user data in this structure (be wary of name collision), which is then accessible from any child hash or array.</p> <h2>CIRCULAR REFERENCES</h2>
<p>DBM::Deep has full support for circular references. Meaning you can have a nested hash key or array element that points to a parent object. This relationship is stored in the DB file, and is preserved between sessions. Here is an example:</p>

<pre>  my $db = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  $db-&gt;{foo} = &quot;bar&quot;;
  $db-&gt;{circle} = $db; # ref to self
  print $db-&gt;{foo} . &quot;\n&quot;; # prints &quot;bar&quot;
  print $db-&gt;{circle}-&gt;{foo} . &quot;\n&quot;; # prints &quot;bar&quot; again
</pre>
<p>This also works as expected with array and hash references. So, the following works as expected:</p>

<pre>  $db-&gt;{foo} = [ 1 .. 3 ];
  $db-&gt;{bar} = $db-&gt;{foo};
  push @{$db-&gt;{foo}}, 42;
  is( $db-&gt;{bar}[-1], 42 ); # Passes
</pre>
<p>This, however, does <i>not</i> extend to assignments from one DB file to another. So, the following will throw an error:</p>

<pre>  my $db1 = DBM::Deep-&gt;new( &quot;foo.db&quot; );
  my $db2 = DBM::Deep-&gt;new( &quot;bar.db&quot; );
  $db1-&gt;{foo} = [];
  $db2-&gt;{foo} = $db1-&gt;{foo}; # dies
</pre>
<p><b>Note</b>: Passing the object to a function that recursively walks the object tree (such as <i>Data::Dumper</i> or even the built-in &quot;optimize()&quot; or &quot;export()&quot; methods) will result in an infinite loop. This will be fixed in a future release by adding singleton support.</p> <h2>TRANSACTIONS</h2>
<p>As of 1.0000, DBM::Deep has ACID transactions. Every DBM::Deep object is completely transaction-ready - it is not an option you have to turn on. You do have to specify how many transactions may run simultaneously (q.v. &quot;num_txns&quot;).</p>
<p>Three new methods have been added to support them. They are:</p>
<ul> <li><b>begin_work()</b> <p>This starts a transaction.</p> </li> <li><b>commit()</b> <p>This applies the changes done within the transaction to the mainline and ends the transaction.</p> </li> <li><b>rollback()</b> <p>This discards the changes done within the transaction to the mainline and ends the transaction.</p> </li>
</ul>
<p>Transactions in DBM::Deep are done using a variant of the MVCC method, the same method used by the InnoDB MySQL engine.</p> <h2>MIGRATION</h2>
<p>As of 1.0000, the file format has changed. To aid in upgrades, a migration script is provided within the CPAN distribution, called <i>utils/upgrade_db.pl</i>.</p>
<p><b>NOTE:</b> This script is not installed onto your system because it carries a copy of every version prior to the current version.</p>
<p>As of version 2.0000, databases created by old versions back to 1.0003 can be read, but new features may not be available unless the database is upgraded first.</p> <h2>TODO</h2>
<p>The following are items that are planned to be added in future releases. These are separate from the &quot;CAVEATS, ISSUES &amp; BUGS&quot; below.</p> <h3>Sub-Transactions</h3>
<p>Right now, you cannot run a transaction within a transaction. Removing this restriction is technically straightforward, but the combinatorial explosion of possible usecases hurts my head. If this is something you want to see immediately, please submit many testcases.</p> <h3>Caching</h3>
<p>If a client is willing to assert upon opening the file that this process will be the only consumer of that datafile, then there are a number of caching possibilities that can be taken advantage of. This does, however, mean that DBM::Deep is more vulnerable to losing data due to unflushed changes. It also means a much larger in-memory footprint. As such, it's not clear exactly how this should be done. Suggestions are welcome.</p> <h3>Ram-only</h3>
<p>The techniques used in DBM::Deep simply require a seekable contiguous datastore. This could just as easily be a large string as a file. By using substr, the STM capabilities of DBM::Deep could be used within a single-process. I have no idea how I'd specify this, though. Suggestions are welcome.</p> <h3>Different contention resolution mechanisms</h3>
<p>Currently, the only contention resolution mechanism is last-write-wins. This is the mechanism used by most RDBMSes and should be good enough for most uses. For advanced uses of STM, other contention mechanisms will be needed. If you have an idea of how you'd like to see contention resolution in DBM::Deep, please let me know.</p> <h2>CAVEATS, ISSUES &amp; BUGS</h2>
<p>This section describes all the known issues with DBM::Deep. These are issues that are either intractable or depend on some feature within Perl working exactly right. It you have found something that is not listed below, please send an e-mail to bug-DBM-Deep@rt.cpan.org &lt;mailto:bug-DBM-Deep@rt.cpan.org&gt;. Likewise, if you think you know of a way around one of these issues, please let me know.</p> <h3>References</h3>
<p>(The following assumes a high level of Perl understanding, specifically of references. Most users can safely skip this section.)</p>
<p>Currently, the only references supported are HASH and ARRAY. The other reference types (SCALAR, CODE, GLOB, and REF) cannot be supported for various reasons.</p>
<ul> <li>GLOB <p>These are things like filehandles and other sockets. They can't be supported because it's completely unclear how DBM::Deep should serialize them.</p> </li> <li>SCALAR / REF <p>The discussion here refers to the following type of example:</p>  <pre>  my $x = 25;
  $db-&gt;{key1} = \$x;
  $x = 50;
  # In some other process ...
  my $val = ${ $db-&gt;{key1} };
  is( $val, 50, &quot;What actually gets stored in the DB file?&quot; );
    </pre> <p>The problem is one of synchronization. When the variable being referred to changes value, the reference isn't notified, which is kind of the point of references. This means that the new value won't be stored in the datafile for other processes to read. There is no TIEREF.</p> <p>It is theoretically possible to store references to values already within a DBM::Deep object because everything already is synchronized, but the change to the internals would be quite large. Specifically, DBM::Deep would have to tie every single value that is stored. This would bloat the RAM footprint of DBM::Deep at least twofold (if not more) and be a significant performance drain, all to support a feature that has never been requested.</p> </li> <li>CODE <p>Data::Dump::Streamer provides a mechanism for serializing coderefs, including saving off all closure state. This would allow for DBM::Deep to store the code for a subroutine. Then, whenever the subroutine is read, the code could be &quot;eval()&quot;'ed into being. However, just as for SCALAR and REF, that closure state may change without notifying the DBM::Deep object storing the reference. Again, this would generally be considered a feature.</p> </li>
</ul> <h3>External references and transactions</h3>
<p>If you do &quot;my $x = $db-&gt;{foo};&quot;, then start a transaction, $x will be referencing the database from outside the transaction. A fix for this (and other issues with how external references into the database) is being looked into. This is the skipped set of tests in t/39_singletons.t and a related issue is the focus of t/37_delete_edge_cases.t</p> <h3>File corruption</h3>
<p>The current level of error handling in DBM::Deep is minimal. Files <i>are</i> checked for a 32-bit signature when opened, but any other form of corruption in the datafile can cause segmentation faults. DBM::Deep may try to &quot;seek()&quot; past the end of a file, or get stuck in an infinite loop depending on the level and type of corruption. File write operations are not checked for failure (for speed), so if you happen to run out of disk space, DBM::Deep will probably fail in a bad way. These things will be addressed in a later version of DBM::Deep.</p> <h3>DB over NFS</h3>
<p>Beware of using DBM::Deep files over NFS. DBM::Deep uses <b>flock()</b>, which works well on local filesystems, but will NOT protect you from file corruption over NFS. I've heard about setting up your NFS server with a locking daemon, then using &quot;lockf()&quot; to lock your files, but your mileage may vary there as well. From what I understand, there is no real way to do it. However, if you need access to the underlying filehandle in DBM::Deep for using some other kind of locking scheme like &quot;lockf()&quot;, see the &quot;LOW-LEVEL ACCESS&quot; section above.</p> <h3>Copying Objects</h3>
<p>Beware of copying tied objects in Perl. Very strange things can happen. Instead, use DBM::Deep's &quot;clone()&quot; method which safely copies the object and returns a new, blessed and tied hash or array to the same level in the DB.</p>

<pre>  my $copy = $db-&gt;clone();
</pre>
<p><b>Note</b>: Since <b>clone()</b> here is cloning the object, not the database location, any modifications to either $db or $copy will be visible to both.</p> <h3>Stale References</h3>
<p>If you take a reference to an array or hash from the database, it is tied to the database itself. This means that if the datum in question is subsequently deleted from the database, the reference to it will point to an invalid location and unpredictable things will happen if you try to use it.</p>
<p>So a seemingly innocuous piece of code like this:</p>

<pre>  my %hash = %{ $db-&gt;{some_hash} };
</pre>
<p>can fail if another process deletes or clobbers &quot;$db-&gt;{some_hash}&quot; while the data are being extracted, since &quot;%{ ... }&quot; is not atomic. (This actually happened.) The solution is to lock the database before reading the data:</p>

<pre>  $db-&gt;lock_exclusive;
  my %hash = %{ $db-&gt;{some_hash} };
  $db-&gt;unlock;
</pre>
<p>As of version 1.0024, if you assign a stale reference to a location in the database, DBM::Deep will warn, if you have uninitialized warnings enabled, and treat the stale reference as &quot;undef&quot;. An attempt to use a stale reference as an array or hash reference will cause an error.</p> <h3>Large Arrays</h3>
<p>Beware of using &quot;shift()&quot;, &quot;unshift()&quot; or &quot;splice()&quot; with large arrays. These functions cause every element in the array to move, which can be murder on DBM::Deep, as every element has to be fetched from disk, then stored again in a different location. This will be addressed in a future version.</p>
<p>This has been somewhat addressed so that the cost is constant, regardless of what is stored at those locations. So, small arrays with huge data structures in them are faster. But, large arrays are still large.</p> <h3>Writeonly Files</h3>
<p>If you pass in a filehandle to <b>new()</b>, you may have opened it in either a readonly or writeonly mode. STORE will verify that the filehandle is writable. However, there doesn't seem to be a good way to determine if a filehandle is readable. And, if the filehandle isn't readable, it's not clear what will happen. So, don't do that.</p> <h3>Assignments Within Transactions</h3>
<p>The following will <i>not</i> work as one might expect:</p>

<pre>  my $x = { a =&gt; 1 };
  $db-&gt;begin_work;
  $db-&gt;{foo} = $x;
  $db-&gt;rollback;
  is( $x-&gt;{a}, 1 ); # This will fail!
</pre>
<p>The problem is that the moment a reference used as the rvalue to a DBM::Deep object's lvalue, it becomes tied itself. This is so that future changes to $x can be tracked within the DBM::Deep file and is considered to be a feature. By the time the rollback occurs, there is no knowledge that there had been an $x or what memory location to assign an &quot;export()&quot; to.</p>
<p><b>NOTE:</b> This does not affect importing because imports do a walk over the reference to be imported in order to explicitly leave it untied.</p> <h2>CODE COVERAGE</h2>
<p>Devel::Cover is used to test the code coverage of the tests. Below is the Devel::Cover report on this distribution's test suite.</p>

<pre>  ---------------------------- ------ ------ ------ ------ ------ ------ ------
  File                           stmt   bran   cond    sub    pod   time  total
  ---------------------------- ------ ------ ------ ------ ------ ------ ------
  blib/lib/DBM/Deep.pm          100.0   89.1   82.9  100.0  100.0   32.5   98.1
  blib/lib/DBM/Deep/Array.pm    100.0   94.4  100.0  100.0  100.0    5.2   98.8
  blib/lib/DBM/Deep/Engine.pm   100.0   92.9  100.0  100.0  100.0    7.4  100.0
  ...ib/DBM/Deep/Engine/DBI.pm   95.0   73.1  100.0  100.0  100.0    1.5   90.4
  ...b/DBM/Deep/Engine/File.pm   92.3   78.5   88.9  100.0  100.0    4.9   90.3
  blib/lib/DBM/Deep/Hash.pm     100.0  100.0  100.0  100.0  100.0    3.8  100.0
  .../lib/DBM/Deep/Iterator.pm  100.0    n/a    n/a  100.0  100.0    0.0  100.0
  .../DBM/Deep/Iterator/DBI.pm  100.0  100.0    n/a  100.0  100.0    1.2  100.0
  ...DBM/Deep/Iterator/File.pm   92.5   84.6    n/a  100.0   66.7    0.6   90.0
  ...erator/File/BucketList.pm  100.0   75.0    n/a  100.0   66.7    0.4   93.8
  ...ep/Iterator/File/Index.pm  100.0  100.0    n/a  100.0  100.0    0.2  100.0
  blib/lib/DBM/Deep/Null.pm      87.5    n/a    n/a   75.0    n/a    0.0   83.3
  blib/lib/DBM/Deep/Sector.pm    91.7    n/a    n/a   83.3    0.0    6.7   74.4
  ...ib/DBM/Deep/Sector/DBI.pm   96.8   83.3    n/a  100.0    0.0    1.0   89.8
  ...p/Sector/DBI/Reference.pm  100.0   95.5  100.0  100.0    0.0    2.2   91.2
  ...Deep/Sector/DBI/Scalar.pm  100.0  100.0    n/a  100.0    0.0    1.1   92.9
  ...b/DBM/Deep/Sector/File.pm   96.0   87.5  100.0   92.3   25.0    2.2   91.0
  ...Sector/File/BucketList.pm   98.2   85.7   83.3  100.0    0.0    3.3   89.4
  .../Deep/Sector/File/Data.pm  100.0    n/a    n/a  100.0    0.0    0.1   90.9
  ...Deep/Sector/File/Index.pm  100.0   80.0   33.3  100.0    0.0    0.8   83.1
  .../Deep/Sector/File/Null.pm  100.0  100.0    n/a  100.0    0.0    0.0   91.7
  .../Sector/File/Reference.pm  100.0   90.0   80.0  100.0    0.0    1.4   91.5
  ...eep/Sector/File/Scalar.pm   98.4   87.5    n/a  100.0    0.0    0.8   91.9
  blib/lib/DBM/Deep/Storage.pm  100.0    n/a    n/a  100.0  100.0    0.0  100.0
  ...b/DBM/Deep/Storage/DBI.pm   97.3   70.8    n/a  100.0   38.5    6.7   87.0
  .../DBM/Deep/Storage/File.pm   96.6   77.1   80.0   95.7  100.0   16.0   91.8
  Total                          99.3   85.2   84.9   99.8   63.3  100.0   97.6
  ---------------------------- ------ ------ ------ ------ ------ ------ ------
</pre> <h2>MORE INFORMATION</h2>
<p>The source code repository is at &lt;http://github.com/DrHyde/perl-modules-DBM-Deep&gt;</p> <h2>MAINTAINERS</h2>
<p>Currently maintained by David Cantrell dcantrell@cpan.org &lt;mailto:dcantrell@cpan.org&gt;.</p>
<p>Originally written by Joseph Huckaby, jhuckaby@cpan.org &lt;mailto:jhuckaby@cpan.org&gt; with significant additions by Rob Kinyon, rkinyon@cpan.org &lt;mailto:rkinyon@cpan.org&gt;</p> <h2>SPONSORS</h2>
<p>Stonehenge Consulting (&lt;http://www.stonehenge.com/&gt;) sponsored the development of transactions and freespace management, leading to the 1.0000 release. A great debt of gratitude goes out to them for their continuing leadership in and support of the Perl community.</p> <h2>CONTRIBUTORS</h2>
<p>The following have contributed greatly to make DBM::Deep what it is today:</p>
<ul> <li>Adam Sah and Rich Gaushell for innumerable contributions early on.</li> <li>Dan Golden and others at YAPC::NA 2006 for helping me design through transactions.</li> <li>James Stanley for bug fix</li> <li>David Steinbrunner for fixing typos and adding repository cpan metadata</li> <li>H. Merijn Brandt for fixing the POD escapes.</li> <li>Breno G. de Oliveira for minor packaging tweaks</li>
</ul> <h2>SEE ALSO</h2>
<p><b>DBM::Deep::Cookbook</b>(3)</p>
<p><b><a href="/docs/linux/man/1-perltie/">perltie</a></b>(1), <b>Tie::Hash</b>(3), <b><a href="/docs/linux/man/3-fcntl/">Fcntl</a></b>(3), <b><a href="/docs/linux/man/2-flock/">flock</a></b>(2), <b><a href="/docs/linux/man/3-lockf/">lockf</a></b>(3), <b><a href="/docs/linux/man/5-nfs/">nfs</a></b>(5)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2007-23 Rob Kinyon and others. All Rights Reserved. This is free software, you may use it and distribute it under the same terms as Perl itself.</p>
