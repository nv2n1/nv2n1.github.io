---
title: "Class::DBI::Sweet(3)"
name: "class-dbi-sweet"
section: "3"
letter: "c"
url: "/docs/linux/man/3-class-dbi-sweet/"
description: "Class::DBI::Sweet provides convenient count, search, page, and cache functions in a sweet package."
---

<pre>    Class::DBI::Sweet - Making sweet things sweeter
</pre> <h2>SYNOPSIS</h2>
<pre><code>    package MyApp::DBI;
    use base 'Class::DBI::Sweet';
    MyApp::DBI-&gt;connection('dbi:driver:dbname', 'username', 'password');
    package MyApp::Article;
    use base 'MyApp::DBI';
    use DateTime;
    __PACKAGE__-&gt;table('article');
    __PACKAGE__-&gt;columns( Primary   =&gt; qw[ id ] );
    __PACKAGE__-&gt;columns( Essential =&gt; qw[ title created_on created_by ] );
    __PACKAGE__-&gt;has_a(
        created_on =&gt; 'DateTime',
        inflate    =&gt; sub { DateTime-&gt;from_epoch( epoch =&gt; shift ) },
        deflate    =&gt; sub { shift-&gt;epoch }
    );
    # Simple search
    MyApp::Article-&gt;search( created_by =&gt; 'sri', { order_by =&gt; 'title' } );
    MyApp::Article-&gt;count( created_by =&gt; 'sri' );
    MyApp::Article-&gt;page( created_by =&gt; 'sri', { page =&gt; 5 } );
    MyApp::Article-&gt;retrieve_all( order_by =&gt; 'created_on' );
    # More powerful search with deflating
    $criteria = {
        created_on =&gt; {
            -between =&gt; [
                DateTime-&gt;new( year =&gt; 2004 ),
                DateTime-&gt;new( year =&gt; 2005 ),
            ]
        },
        created_by =&gt; [ qw(chansen draven gabb jester sri) ],
        title      =&gt; {
            -like  =&gt; [ qw( perl% catalyst% ) ]
        }
    };
    MyApp::Article-&gt;search( $criteria, { rows =&gt; 30 } );
    MyApp::Article-&gt;count($criteria);
    MyApp::Article-&gt;page( $criteria, { rows =&gt; 10, page =&gt; 2 } );
    MyApp::Article-&gt;retrieve_next( $criteria,
                                     { order_by =&gt; 'created_on' } );
    MyApp::Article-&gt;retrieve_previous( $criteria,
                                         { order_by =&gt; 'created_on' } );
    MyApp::Article-&gt;default_search_attributes(
                                         { order_by =&gt; 'created_on' } );
    # Automatic joins for search and count
    MyApp::CD-&gt;has_many(tracks =&gt; 'MyApp::Track');
    MyApp::CD-&gt;has_many(tags =&gt; 'MyApp::Tag');
    MyApp::CD-&gt;has_a(artist =&gt; 'MyApp::Artist');
    MyApp::CD-&gt;might_have(liner_notes
        =&gt; 'MyApp::LinerNotes' =&gt; qw/notes/);
    MyApp::Artist-&gt;search({ 'cds.year' =&gt; $cd }, # $cd-&gt;year subtituted
                                  { order_by =&gt; 'artistid DESC' });
    my ($tag) = $cd-&gt;tags; # Grab first tag off CD
    my ($next) = $cd-&gt;retrieve_next( { 'tags.tag' =&gt; $tag },
                                       { order_by =&gt; 'title' } );
    MyApp::CD-&gt;search( { 'liner_notes.notes' =&gt; { "!=" =&gt; undef } } );
    MyApp::CD-&gt;count(
           { 'year' =&gt; { '&gt;', 1998 }, 'tags.tag' =&gt; 'Cheesy',
               'liner_notes.notes' =&gt; { 'like' =&gt; 'Buy%' } } );
    # Multi-step joins
    MyApp::Artist-&gt;search({ 'cds.tags.tag' =&gt; 'Shiny' });
    # Retrieval with pre-loading
    my ($cd) = MyApp::CD-&gt;search( { ... },
                       { prefetch =&gt; [ qw/artist liner_notes/ ] } );
    $cd-&gt;artist # Pre-loaded
    # Caching of resultsets (*experimental*)
    __PACKAGE__-&gt;default_search_attributes( { use_resultset_cache =&gt; 1 } );</code></pre><h2>DESCRIPTION</h2>
<p>Class::DBI::Sweet provides convenient count, search, page, and cache functions in a sweet package. It integrates these functions with &quot;Class::DBI&quot; in a convenient and efficient way.</p> <h2>RETRIEVING OBJECTS</h2>
<p>All retrieving methods can take the same criteria and attributes. Criteria is the only required parameter.</p> <h3>criteria</h3>
<p>Can be a hash, hashref, or an arrayref. Takes the same options as the SQL::Abstract::Classic &quot;where&quot; method. If values contain any objects, they will be deflated before querying the database.</p> <h3>attributes</h3>
<dl> 
<dt>case, cmp, convert, and logic</dt> 
<dd>These attributes are passed to SQL::Abstract::Classic's constuctor and alter the behavior of the criteria.  <pre>    { cmp =&gt; 'like' }
    </pre> </dd> 
<dt>order_by</dt> 
<dd>Specifies the sort order of the results.  <pre>    { order_by =&gt; 'created_on DESC' }
    </pre> </dd> 
<dt>rows</dt> 
<dd>Specifies the maximum number of rows to return. Currently supported RDBMs are Interbase, MaxDB, MySQL, PostgreSQL and SQLite. For other RDBMs, it will be emulated.  <pre>    { rows =&gt; 10 }
    </pre> </dd> 
<dt>offset</dt> 
<dd>Specifies the offset of the first row to return. Defaults to 0 if unspecified.  <pre>    { offset =&gt; 0 }
    </pre> </dd> 
<dt>page</dt> 
<dd>Specifies the current page in &quot;page&quot;. Defaults to 1 if unspecified.  <pre>    { page =&gt; 1 }
    </pre> </dd> 
<dt>prefetch</dt> 
<dd>Specifies a listref of relationships to prefetch. These must be has_a or might_haves or Sweet will throw an error. This will cause Sweet to do a join across to the related tables in order to return the related object without a second trip to the database. All 'Essential' columns of the foreign table are retrieved.  <pre>    { prefetch =&gt; [ qw/some_rel some_other_rel/ ] }
    </pre> <p>Sweet constructs the joined SQL statement by aliasing the columns in each table and prefixing the column name with 'sweet__N_' where N is a counter starting at 1. Note that if your database has a column length limit (for example, Oracle's limit is 30) and you use long column names in your application, Sweet's addition of at least 9 extra characters to your column name may cause database errors.</p> </dd> 
<dt>use_resultset_cache</dt> 
<dd>Enables the resultset cache. This is a little experimental and massive gotchas may rear their ugly head at some stage, but it does seem to work pretty well. <p>For best results, the resultset cache should only be used selectively on queries where you experience performance problems. Enabling it for every single query in your application will most likely cause a drop in performance as the cache overhead is greater than simply fetching the data from the database.</p> </dd> 
<dt>profile_cache</dt> 
<dd>Records cache hits/misses and what keys they were for in -&gt;profiling_data. Note that this is class metadata so if you don't want it to be global for Sweet you need to do  <pre>    __PACKAGE__-&gt;profiling_data({ });
    </pre> <p>in either your base class or your table classes to taste.</p> </dd> 
<dt>disable_sql_paging</dt> 
<dd>Disables the use of paging in SQL statements if set, forcing Sweet to emulate paging by slicing the iterator at the end of -&gt;search (which it normally only uses as a fallback mechanism). Useful for testing or for causing the entire query to be retrieved initially when the resultset cache is used. <p>This is also useful when using custom SQL via &quot;set_sql&quot; and setting &quot;sql_method&quot; (see below) where a COUNT(*) may not make sense (i.e. when the COUNT(*) might be as expensive as just running the full query and just slicing the iterator).</p> </dd> 
<dt>sql_method</dt> 
<dd>This sets the name of the sql fragment to use as previously set by a &quot;set_sql&quot; call. The default name is &quot;Join_Retrieve&quot; and the associated default sql fragment set in this class is:  <pre>    __PACKAGE__-&gt;set_sql( Join_Retrieve =&gt; &lt;&lt;'SQL' );
    SELECT __ESSENTIAL(me)__%s
    FROM   %s
    WHERE  %s
    SQL
    </pre> <p>You may override this in your table or base class using the same name and CDBI::Sweet will use your custom fragment, instead.</p> <p>If you need to use more than one sql fragment in a given class you may create a new sql fragment and then specify its name using the &quot;sql_method&quot; attribute.</p> <p>The %s strings are replaced by sql parts as described in Ima::DBI. See &quot;statement_order&quot; for the sql part that replaces each instance of %s.</p> <p>In addition, the associated statment for COUNT(*) statement has &quot;_Count&quot; appended to the sql_method name. Only &quot;from&quot; and &quot;where&quot; are passed to the sprintf function.</p> <p>The default sql fragment used for &quot;Join_Retrieve&quot; is:</p>  <pre>    __PACKAGE__-&gt;set_sql( Join_Retrieve_Count =&gt; &lt;&lt;'SQL' );
    SELECT COUNT(*)
    FROM   %s
    WHERE  %s
    SQL
    </pre> <p>If you create a custom sql method (and set the &quot;sql_method&quot; attribute) then you will likely need to also create an associated _Count fragment. If you do not have an associated _Count, and wish to call the &quot;page&quot; method, then set &quot;disable_sql_paging&quot; to true and your result set from the select will be spliced to return the page you request.</p> <p>Here's an example.</p> <p>Assume a CD has_a Artist (and thus Artists have_many CDs), and you wish to return a list of artists and how many CDs each have:</p> <p>In package MyDB::Artist</p>  <pre>    __PACKAGE__-&gt;columns( TEMP =&gt; 'cd_count');
    __PACKAGE__-&gt;set_sql( 'count_by_cd', &lt;&lt;'');
        SELECT      __ESSENTIAL(me)__, COUNT(cds.cdid) as cd_count
        FROM        %s                  -- (&quot;from&quot;)
        WHERE       %s                  -- (&quot;where&quot;)
        GROUP BY    __ESSENTIAL(me)__
        %s %s                           -- (&quot;limit&quot; and &quot;order_by&quot;)
    </pre> <p>Then in your application code:</p>  <pre>    my ($pager, $iterator) = MyDB::Artist-&gt;page(
        {
            'cds.title'    =&gt; { '!=', undef },
        },
        {
            sql_method          =&gt; 'count_by_cd',
            statement_order     =&gt; [qw/ from where limit order_by / ],
            disable_sql_paging  =&gt; 1,
            order_by            =&gt; 'cd_count desc',
            rows                =&gt; 10,
            page                =&gt; 1,
        } );
    </pre> <p>The above generates the following SQL:</p>  <pre>    SELECT      me.artistid, me.name, COUNT(cds.cdid) as cd_count
    FROM        artist me, cd cds
    WHERE       ( cds.title IS NOT NULL ) AND me.artistid = cds.artist
    GROUP BY    me.artistid, me.name
    ORDER BY    cd_count desc
    </pre> <p>The one caveat is that Sweet cannot figure out the has_many joins unless you specify them in the $criteria. In the previous example that's done by asking for all cd titles that are not null (which should be all).</p> <p>To fetch a list like above but limited to cds that were created before the year 2000, you might do:</p>  <pre>    my ($pager, $iterator) = MyDB::Artist-&gt;page(
        {
            'cds.year'  =&gt; { '&lt;', 2000 },
        },
        {
            sql_method          =&gt; 'count_by_cd',
            statement_order     =&gt; [qw/ from where limit order_by / ],
            disable_sql_paging  =&gt; 1,
            order_by            =&gt; 'cd_count desc',
            rows                =&gt; 10,
            page                =&gt; 1,
        } );
    </pre> </dd> 
<dt>statement_order</dt> 
<dd>Specifies a list reference of SQL parts that are replaced in the SQL fragment (which is defined with &quot;sql_method&quot; above). The available SQL parts are:  <pre>    prefetch_cols from where order_by limit sql prefetch_names
    </pre> <p>The &quot;sql&quot; part is shortcut notation for these three combined:</p>  <pre>    where order_by limit
    </pre> <p>Prefecch_cols are the columns selected when a prefetch is speccified -- use in the SELECT. Prefetch_names are just the column names for use in GROUP BY.</p> <p>This is useful when statement order needs to be changed, such as when using a GROUP BY:</p> </dd>
</dl> <h3>count</h3>
<p>Returns a count of the number of rows matching the criteria. &quot;count&quot; will discard &quot;offset&quot;, &quot;order_by&quot;, and &quot;rows&quot;.</p>

<pre>    $count = MyApp::Article-&gt;count(%criteria);
</pre> <h3>search</h3>
<p>Returns an iterator in scalar context, or an array of objects in list context.</p>

<pre>    @objects  = MyApp::Article-&gt;search(%criteria);
    $iterator = MyApp::Article-&gt;search(%criteria);
</pre> <h3>search_like</h3>
<p>As search but adds the attribute { cmp =&gt; 'like' }.</p> <h3>page</h3>
<p>Retuns a page object and an iterator. The page object is an instance of Data::Page.</p>

<pre>    ( $page, $iterator )
        = MyApp::Article-&gt;page( $criteria, { rows =&gt; 10, page =&gt; 2 );
    printf( &quot;Results %d - %d of %d Found\n&quot;,
        $page-&gt;first, $page-&gt;last, $page-&gt;total_entries );
</pre> <h3>pager</h3>
<p>An alias to page.</p> <h3>retrieve_all</h3>
<p>Same as &quot;Class::DBI&quot; with addition that it takes &quot;attributes&quot; as arguments, &quot;attributes&quot; can be a hash or a hashref.</p>

<pre>    $iterator = MyApp::Article-&gt;retrieve_all( order_by =&gt; 'created_on' );
</pre> <h3>retrieve_next</h3>
<p>Returns the next record after the current one according to the order_by attribute (or primary key if no order_by specified) matching the criteria. Must be called as an object method.</p> <h3>retrieve_previous</h3>
<p>As retrieve_next but retrieves the previous record.</p> <h2>CACHING OBJECTS</h2>
<p>Objects will be stored deflated in cache. Only &quot;Primary&quot; and &quot;Essential&quot; columns will be cached.</p> <h3>cache</h3>
<p>Class method: if this is set caching is enabled. Any cache object that has a &quot;get&quot;, &quot;set&quot;, and &quot;remove&quot; method is supported.</p>

<pre>    __PACKAGE__-&gt;cache(
        Cache::FastMmap-&gt;new(
            share_file =&gt; '/tmp/cdbi',
            expire_time =&gt; 3600
        )
    );
</pre> <h3>cache_key</h3>
<p>Returns a cache key for an object consisting of class and primary keys.</p> <h3>Overloaded methods</h3>
<dl> 
<dt>_init</dt> 
<dd>Overrides &quot;Class::DBI&quot;'s internal cache. On a cache hit, it will return a cached object; on a cache miss it will create an new object and store it in the cache.</dd> 
<dt>create</dt> 
 
<dt>insert</dt> 
<dd>All caches for this table are marked stale and will be re-cached on next retrieval. create is an alias kept for backwards compatibility.</dd> 
<dt>retrieve</dt> 
<dd>On a cache hit the object will be inflated by the &quot;select&quot; trigger and then served.</dd> 
<dt>update</dt> 
<dd>Object is removed from the cache and will be cached on next retrieval.</dd> 
<dt>delete</dt> 
<dd>Object is removed from the cache.</dd>
</dl> <h2>UNIVERSALLY UNIQUE IDENTIFIERS</h2>
<p>If enabled a UUID string will be generated for primary column. A CHAR(36) column is suitable for storage.</p>

<pre>    __PACKAGE__-&gt;sequence('uuid');
</pre> <h2>MAINTAINERS</h2>
<p>Fred Moyer &lt;fred@redhotpenguin.com&gt;</p> <h2>AUTHORS</h2>
<p>Christian Hansen &lt;ch@ngmedia.com&gt;</p>
<p>Matt S Trout &lt;mstrout@cpan.org&gt;</p>
<p>Andy Grundman &lt;andy@hybridized.org&gt;</p> <h2>THANKS TO</h2>
<p>Danijel Milicevic, Jesse Sheidlower, Marcus Ramberg, Sebastian Riedel, Viljo Marrandi, Bill Moseley</p> <h2>SUPPORT</h2>
<p>#catalyst on &lt;irc://irc.perl.org&gt;</p>
<p>&lt;http://lists.rawmode.org/mailman/listinfo/catalyst&gt;</p>
<p>&lt;http://lists.rawmode.org/mailman/listinfo/catalyst-dev&gt;</p> <h2>LICENSE</h2>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Class::DBI</p>
<p>Data::Page</p>
<p>Data::UUID</p>
<p>SQL::Abstract</p>
<p>Catalyst</p>
<p>&lt;http://cpan.robm.fastmail.fm/cache_perf.html&gt; A comparison of different caching modules for perl.</p>
