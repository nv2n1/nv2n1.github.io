---
title: "Tangram::Storage(3)"
name: "tangram-storage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tangram-storage/"
description: "Tangram::Storage – persistent object database"
---

<p>Tangram::Storage – persistent object database</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tangram;
   
   $storage = Tangram::Storage-&gt;connect( $schema,
      $data_source, $username, $password );
   $oid = $storage-&gt;insert( $obj );
   @oids = $storage-&gt;insert( @objs );
   $storage-&gt;update( $obj );
   $storage-&gt;update( @objs );
   $obj = $storage-&gt;load( $oid );
   @objs = $storage-&gt;load( @oids );
   @objs = $storage-&gt;select( $class );
   @objs = $storage-&gt;select( $remote, $filter );
   $cursor = $storage-&gt;cursor( $remote, $filter );
   if ($storage-&gt;oid_isa($oid, "ClassName")) {
       # oid $oid is a ClassName
   }
   $storage-&gt;disconnect();</code></pre><h2>DESCRIPTION</h2>
<p>A Tangram::Storage object is a connection to a database configured for use with Tangram.</p> <h2>MEMORY MANAGEMENT</h2>
<p>Starting with version 1.18, Tangram attempts to use the support for weak reference that was introduced in Perl 5.6. Whether that support is found or not has a major impact on how Storage influences object lifetime.</p>
<p>If weakref support <i>is</i> available, Storage uses weak references to keep track of objects that have already been loaded. This does <i>not</i> prevent the objects from being reclaimed by Perl. IOW, the <i>client</i> code decides how long an object remains in memory.</p>
<p>If weakref support <i>is not</i> available, Storage uses normal, 'strong' references. Storage will pin in memory all the objects that have been loaded <i>and</i> inserted through it, until you call &quot;disconnect&quot; or &quot;unload&quot;.</p>
<p>In either case, Tangram will <i>not</i> break circular structures for you.</p>
<p>Note that caching objects between transactions is a great way to ruin the transactional guarantees that your database (hopefully) provides.</p>
<p>That being said, be sure to check out the &quot;unload_all()&quot; method.</p> <h2>INTERNAL CONNECTION</h2>
<p>Except in the implementation of <b>cursor()</b>, Tangram uses a single DBI connection in its operations. That connection is called the 'internal' connection. Since, in general, database managers do not allow multiple result sets on the same connection, the internal connection can be used only to carray a single task at a time.</p>
<p>Tangram::Cursors returned by <b>cursor()</b> do not suffer from this limitation because they use a separate DBI connection.</p> <h2>CLASS METHODS</h2> <h3>connect</h3>
<pre>   $storage = connect( $schema,
      $data_source, $username, $auth, \%options )
</pre>
<p>Connects to a storage and return a handle object. Dies in case of failure.</p>
<p>$schema is an Tangram::Schema object consistent with the database.</p>
<p>$data_source, $username and $auth are passed directly to <b>DBI::connect()</b>.</p>
<p>\%options is a reference to a hash that may contain the following fields:</p>
<ul> <li>dbh <p>Pass in an already connected DBI handle</p> </li> <li>no_tx <p>Specify explicitly whether or not transactions are possible. If they are not, then Tangram can guarantee consistency by serialising transaction updates - which guarantees poor performance and means that you can never use &quot;$storage-&gt;rollback&quot;.</p> <p>If you are using MySQL, you should consider using the InnoDB table type to avoid this problem. Also note that you will explicitly have to set this option if you have InnoDB tables configured, as there is no real way of telling if transactions are available for any given query without either trying to do a rollback, or querying the table types for every table. Which I don't think it's Tangram's duty to do!</p> </li> <li>no_subselects <p>Functions that need to perform sub-selects will die immediately or attempt to emulate the functionality required, rather than relying on the RDBMS to return a failure.</p> <p>This is currently ignored, but that's not functionally relevant :-). It can be read as &quot;$storage-&gt;{no_subselects}&quot; however, as the correct value is automatically detected on connection.</p> </li>
</ul>
<p>All fields are optional.</p>
<p>&quot;dbh&quot; can be used to connect a Storage via an existing DBI handle. $data_source, $username and $auth are still needed because Tangram may need to open extra connections (see below).</p> <h2>INSTANCE METHODS</h2> <h3>insert</h3>
<pre>   $storage-&gt;insert( @objs );
</pre>
<p>Inserts objects in storage. Returns the ID(s) assigned to the object(s). This method is valid in both &quot;scalar and list contexts&quot;.</p>
<p>The inserted objects must be of a class described in the schema associated to the storage.</p>
<p>Attempting to insert an object that is already persistent in the storage is an error.</p>
<p>Tangram will automatically insert any object that is refered by $obj if it is not already present in storage. In the following example:</p>

<pre>   my $homer = NaturalPerson-&gt;new(
      firstName =&gt; 'Homer', name =&gt; 'Simpson',
      children =&gt; Set::Object-&gt;new(
         NaturalPerson-&gt;new(
            firstName =&gt; 'Bart', name =&gt; 'Simpson' ),
         NaturalPerson-&gt;new(
            firstName =&gt; 'Lisa', name =&gt; 'Simpson' ),
         NaturalPerson-&gt;new(
            firstName =&gt; 'Maggie', name =&gt; 'Simpson'
      ) ) );
   $storage-&gt;insert( $homer );
</pre>
<p>...Tangram automatically inserts the kids along with Homer.</p> <h3>update</h3>
<pre>   $storage-&gt;update( @objs );
</pre>
<p>Save objects to storage. This method is valid in both &quot;scalar and list contexts&quot;.</p>
<p>The objects must be of a class described in the schema associated to the storage.</p>
<p>Attempting to update an object that is not already present in the storage is an error.</p>
<p>Tangram will automatically insert any object that is refered by an inserted object if it is not already present in storage. It will not automatically update the refered objects that are already stored. In the following example:</p>

<pre>   my $homer = NaturalPerson-&gt;new(
      firstName =&gt; 'Homer', name =&gt; 'Simpson' );
   $storage-&gt;insert( $homer );
   my $marge = NaturalPerson-&gt;new(
      firstName =&gt; 'Marge', name =&gt; 'Simpson',
      age =&gt; 34 );
   $storage-&gt;insert( $marge );
   $marge-&gt;{age} = 35;
   $homer-&gt;{partner} = $marge;
   $homer-&gt;{children} = Set::Object-&gt;new(
      NaturalPerson-&gt;new(
         firstName =&gt; 'Bart', name =&gt; 'Simpson' ),
      NaturalPerson-&gt;new(
         firstName =&gt; 'Lisa', name =&gt; 'Simpson' ),
      NaturalPerson-&gt;new(
         firstName =&gt; 'Maggie', name =&gt; 'Simpson' ) );
   $storage-&gt;update( $homer );
</pre>
<p>...Tangram automatically inserts the kids when their father is updated. OTOH, $marge will not be automatically inserted nor updated; her age will remain '34' in persistent storage.</p>
<p>Tangram does not perform any deadlock detection on updates. You have to rely on your database back-end for that.</p> <h3>id</h3>
<pre>   $id = $storage-&gt;id( $obj );
   @id = $storage-&gt;id( @obj );
</pre>
<p>Returns the IDs of the given objects. If an object is not persistent in storage yet, its corresponding ID is <b>undef()</b>.</p>
<p>This method is valid in both &quot;scalar and list contexts&quot;.</p> <h3>oid_isa</h3>
<pre>   if ($storage-&gt;oid_isa($id, &quot;ClassName&quot;)) {
      ...
   }
</pre>
<p>Checks that the passed Object ID, $id, is a &quot;ClassName&quot; according to the schema. This check relies solely on the information in the schema, not Perl's idea of &quot;-&gt;isa&quot; relationships.</p> <h3>load</h3>
<pre>   $obj = $storage-&gt;load( $id );
   @obj = $storage-&gt;load( @id );
</pre>
<p>Returns a list of objects given their IDs. Dies if any ID has no corresponding persistent object in storage.</p>
<p>This method is valid in both &quot;scalar and list contexts&quot;.</p> <h3>remote</h3>
<pre>   @remote = $storage-&gt;remote( @classes );
</pre>
<p>Returns a list of &quot;Tangram::Remote&quot; objects of given classes. See Tangram::Remote for a more detailed description. These objects are called <i>remote</i> objects in the documentation.</p> <h3>select</h3>
<pre>   @objs = $storage-&gt;select( $remote );
   @objs = $storage-&gt;select( $remote, $filter );
   @objs = $storage-&gt;select( $remote,
      opt1 =&gt; val1, opt2 =&gt; val2, ...);
</pre>
<p>Valid only in list context. Returns a list containing all the objects that satisfy $filter.</p>
<p>$remote can be either a <i>remote</i> object of an array of <i>remote</i> objects. If it is a single <i>remote</i> object, a list of objects is returned. If it is an array, a list of arrays of objects is returned.</p>
<p>If one argument is passed, return all the objects of the given type.</p>
<p>If two arguments are passed, the second argument must be a Filter. &quot;select()&quot; returns the objects that satisfy $filter and are type-compatible with the corresponding <i>remote</i> object.</p>
<p>If more than two arguments are passed, the arguments after $remote are treated as key/value pairs. Currently Tangram recognizes the following directives:</p>
<ul> <li>filter</li> <li>distinct</li> <li>order</li> <li>desc</li> <li>distinct</li> <li>limit</li> <li>outer_filter</li> <li>force_outer</li>
</ul>
<p>&quot;filter&quot; specifies a Filter that can be used to restrict the result set.</p>
<p>Filters are based on simple Perl expressions involving <i>remote</i> objects. The expression is eventually compiled into its SQL equivalent, becoming part of a WHERE-CLAUSE.</p>
<p>For example:</p>

<pre>    my $remote_person = $storage-&gt;remote('Foo::Person');
    my @martians = $storage-&gt;select(
        $remote_person,
        filter =&gt; ($remote_person-&gt;{location} eq 'Mars')
    );
</pre>
<p>Would retrieve all martians from the database.</p>
<p>Note that the fields are accessed as hash reference keys instead of the (expected) method calls.</p>
<p>In the previous example, &quot;-&gt;{location}&quot; is seen as a scalar from Perl and as some derivative of a VARCHAR/TEXT field on the database side. But filters can operate on many other types, including references to other persistent objects. For instance:</p>

<pre>    # instantiate the obj and add it to the DB
    my $mars = Foo::Location-&gt;new( name =&gt; 'Mars');
    $storage-&gt;insert($mars);
    my $remote_person = $storage-&gt;remote('Foo::Person');
    my @martians = $storage-&gt;select(
        $remote_person,
        filter =&gt; ($remote_person-&gt;{location} == $mars)
    );
</pre>
<p>In this case, having a reference to the persistent object $mars handy allows us to look for all objects that reference it. Keep in mind that these are introductory examples - the relationship between two classes of objects and how they behave depends on defined relationships between them - whether it's a &quot;ref&quot;, an &quot;array&quot;, etc -- see Tangram::Schema and Tangram::Type for more information on relationship types.</p>
<p>Filters can also be joined together with boolean expressions:</p>

<pre>    my $r_user = $storage-&gt;remote('My::Users');
    my @active_premium_users = $storage-&gt;select( $r_user,
        filter =&gt; (# &quot;&amp;&quot; is not a typo - see below
                   ($r_user-&gt;{is_logged_in} eq 'Y') &amp;
                   ($r_user-&gt;{is_premium} eq 'Y' )
                  )
    );
</pre>
<p>This select retrieves all the users currently logged in who also have a premium account. Note the use of &quot;&amp;&quot; instead of &quot;&amp;&amp;&quot; (or &quot;and&quot;) - this is due to a problem in the way Perl handles operator overloading (&quot;&amp;&amp;&quot; may not be overloaded). For the basic boolean operators, use &quot;&amp;&quot; as AND, &quot;|&quot; as OR and &quot;!&quot; as NOT.</p>
<p>Other overloaded bits that work as expected are:</p>

<pre>    + - * / == eq != ne &lt; lt &lt;= le &gt; gt &gt;= ge cos sin acos
</pre>
<p>...which are translated to their SQL counterparts as closely as possible.</p>
<p>Tip: Filters can also be created beforehand by using this simple syntax:</p>

<pre>    my $new_filter = ($r_user-&gt;{is_logged_in} eq 'Y');
</pre>
<p>Then you can add expressions to it by doing (for example):</p>

<pre>    $new_filter &amp;= (r_user-&gt;{is_premium} eq 'Y');
</pre>
<p>and use it in the expression like so:</p>

<pre>    my @active_premium_users = $storage-&gt;select
        ( $r_user,
          filter =&gt; $new_filter
        );
</pre>
<p>As of Tangram 2.08_02, The scalar value 1 may be used as an &quot;identity&quot; filter.</p>
<p>See also &quot;Tangram::Expr&quot;.</p>
<p>&quot;distinct&quot; specifies that each object in the result set must be unique (Tangram generates a SELECT DISTINCT).</p>
<p>&quot;order&quot; specifies attributes in terms of one or more of the remote objects - any that are being selected, or any that appear in the filter.</p>
<p>As of Tangram 2.09, you can also directly use SQL expressions in &quot;order&quot; expressions, though you should consider how portable this may or may not be.</p>
<p>&quot;desc&quot; specifies that the order should be descending. For example:</p>

<pre>    $storage-&gt;select( $object, filter =&gt; (...),
                      order =&gt; [ $remote_foo-&gt;{field1} ],
                      desc =&gt; 1  );
</pre>
<p>would order DESC (descending, high to low) all the fields listed in the &quot;order&quot; clause.</p>
<p>Passing:</p>

<pre>                      desc =&gt; 0
</pre>
<p>would order all the fields ASC (ascending, low to high).</p>
<p>To specify which fields should be ordered DESC and which ones should be ordered ASC, pass an array ref to &quot;desc&quot;, like this:</p>

<pre>    $storage-&gt;select( $object, filter =&gt; (...),
                      order =&gt; [
                                $remote_foo-&gt;{field1},
                                $remote_foo-&gt;{field2},
                                $remote_foo-&gt;{field3},
                               ],
                      desc =&gt; [ 1, 0, 1 ]  );
</pre>
<p>This will order &quot;field1&quot; and &quot;field3&quot; descending, and &quot;field2&quot; ascending.</p>
<p>&quot;distinct&quot; is a boolean; a true value specifies that the same object should ocur only once in the result set. In general, this is a good idea;</p>
<p>&quot;limit&quot; is a maximum number of rows to retrieve; in fact, with some databases you can give two numbers to this to get the rows between N and M of a select. See your RDBMS manual for more. If you want to specify more than one number, you may use the following syntax:</p>

<pre>   $storage-&gt;select( $object, filter =&gt; (...),
                     limit =&gt; [ 5, 10 ] );
</pre>
<p>The above example would return rows 6 through 15 on a MySQL database.</p>
<p>The select method is valid only in list context.</p>
<p>&quot;outer_filter&quot; and &quot;force_outer&quot; are EXPERIMENTAL API features.</p>
<p>If you pass any filter conditions into &quot;outer_filter&quot; instead of &quot;filter&quot;, then any mentioned tables are connected by an outer join. What this means is that the object does not necessarily have to be present for the select to return a row; it may also be &quot;undef&quot;.</p>
<p>The &quot;force_outer&quot; option expects an array ref of Tangram::Remote objects. These tables are joined with an outer join clause.</p>
<p>The outer join related code is extremely hairy, and you are advised to ensure that you test each outer join query that you are going to use with new versions of Tangram.</p>
<p>Do not try to combine inheritance and outer joins if you want to run your application on toy databases, currently this means SQLite and MySQL. SQLite does not parse SQL nested join syntax and MySQL just gets the join all wrong. At least, on my testbed system. YMMV.</p> <h3>sum( $expr, [$filter] )</h3>
<p>Returns the total of the remote expression ($expr) for all rows that match $filter, as summed by the RDBMS. $filter is optional, and if not passed the implication is to sum the value for ALL objects of that type.</p>

<pre>   my $r_thing = $storage-&gt;remote(&quot;Thing&quot;);
   $sum = $storage-&gt;sum( $r_thing-&gt;{field},
                         ($r_thing-&gt;{foo} eq &quot;bar&quot;) );
</pre>
<p>It is also possible to pass a list of fields to sum, as an array ref:</p>

<pre>   ($sum_expr1, $sum_expr2)
       = $storage-&gt;sum( [ $expr1, $expr2 ], $filter );
</pre> <h3>count( $expr, [$filter] )</h3>
<p>Works as <b></b><b>sum()</b><b></b>, but returns the count of the given objects or columns instead of the sum.</p>
<p>This function does <i>not</i> support counting multiple columns by passing an array ref. However, this can be achieved using the &quot;-&gt;count()&quot; remote expression function (see Tangram::Expr).</p>
<p>If your filter is simple enough, then you can just pass the filter in without an $expr.</p> <h3>cursor</h3>
<pre>   $cursor = $storage-&gt;cursor( $remote );
   $cursor = $storage-&gt;cursor( $remote, $filter );
   $cursor = cursor( $remote,
      opt1 =&gt; val1, op2 =&gt; val2, ...);
</pre>
<p>Valid only in scalar context.</p>
<p>Returns a Cursor on the objects that are type-compatible with $remote.</p>
<p>If one argument is passed, the cursor returns all the objects of the given type.</p>
<p>If two arguments are passed, the second argument must be a Filter. The cursor returns the objects that satisfy $filter and are type-compatible with the corresponding Remote.</p>
<p>If more than two arguments are passed, the arguments after $remote are treated as key/value pairs. Currently Tangram recognizes the following directives:</p>
<ul> <li>filter</li> <li>order</li> <li>desc</li> <li>distinct</li> <li>retrieve</li>
</ul>
<p>For options &quot;filter&quot;, &quot;order&quot;, &quot;desc&quot; and &quot;distinct&quot;, see &quot;select&quot;.</p>
<p>Option &quot;retrieve&quot; is an array of Expr, to be retrieved in addition to the object itself.</p> <h3>prefetch</h3>
<pre>   $storage-&gt;prefetch(&quot;Class&quot;, &quot;collection&quot;, $filter);
</pre>
<p>This method fetches all the &quot;collection&quot; collections from &quot;Class&quot;, where $filter.</p>
<p>You need to be very careful with your filter - it is quite easy to end up with a filter that will include a single table twice with no join.</p>
<p>You <b>should not</b> include an expression in the filter that matches the type of object that you are prefetching, unless that is a *different* object to the one you want to load.</p>
<p>You <b>should</b> replace the text &quot;Class&quot; with a Tangram::Remote object from your $filter if it appears in the expression.</p>
<p>This code is OK:</p>

<pre>   my $r_parent = $storage-&gt;remote( &quot;NaturalPerson&quot; );
   my $filter = ($r_parent-&gt;{age} &gt; 40);
   my @parent = $storage-&gt;select($r_parent, $filter);
   $storage-&gt;prefetch($r_parent, &quot;children&quot; $filter);
</pre>
<p>But this code has the problem:</p>

<pre>   my $r_parent = $storage-&gt;remote( &quot;NaturalPerson&quot; );
   my $r_child  = $storage-&gt;remote( &quot;NaturalPerson&quot; );
   my $filter = (
                 ($r_parent-&gt;{age} &gt; 40) &amp;;
                  $r_parent-&gt;{children}-&gt;includes($r_child)
                );
   my @parent = $storage-&gt;select($r_parent, $filter);
   my @children = $storage-&gt;select($r_child, $filter);
   $storage-&gt;prefetch($r_parent, &quot;children&quot;, $filter);
</pre>
<p>Because $filter contains an extra `unnecessary' relationship with $r_child, the filter that Tangram builds internally ends up looking like:</p>

<pre>    (
     ($r_parent-&gt;{age} &gt; 40) &amp;
     $r_parent-&gt;{children}-&gt;includes($r_child) &amp;
     $r_parent-&gt;{children}-&gt;includes($r_child2) &amp;
    );
</pre>
<p>So, you end up including extra tables without joining them. This situation does not make any sense, but unfortunately because of the definition of how RDBMS' work, it is required behaviour for it to give you a permutation of all of the unjoined tables. &lt;sigh&gt;</p> <h3>erase</h3>
<pre>   $storage-&gt;erase( @obj );
</pre>
<p>Removes objects from persistent storage. The objects remain present in transient storage.</p> <h3>tx_start</h3>
<pre>   $storage-&gt;tx_start();
</pre>
<p>Starts a new Tangram transaction. Tangram transactions can be nested, but currently this does not actually make SQL &quot;SAVEPOINT&quot;'s (for partial transaction rollback).</p>
<p>Instead, tangram maintains a transaction nesting count for each storage object and commits the operations only when that count reaches zero. This scheme makes it easy for a function to collaborate with its caller in the management of the &quot;internal connection&quot;.</p>
<p>Example:</p>

<pre>   sub f
   {
      $storage-&gt;tx_start();
      $storage-&gt;update( $homer );
      $storage-&gt;tx_commit(); # or perhaps rollback()
   }
   sub g
   {
      $storage-&gt;tx_start();
      f();
      $storage-&gt;update( $marge );
      $storage-&gt;tx_commit(); # or perhaps rollback()
   }
   f(); # 1
   g(); # 2
</pre>
<p>In (1), f() commits the changes to $homer directly to the database.</p>
<p>In (2), f() transparently reuses the transaction opened by g(). Changes to both $homer and $marge are committed to the database when g() calls <b>tx_commit()</b>.</p>
<p>By default with ACID compliant database back-ends (such as Pg, MySQL/InnoDB, Oracle and pretty much any commercial RDBMS), the first time you open a database connection, you are beginning a transaction. However, this is not the case with the Tangram::SQLite or Tangram::mysql back-ends, both of which do not implement transaction isolation; therefore it is not good to assume that the database can handle concurrent writing efficiently.</p>
<p>To be run safely on these non-compliant back-ends, you should explicitly &quot;tx_start()&quot; at the beginning of transaction blocks rather than relying on the default behaviour.</p> <h3>tx_commit</h3>
<pre>   $storage-&gt;tx_commit();
</pre>
<p>Commits the current Tangram transaction for this storage. If the transaction being committed is the outermost transaction for this storage, the DBI transaction is also committed.</p>
<p>When using the SQLite back-end, when the DBI transaction is committed, the connection is also marked read-only (ie, AutoCommit is enabled).</p> <h3>tx_rollback</h3>
<pre>   $storage-&gt;tx_rollback();
</pre>
<p>Rolls back the current Tangram transaction for this storage. If the transaction being rolled back is the outermost transaction for this storage, the DBI transaction is also rolled back.</p> <h3>tx_do</h3>
<pre>   $storage-&gt;tx_do( sub { ... } );
</pre>
<p>Executes CODEREF under the protection of a Tangram transaction and pass it @args in the argument list.</p>
<p>Rolls back the transaction if CODEREF dies; in which case the exception is re-thrown.</p>
<p>Returns the results of CODEREF, either as a scalar or as a list depending on the context in which tx_do was called.</p>
<p>Example:</p>

<pre>   $storage-&gt;tx_do(
      sub
      {
         $storage-&gt;update( $homer );
         # do things, die perhaps
         $storage-&gt;update( $marge );
      } );
</pre>
<p>Both $homer and $marge will be updated, or none will, depending on whether the anonymous subroutine passed to <b>tx_do()</b> dies.</p> <h3>unload</h3>
<pre>   $storage-&gt;unload( @obj );
</pre>
<p>Drops references to persistent objects present in memory. @objs may contain both objects and object ids. If @objs is empty, unloads all the objects loaded by this storage.</p>
<p>Storage keeps track of all the persistent objects that are present in memory, in order to make sure that loading the same object twice results in a single copy of the object.</p>
<p>As a consequence, these objects will not be reclaimed by Perl's automatic memory management mechanism until either <b>disconnect()</b> or <b>unload()</b> is called.</p>
<p><b>unload()</b> should be called only when no other references exist to persistent objects, otherwise the same object (in the database) may end up having two copies in transient storage, or vice versa!</p>
<p>In most cases, you never want to use this function - letting objects pass out of scope and be cleaned up is a much more natural way to let the object cache take care of itself.</p> <h3>unload_all( [ $notify_method ])</h3>
<p>Drops references to all objects in the object cache. If you pass a notify method, then this will be passed to all objects as they are dumped (so long as they &quot;-&gt;can()&quot; handle it). This can be used, for instance, with Class::Tangram objects to make sure all circular references in cached objects are cleared, if you pass &quot;clear_refs&quot; as the $notify_method.</p>
<p>Similar warnings apply to this function as &quot;$storage-&gt;unload()&quot;.</p>
<p>This function is particularly useful in OLTP (online transaction processing) servers. In those, it should be called before the first &quot;$storage-&gt;tx_start()&quot;, so that all objects are known to be &quot;fresh&quot; in the current transaction. Due to ACID guarantees of consistent reads etc (not on MySQL/MyISAM!), you should then not have the classic &quot;dirty read&quot; problem - so long as you wrap the entire transaction in a function that catches a failure on &quot;-e&lt;gt&quot;<b>tx_commit()</b>&gt; and attempts a retry (make sure to clear the cache again before a retry!).</p>
<p>You might also want to see your RDBMS manual under the topic of &quot;transaction isolation&quot;, in particular the SQL command &quot;SET TRANSACTION ISOLATION LEVEL&quot;.</p> <h3>disconnect</h3>
<pre>   $storage-&gt;disconnect();
</pre>
<p>Disconnects from the database. Drops references to persistent objects present in memory (see &quot;unload&quot;).</p>
