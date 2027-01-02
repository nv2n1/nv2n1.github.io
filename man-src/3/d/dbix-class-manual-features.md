---
title: "DBIx::Class::Manual::Features(3)"
name: "dbix-class-manual-features"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-features/"
description: "DBIx::Class::Manual::Features – A boatload of DBIx::Class features with links to respective documentation"
---

<p>DBIx::Class::Manual::Features – A boatload of DBIx::Class features with links to respective documentation</p> <h2>META</h2> <h3>Large Community</h3>
<p>There are hundres of DBIC contributors listed in <i>AUTHORS</i>. That ranges from documentation help, to test help, to added features, to entire database support.</p> <h3>Active Community</h3>
<p>Currently (June 9, 2010) 6 active branches (committed to in the last two weeks) in git. Last release (0.08122) had 14 new features, and 16 bug fixes. Of course that ebbs and flows &lt;https://metacpan.org/changes/distribution/DBIx-Class&gt;.)</p> <h3>Responsive Community</h3>
<dl> 
<dt>I needed MSSQL order-by support; the community helped me add support</dt> 
 
<dt>generally very welcoming of people willing to help</dt> 

</dl> <h2>General ORM</h2>
<p>These are things that are in most other ORMs, but are still reasons to use DBIC over raw SQL.</p> <h3>Cross DB</h3>
<p>The vast majority of code should run on all databases without needing tweaking</p> <h3>Basic CRUD</h3>
<dl> 
<dt>C - Create</dt> 
 
<dt>R - Retrieve</dt> 
 
<dt>U - Update</dt> 
 
<dt>D - Delete</dt> 

</dl> <h3>SQL: Create</h3>
<pre> my $sth = $dbh-&gt;prepare('
    INSERT INTO books
    (title, author_id)
    values (?,?)
 ');
 $sth-&gt;execute( 'A book title', $author_id );
</pre> <h3>DBIC: Create</h3>
<pre> my $book = $book_rs-&gt;create({
    title     =&gt; 'A book title',
    author_id =&gt; $author_id,
 });
</pre>
<p>See &quot;create&quot; in DBIx::Class::ResultSet</p>
<dl> 
<dt>No need to pair placeholders and values</dt> 
 
<dt>Automatically gets autoincremented id for you</dt> 
 
<dt>Transparently uses INSERT ... RETURNING for databases that support it</dt> 

</dl> <h3>SQL: Read</h3>
<pre> my $sth = $dbh-&gt;prepare('
    SELECT title,
    authors.name as author_name
    FROM books, authors
    WHERE books.author = authors.id
 ');
 while ( my $book = $sth-&gt;fetchrow_hashref ) {
   say &quot;Author of $book-&gt;{title} is $book-&gt;{author_name}&quot;;
 }
</pre> <h3>DBIC: Read</h3>
<pre> my $book = $book_rs-&gt;find($book_id);
</pre>
<p>or</p>

<pre> my $book = $book_rs-&gt;search({ title =&gt; 'A book title' }, { rows =&gt; 1 })-&gt;next;
</pre>
<p>or</p>

<pre> my @books = $book_rs-&gt;search({ author =&gt; $author_id })-&gt;all;
</pre>
<p>or</p>

<pre> while( my $book = $books_rs-&gt;next ) {
   printf &quot;Author of %s is %s\n&quot;, $book-&gt;title, $book-&gt;author-&gt;name;
 }
</pre>
<p>See &quot;find&quot; in DBIx::Class::ResultSet, &quot;search&quot; in DBIx::Class::ResultSet, &quot;next&quot; in DBIx::Class::ResultSet, and &quot;all&quot; in DBIx::Class::ResultSet</p>
<p><b>TMTOWTDI!</b></p> <h3>SQL: Update</h3>
<pre> my $update = $dbh-&gt;prepare('
    UPDATE books
    SET title = ?
    WHERE id = ?
 ');
 $update-&gt;execute( 'New title', $book_id );
</pre> <h3>DBIC: Update</h3>
<pre> $book-&gt;update({ title =&gt; 'New title' });
</pre>
<p>See &quot;update&quot; in DBIx::Class::Row</p>
<p>Will not update unless value changes</p> <h3>SQL: Delete</h3>
<pre> my $delete = $dbh-&gt;prepare('DELETE FROM books WHERE id = ?');
 $delete-&gt;execute($book_id);
</pre> <h3>DBIC: Delete</h3>
<pre> $book-&gt;delete
</pre>
<p>See &quot;delete&quot; in DBIx::Class::Row</p> <h3>SQL: Search</h3>
<pre> my $sth = $dbh-&gt;prepare('
   SELECT title,
   authors.name as author_name
   FROM books
   WHERE books.name LIKE &quot;%monte cristo%&quot; AND
   books.topic = &quot;jailbreak&quot;
 ');
</pre> <h3>DBIC: Search</h3>
<pre> my $book = $book_rs-&gt;search({
    'me.name'  =&gt; { -like =&gt; '%monte cristo%' },
    'me.topic' =&gt; 'jailbreak',
 })-&gt;next;
</pre>
<dl> 
<dt>See SQL::Abstract::Classic, &quot;next&quot; in DBIx::Class::ResultSet, and &quot;search&quot; in DBIx::Class::ResultSet</dt> 
 
<dt>(kinda) introspectible</dt> 
 
<dt>Prettier than SQL</dt> 

</dl> <h3>OO Overridability</h3>
<dl> 
<dt>Override new if you want to do validation</dt> 
 
<dt>Override delete if you want to disable deletion</dt> 
 
<dt>and on and on</dt> 

</dl> <h3>Convenience Methods</h3>
<dl> 
<dt>&quot;find_or_create&quot; in DBIx::Class::ResultSet</dt> 
 
<dt>&quot;update_or_create&quot; in DBIx::Class::ResultSet</dt> 

</dl> <h3>Non-column methods</h3>
<p>Need a method to get a user's gravatar URL? Add a &quot;gravatar_url&quot; method to the Result class</p> <h3>RELATIONSHIPS</h3>
<dl> 
<dt>&quot;belongs_to&quot; in DBIx::Class::Relationship</dt> 
 
<dt>&quot;has_many&quot; in DBIx::Class::Relationship</dt> 
 
<dt>&quot;might_have&quot; in DBIx::Class::Relationship</dt> 
 
<dt>&quot;has_one&quot; in DBIx::Class::Relationship</dt> 
 
<dt>&quot;many_to_many&quot; in DBIx::Class::Relationship</dt> 
 
<dt>SET AND FORGET</dt> 

</dl> <h2>DBIx::Class Specific Features</h2>
<p>These things may be in other ORM's, but they are very specific, so doubtful</p> <h3>-&gt;deploy</h3>
<p>Create a database from your DBIx::Class schema.</p>

<pre> my $schema = Frew::Schema-&gt;connect( $dsn, $user, $pass );
 $schema-&gt;deploy
</pre>
<p>See &quot;deploy&quot; in DBIx::Class::Schema.</p>
<p>See also: DBIx::Class::DeploymentHandler</p> <h3>Schema::Loader</h3>
<p>Create a DBIx::Class schema from your database.</p>

<pre> package Frew::Schema;
 use strict;
 use warnings;
 use base 'DBIx::Class::Schema::Loader';
 __PACKAGE__-&gt;loader_options({
    naming =&gt; 'v7',
    debug  =&gt; $ENV{DBIC_TRACE},
 });
 1;
 # elsewhere...
 my $schema = Frew::Schema-&gt;connect( $dsn, $user, $pass );
</pre>
<p>See DBIx::Class::Schema::Loader and &quot;CONSTRUCTOR OPTIONS&quot; in DBIx::Class::Schema::Loader::Base.</p> <h3>Populate</h3>
<p>Made for inserting lots of rows very quickly into database</p>

<pre> $schema-&gt;populate([ Users =&gt;
    [qw( username password )],
    [qw( frew     &gt;=4char$ )],
    [qw(      ...          )],
    [qw(      ...          )],
 );
</pre>
<p>See &quot;populate&quot; in DBIx::Class::Schema</p>
<p>I use populate here &lt;http://blog.afoolishmanifesto.com/archives/1255&gt; to export our whole (200M~) db to SQLite</p> <h3>Multicreate</h3>
<p>Create an object and its related objects all at once</p>

<pre> $schema-&gt;resultset('Author')-&gt;create({
    name =&gt; 'Stephen King',
    books =&gt; [{ title =&gt; 'The Dark Tower' }],
    address =&gt; {
       street =&gt; '123 Turtle Back Lane',
       state  =&gt; { abbreviation =&gt; 'ME' },
       city   =&gt; { name =&gt; 'Lowell'     },
    },
 });
</pre>
<p>See &quot;create&quot; in DBIx::Class::ResultSet</p>
<dl> 
<dt>books is a has_many</dt> 
 
<dt>address is a belongs_to which in turn belongs to state and city each</dt> 
 
<dt>for this to work right state and city must mark abbreviation and name as unique</dt> 

</dl> <h3>Extensible</h3>
<p>DBIx::Class helped pioneer fast MI in Perl 5 with Class::C3, so it is made to allow extensions to nearly every part of it.</p> <h3>Extensibility example: DBIx::Class::Helpers</h3>
<dl> 
<dt>DBIx::Class::Helper::ResultSet::IgnoreWantarray</dt> 
 
<dt>DBIx::Class::Helper::ResultSet::Random</dt> 
 
<dt>DBIx::Class::Helper::ResultSet::SetOperations</dt> 
 
<dt>DBIx::Class::Helper::Row::JoinTable</dt> 
 
<dt>DBIx::Class::Helper::Row::NumifyGet</dt> 
 
<dt>DBIx::Class::Helper::Row::SubClass</dt> 
 
<dt>DBIx::Class::Helper::Row::ToJSON</dt> 
 
<dt>DBIx::Class::Helper::Row::StorageValues</dt> 
 
<dt>DBIx::Class::Helper::Row::OnColumnChange</dt> 

</dl> <h3>Extensibility example: DBIx::Class::TimeStamp</h3>
<dl> 
<dt>See DBIx::Class::TimeStamp</dt> 
 
<dt>Cross DB</dt> 
 
<dt>set_on_create</dt> 
 
<dt>set_on_update</dt> 

</dl> <h3>Extensibility example: Kioku</h3>
<dl> 
<dt>See DBIx::Class::Schema::KiokuDB</dt> 
 
<dt>Kioku is the new hotness</dt> 
 
<dt>Mix RDBMS with Object DB</dt> 

</dl> <h3>Result vs ResultSet</h3>
<dl> 
<dt>Result == Row</dt> 
 
<dt>ResultSet == Query Plan</dt> 

</dl> <dl> 
<dt>Internal Join Optimizer for all DB's (!!!)</dt> 

</dl> 
<dl> 
<dt>(less important but...)</dt> 
 
<dt>ResultSource == Queryable collection of rows (Table, View, etc)</dt> 
 
<dt>Storage == Database</dt> 
 
<dt>Schema == associates a set of ResultSources with a Storage</dt> 

</dl> <h3>ResultSet methods</h3>
<pre> package MyApp::Schema::ResultSet::Book;
 use strict;
 use warnings;
 use base 'DBIx::Class::ResultSet';
 sub good {
    my $self = shift;
    $self-&gt;search({
       $self-&gt;current_source_alias . '.rating' =&gt; { '&gt;=' =&gt; 4 }
    })
 };
 sub cheap {
    my $self = shift;
    $self-&gt;search({
       $self-&gt;current_source_alias . '.price' =&gt; { '&lt;=' =&gt; 5}
    })
 };
 # ...
 1;
</pre>
<p>See &quot;Predefined searches&quot; in DBIx::Class::Manual::Cookbook</p>
<dl> 
<dt>All searches should be ResultSet methods</dt> 
 
<dt>Name has obvious meaning</dt> 
 
<dt>&quot;current_source_alias&quot; in DBIx::Class::ResultSet helps things to work no matter what</dt> 

</dl> <h3>ResultSet method in Action</h3>
<pre> $schema-&gt;resultset('Book')-&gt;good
</pre> <h3>ResultSet Chaining</h3>
<pre> $schema-&gt;resultset('Book')
    -&gt;good
    -&gt;cheap
    -&gt;recent
</pre> <h3>search_related</h3>
<pre> my $score = $schema-&gt;resultset('User')
    -&gt;search({'me.userid' =&gt; 'frew'})
    -&gt;related_resultset('access')
    -&gt;related_resultset('mgmt')
    -&gt;related_resultset('orders')
    -&gt;telephone
    -&gt;search_related( shops =&gt; {
       'shops.datecompleted' =&gt; {
          -between =&gt; ['2009-10-01','2009-10-08']
       }
    })-&gt;completed
    -&gt;related_resultset('rpt_score')
    -&gt;search(undef, { rows =&gt; 1})
    -&gt;get_column('raw_scores')
    -&gt;next;
</pre>
<p>The SQL that this produces (with placeholders filled in for clarity's sake) on our system (Microsoft SQL) is:</p>

<pre> SELECT raw_scores
   FROM (
     SELECT raw_scores, ROW_NUMBER() OVER (
         ORDER BY (
             SELECT (1)
           )
       ) AS rno__row__index
       FROM (
         SELECT rpt_score.raw_scores
           FROM users me
           JOIN access access
             ON access.userid = me.userid
           JOIN mgmt mgmt
             ON mgmt.mgmtid = access.mgmtid
           JOIN [order] orders
             ON orders.mgmtid = mgmt.mgmtid
           JOIN shop shops
             ON shops.orderno = orders.orderno
           JOIN rpt_scores rpt_score
             ON rpt_score.shopno = shops.shopno
         WHERE (
           datecompleted IS NOT NULL AND
           (
             (shops.datecompleted BETWEEN '2009-10-01' AND '2009-10-08')  AND
             (type = '1' AND me.userid = 'frew')
           )
         )
       ) rpt_score
   ) rpt_score
 WHERE rno__row__index BETWEEN 1 AND 1
</pre>
<p>See: &quot;related_resultset&quot; in DBIx::Class::ResultSet, &quot;search_related&quot; in DBIx::Class::ResultSet, and &quot;get_column&quot; in DBIx::Class::ResultSet.</p> <h3>bonus rel methods</h3>
<pre> my $book = $author-&gt;create_related(
    books =&gt; {
       title =&gt; 'Another Discworld book',
    }
 );
 my $book2 = $pratchett-&gt;add_to_books({
    title =&gt; 'MOAR Discworld book',
 });
</pre>
<p>See &quot;create_related&quot; in DBIx::Class::Relationship::Base and &quot;add_to_$rel&quot; in DBIx::Class::Relationship::Base</p>
<p>Note that it automatically fills in foreign key for you</p> <h3>Excellent Transaction Support</h3>
<pre> $schema-&gt;txn_do(sub {
    ...
 });
 $schema-&gt;txn_begin; # &lt;-- low level
 # ...
 $schema-&gt;txn_commit;
</pre>
<p>See &quot;txn_do&quot; in DBIx::Class::Schema, &quot;txn_begin&quot; in DBIx::Class::Schema, and &quot;txn_commit&quot; in DBIx::Class::Schema.</p> <h3>InflateColumn</h3>
<pre> package Frew::Schema::Result::Book;
 use strict;
 use warnings;
 use base 'DBIx::Class::Core';
 use DateTime::Format::MySQL;
 # Result code here
 __PACKAGE__-&gt;load_components('InflateColumn');
 __PACKAGE__-&gt;inflate_column(
    date_published =&gt; {
       inflate =&gt; sub { DateTime::Format::MySQL-&gt;parse_date( shift ) },
       deflate =&gt; sub { shift-&gt;ymd },
    },
 );
</pre>
<p>See DBIx::Class::InflateColumn, &quot;inflate_column&quot; in DBIx::Class::InflateColumn, and DBIx::Class::InflateColumn::DateTime.</p> <h3>InflateColumn: deflation</h3>
<pre> $book-&gt;date_published(DateTime-&gt;now);
 $book-&gt;update;
</pre> <h3>InflateColumn: inflation</h3>
<pre> say $book-&gt;date_published-&gt;month_abbr; # Nov
</pre> <h3>FilterColumn</h3>
<pre> package Frew::Schema::Result::Book;
 use strict;
 use warnings;
 use base 'DBIx::Class::Core';
 # Result code here
 __PACKAGE__-&gt;load_components('FilterColumn');
 __PACKAGE__-&gt;filter_column(
    length =&gt; {
       to_storage   =&gt; 'to_metric',
       from_storage =&gt; 'to_imperial',
    },
 );
 sub to_metric   { $_[1] * .305 }
 sub to_imperial { $_[1] * 3.28 }
</pre>
<p>See DBIx::Class::FilterColumn and &quot;filter_column&quot; in DBIx::Class::FilterColumn</p> <h3>ResultSetColumn</h3>
<pre> my $rsc = $schema-&gt;resultset('Book')-&gt;get_column('price');
 $rsc-&gt;first;
 $rsc-&gt;all;
 $rsc-&gt;min;
 $rsc-&gt;max;
 $rsc-&gt;sum;
</pre>
<p>See DBIx::Class::ResultSetColumn</p> <h3>Aggregates</h3>
<pre> my @res = $rs-&gt;search(undef, {
    select   =&gt; [
       'price',
       'genre',
       { max =&gt; price },
       { avg =&gt; price },
    ],
    as       =&gt; [
       qw(price genre max_price avg_price)
    ],
    group_by =&gt; [qw(price genre)],
 });
 for (@res) {
    say $_-&gt;price . ' ' . $_-&gt;genre;
    say $_-&gt;get_column('max_price');
    say $_-&gt;get_column('avg_price');
 }
</pre>
<p>See &quot;select&quot; in DBIx::Class::ResultSet, &quot;as&quot; in DBIx::Class::ResultSet, and &quot;group_by&quot; in DBIx::Class::ResultSet</p>
<dl> 
<dt>Careful, get_column can basically mean <b>three</b> things</dt> 
 
<dt>private in which case you should use an accessor</dt> 
 
<dt>public for what there is no accessor for</dt> 
 
<dt>public for get resultset column (prev example)</dt> 

</dl> <h3>HRI</h3>
<pre> $rs-&gt;search(undef, {
   result_class =&gt; 'DBIx::Class::ResultClass::HashRefInflator',
 });
</pre>
<p>See &quot;result_class&quot; in DBIx::Class::ResultSet and DBIx::Class::ResultClass::HashRefInflator.</p>
<dl> 
<dt>Easy on memory</dt> 
 
<dt>Mega fast</dt> 
 
<dt>Great for quick debugging</dt> 
 
<dt>Great for performance tuning (we went from 2m to &lt; 3s)</dt> 

</dl> <h3>Subquery Support</h3>
<pre> my $inner_query = $schema-&gt;resultset('Artist')
    -&gt;search({
     name =&gt; [ 'Billy Joel', 'Brittany Spears' ],
 })-&gt;get_column('id')-&gt;as_query;
 my $rs = $schema-&gt;resultset('CD')-&gt;search({
     artist_id =&gt; { -in =&gt; $inner_query },
 });
</pre>
<p>See &quot;Subqueries&quot; in DBIx::Class::Manual::Cookbook</p> <h3>Bare SQL w/ Placeholders</h3>
<pre> $rs-&gt;update({
    # !!! SQL INJECTION VECTOR
    price =&gt; \&quot;price + $inc&quot;, # DON'T DO THIS
 });
</pre>
<p>Better:</p>

<pre> $rs-&gt;update({
    price =&gt; \['price + ?', [inc =&gt; $inc]],
 });
</pre>
<p>See &quot;Literal SQL with placeholders and bind values (subqueries)&quot; in SQL::Abstract::Classic</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
