---
title: "DBIx::Class::Manual::FAQ(3)"
name: "dbix-class-manual-faq"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-manual-faq/"
description: "DBIx::Class::Manual::FAQ – Frequently Asked Questions (in theory)"
---

<p>DBIx::Class::Manual::FAQ – Frequently Asked Questions (in theory)</p> <h2>DESCRIPTION</h2>
<p>This document is intended as an anti-map of the documentation. If you know what you want to do, but not how to do it in DBIx::Class, then look here. It does <b>not</b> contain much code or examples, it just gives explanations and pointers to the correct pieces of documentation to read.</p> <h2>FAQs</h2>
<p>How Do I:</p> <h3>Getting started</h3>
<dl> 
<dt>.. create a database to use?</dt> 
<dd>First, choose a database. For testing/experimenting, we recommend DBD::SQLite, which is a self-contained small database (i.e. all you need to do is to install DBD::SQLite from CPAN, and it works). <p>Next, spend some time defining which data you need to store, and how it relates to the other data you have. For some help on normalisation, go to &lt;http://b62.tripod.com/doc/dbbase.htm&gt;.</p> <p>Now, decide whether you want to have the database itself be the definitive source of information about the data layout, or your DBIx::Class schema. If it's the former, look up the documentation for your database, eg. &lt;http://sqlite.org/lang_createtable.html&gt;, on how to create tables, and start creating them. For a nice universal interface to your database, you can try DBI::Shell. If you decided on the latter choice, read the FAQ on setting up your classes manually, and the one on creating tables from your schema.</p> </dd> 
<dt>.. use DBIx::Class with Catalyst?</dt> 
<dd>Install Catalyst::Model::DBIC::Schema from CPAN. See its documentation, or below, for further details.</dd> 
<dt>.. set up my DBIx::Class classes automatically from my database?</dt> 
<dd>Install DBIx::Class::Schema::Loader from CPAN, and read its documentation.</dd> 
<dt>.. set up my DBIx::Class classes manually?</dt> 
<dd>Look at the DBIx::Class::Manual::Example and come back here if you get lost.</dd> 
<dt>.. create my database tables from my DBIx::Class schema?</dt> 
<dd>Create your classes manually, as above. Write a script that calls &quot;deploy&quot; in DBIx::Class::Schema. See there for details, or the DBIx::Class::Manual::Cookbook.</dd> 
<dt>.. store/retrieve Unicode data in my database?</dt> 
<dd>Make sure you database supports Unicode and set the connect attributes appropriately - see &quot;Using Unicode&quot; in DBIx::Class::Manual::Cookbook</dd> 
<dt>.. connect to my database?</dt> 
<dd>Once you have created all the appropriate table/source classes, and an overall Schema class, you can start using them in an application. To do this, you need to create a central Schema object, which is used to access all the data in the various tables. See &quot;connect&quot; in DBIx::Class::Schema for details. The actual connection does not happen until you actually request data, so don't be alarmed if the error from incorrect connection details happens a lot later.</dd> 
<dt>.. use DBIx::Class across multiple databases?</dt> 
<dd>If your database server allows you to run queries across multiple databases at once, then so can DBIx::Class. All you need to do is make sure you write the database name as part of the table call. Eg:  <pre>  __PACKAGE__-&gt;table('mydb.mytablename');
    </pre> <p>And load all the Result classes for both / all databases by calling &quot;load_namespaces&quot; in DBIx::Class::Schema.</p> </dd> 
<dt>.. use DBIx::Class across PostgreSQL/DB2/Oracle schemas?</dt> 
<dd>Add the name of the schema to the table name, when invoking table, and make sure the user you are about to connect as has permissions to read/write all the schemas/tables as necessary.</dd>
</dl> <h3>Relationships</h3>
<dl> 
<dt>.. tell DBIx::Class about relationships between my tables?</dt> 
<dd>There are a variety of relationship types that come pre-defined for you to use. These are all listed in DBIx::Class::Relationship. If you need a non-standard type, or more information, look in DBIx::Class::Relationship::Base.</dd> 
<dt>.. define a one-to-many relationship?</dt> 
<dd>This is called a &quot;has_many&quot; relationship on the one side, and a &quot;belongs_to&quot; relationship on the many side. Currently these need to be set up individually on each side. See DBIx::Class::Relationship for details.</dd> 
<dt>.. define a relationship where this table contains another table's primary key? (foreign key)</dt> 
<dd>Create a &quot;belongs_to&quot; relationship for the field containing the foreign key. See &quot;belongs_to&quot; in DBIx::Class::Relationship.</dd> 
<dt>.. define a foreign key relationship where the key field may contain NULL?</dt> 
<dd>Just create a &quot;belongs_to&quot; relationship, as above. If the column is NULL then the inflation to the foreign object will not happen. This has a side effect of not always fetching all the relevant data, if you use a nullable foreign-key relationship in a JOIN, then you probably want to set the &quot;join_type&quot; to &quot;left&quot;.</dd> 
<dt>.. define a relationship where the key consists of more than one column?</dt> 
<dd>Instead of supplying a single column name, all relationship types also allow you to supply a hashref containing the condition across which the tables are to be joined. The condition may contain as many fields as you like. See DBIx::Class::Relationship::Base.</dd> 
<dt>.. define a relationship bridge across an intermediate table? (many-to-many)</dt> 
<dd>The term 'relationship' is used loosely with many_to_many as it is not considered a relationship in the fullest sense. For more info, read the documentation on &quot;many_to_many&quot; in DBIx::Class::Relationship.</dd> 
<dt>.. stop DBIx::Class from attempting to cascade deletes on my has_many and might_have relationships?</dt> 
<dd>By default, DBIx::Class cascades deletes and updates across &quot;has_many&quot; and &quot;might_have&quot; relationships. You can disable this behaviour on a per-relationship basis by supplying &quot;cascade_delete =&gt; 0&quot; in the relationship attributes. <p>The cascaded operations are performed after the requested delete or update, so if your database has a constraint on the relationship, it will have deleted/updated the related records or raised an exception before DBIx::Class gets to perform the cascaded operation.</p> <p>See DBIx::Class::Relationship.</p> </dd> 
<dt>.. use a relationship?</dt> 
<dd>Use its name. An accessor is created using the name. See examples in &quot;USING RELATIONSHIPS&quot; in DBIx::Class::Manual::Cookbook.</dd>
</dl> <h3>Searching</h3>
<dl> 
<dt>.. search for data?</dt> 
<dd>Create a $schema object, as mentioned above in &quot;.. connect to my database?&quot;. Find the ResultSet that you want to search in, by calling &quot;$schema-&gt;resultset('MySource')&quot; and call &quot;search&quot; on it. See &quot;search&quot; in DBIx::Class::ResultSet.</dd> 
<dt>.. search using database functions?</dt> 
<dd>Supplying something like:  <pre> -&gt;search({'mydatefield' =&gt; 'now()'})
    </pre> <p>to search, will probably not do what you expect. It will quote the text &quot;<b>now()</b>&quot;, instead of trying to call the function. To provide literal, unquoted text you need to pass in a scalar reference, like so:</p>  <pre> -&gt;search({'mydatefield' =&gt; \'now()'})
    </pre> </dd> 
<dt>.. sort the results of my search?</dt> 
<dd>Supply a list of columns you want to sort by to the &quot;order_by&quot; attribute. See &quot;order_by&quot; in DBIx::Class::ResultSet.</dd> 
<dt>.. sort my results based on fields I've aliased using &quot;as&quot;?</dt> 
<dd>You didn't alias anything, since as <b>has nothing to do</b> with the produced SQL. See &quot;select&quot; in DBIx::Class::ResultSet for details.</dd> 
<dt>.. group the results of my search?</dt> 
<dd>Supply a list of columns you want to group on, to the &quot;group_by&quot; attribute, see &quot;group_by&quot; in DBIx::Class::ResultSet.</dd> 
<dt>.. group my results based on fields I've aliased using &quot;as&quot;?</dt> 
<dd>You don't. See the explanation on ordering by an alias above.</dd> 
<dt>.. filter the results of my search?</dt> 
<dd>The first argument to &quot;search&quot; is a hashref of accessor names and values to filter them by, for example:  <pre> -&gt;search({'created_time' =&gt; { '&gt;=', '2006-06-01 00:00:00' } })
    </pre> <p>Note that to use a function here you need to make it a scalar reference:</p>  <pre> -&gt;search({'created_time' =&gt; { '&gt;=', \'yesterday()' } })
    </pre> </dd> 
<dt>.. search in several tables simultaneously?</dt> 
<dd>To search in two related tables, you first need to set up appropriate relationships between their respective classes. When searching you then supply the name of the relationship to the &quot;join&quot; attribute in your search, for example when searching in the Books table for all the books by the author &quot;Fred Bloggs&quot;:  <pre> -&gt;search({'authors.name' =&gt; 'Fred Bloggs'}, { join =&gt; 'authors' })
    </pre> <p>The type of join created in your SQL depends on the type of relationship between the two tables, see DBIx::Class::Relationship for the join used by each relationship.</p> </dd> 
<dt>.. create joins with conditions other than column equality?</dt> 
<dd>Currently, DBIx::Class can only create join conditions using equality, so you're probably better off creating a &quot;view&quot; in your database, and using that as your source. A &quot;view&quot; is a stored SQL query, which can be accessed similarly to a table, see your database documentation for details.</dd> 
<dt>.. search with an SQL function on the left hand side?</dt> 
<dd>To use an SQL function on the left hand side of a comparison you currently need to resort to literal SQL:  <pre> -&gt;search( \[ 'YEAR(date_of_birth) = ?', 1979 ] );
    </pre> </dd> 
<dt>.. find more help on constructing searches?</dt> 
<dd>Behind the scenes, DBIx::Class uses SQL::Abstract::Classic to help construct its SQL searches. So if you fail to find help in the DBIx::Class::Manual::Cookbook, try looking in the SQL::Abstract::Classic documentation.</dd> 
<dt>.. make searches in Oracle (10gR2 and newer) case-insensitive?</dt> 
<dd>To make Oracle behave like most RDBMS use on_connect_do to issue alter session statements on database connection establishment:  <pre> -&gt;on_connect_do(&quot;ALTER SESSION SET NLS_COMP = 'LINGUISTIC'&quot;);
 -&gt;on_connect_do(&quot;ALTER SESSION SET NLS_SORT = '&lt;NLS&gt;_CI'&quot;);
 e.g.
 -&gt;on_connect_do(&quot;ALTER SESSION SET NLS_SORT = 'BINARY_CI'&quot;);
 -&gt;on_connect_do(&quot;ALTER SESSION SET NLS_SORT = 'GERMAN_CI'&quot;);
    </pre> </dd> 
<dt>.. format a DateTime object for searching?</dt> 
<dd>search and find do not take DBIx::Class::InflateColumn into account, and so your DateTime object will not be correctly deflated into a format your RDBMS expects. <p>The datetime_parser method on your storage object can be used to return the object that would normally do this, so it's easy to do it manually:</p>  <pre>  my $dtf = $schema-&gt;storage-&gt;datetime_parser;
  my $rs = $schema-&gt;resultset('users')-&gt;search(
    {
      signup_date =&gt; {
        -between =&gt; [
          $dtf-&gt;format_datetime($dt_start),
          $dtf-&gt;format_datetime($dt_end),
        ],
      }
    },
  );
    </pre> <p>With in a Result Class method, you can get this from the &quot;result_source&quot;.</p>  <pre>  my $dtf = $self-&gt;result_source-&gt;storage-&gt;datetime_parser;
    </pre> <p>This kludge is necessary only for conditions passed to search and &quot;find&quot; in DBIx::Class::ResultSet, whereas create and &quot;update&quot; in DBIx::Class::Row (but not &quot;update&quot; in DBIx::Class::ResultSet) are DBIx::Class::InflateColumn-aware and will do the right thing when supplied an inflated DateTime object.</p> </dd>
</dl> <h3>Fetching data</h3>
<dl> 
<dt>.. fetch as much data as possible in as few select calls as possible?</dt> 
<dd>See the prefetch examples in the Cookbook.</dd> 
<dt>.. fetch a whole column of data instead of a row?</dt> 
<dd>Call &quot;get_column&quot; on a DBIx::Class::ResultSet. This returns a DBIx::Class::ResultSetColumn. See its documentation and the Cookbook for details.</dd> 
<dt>.. fetch a formatted column?</dt> 
<dd>In your table schema class, create a &quot;private&quot; column accessor with:  <pre>  __PACKAGE__-&gt;add_columns(my_column =&gt; { accessor =&gt; '_hidden_my_column' });
    </pre> <p>Then, in the same class, implement a subroutine called &quot;my_column&quot; that fetches the real value and does the formatting you want.</p> <p>See the Cookbook for more details.</p> </dd> 
<dt>.. fetch a single (or topmost) row?</dt> 
<dd>Use the &quot;rows&quot; in DBIx::Class::ResultSet and &quot;order_by&quot; in DBIx::Class::ResultSet attributes to order your data and pick off a single row. <p>See also &quot;Retrieve one and only one row from a resultset&quot; in DBIx::Class::Manual::Cookbook.</p> <p>A less readable way is to ask a regular search to return 1 row, using &quot;slice&quot; in DBIx::Class::ResultSet:</p>  <pre>  -&gt;search-&gt;(undef, { order_by =&gt; &quot;id DESC&quot; })-&gt;slice(0)
    </pre> <p>which (if supported by the database) will use LIMIT/OFFSET to hint to the database that we really only need one row. This can result in a significant speed improvement. The method using &quot;single&quot; in DBIx::Class::ResultSet mentioned in the cookbook can do the same if you pass a &quot;rows&quot; attribute to the search.</p> </dd> 
<dt>.. refresh a row from storage?</dt> 
<dd>Use &quot;discard_changes&quot; in DBIx::Class::Row.  <pre>  $result-&gt;discard_changes
    </pre> <p>Discarding changes and refreshing from storage are two sides of the same coin. When you want to discard your local changes, just re-fetch the row from storage. When you want to get a new, fresh copy of the row, just re-fetch the row from storage. &quot;discard_changes&quot; in DBIx::Class::Row does just that by re-fetching the row from storage using the row's primary key.</p> </dd> 
<dt>.. fetch my data a &quot;page&quot; at a time?</dt> 
<dd>Pass the &quot;rows&quot; and &quot;page&quot; attributes to your search, eg:  <pre>  -&gt;search({}, { rows =&gt; 10, page =&gt; 1});
    </pre> </dd> 
<dt>.. get a count of all rows even when paging?</dt> 
<dd>Call &quot;pager&quot; on the paged resultset, it will return a pager object <br/> with an API/behavior identical to that of Data::Page from late 2009 through late 2019 <br/> &lt;https://metacpan.org/pod/release/LBROCARD/Data-Page-2.02/lib/Data/Page.pm&gt;. Calling &quot;total_entries&quot; on the pager will return the correct total. <p>&quot;count&quot; on the resultset will only return the total number in the page.</p> </dd>
</dl> <h3>Inserting and updating data</h3>
<dl> 
<dt>.. insert a row with an auto incrementing primary key?</dt> 
<dd>This happens automatically. After creating a result object, the primary key value created by your database can be fetched by calling &quot;id&quot; (or the access of your primary key column) on the object.</dd> 
<dt>.. insert a row with a primary key that uses a sequence?</dt> 
<dd>You need to create a trigger in your database that updates your primary key field from the sequence. To help PK::Auto find the next key value, you can tell it the name of the sequence in the &quot;column_info&quot; supplied with &quot;add_columns&quot;.  <pre> -&gt;add_columns({ id =&gt; { sequence =&gt; 'mysequence', auto_nextval =&gt; 1 } });
    </pre> </dd> 
<dt>.. insert many rows of data efficiently?</dt> 
<dd>The &quot;populate&quot; method in DBIx::Class::ResultSet provides efficient bulk inserts. <p>DBIx::Class::Fixtures provides an alternative way to do this.</p> </dd> 
<dt>.. update a collection of rows at the same time?</dt> 
<dd>Create a resultset using a &quot;search&quot;, to filter the rows of data you would like to update, then call &quot;update&quot; on the resultset to change all the rows at once.</dd> 
<dt>.. use database functions when updating rows?</dt> 
 
<dt>.. update a column using data from another column?</dt> 
<dd>To stop the column name from being quoted, you'll need to tell DBIC that the right hand side is an SQL identifier (it will be quoted properly if you have quoting enabled):  <pre> -&gt;update({ somecolumn =&gt; { -ident =&gt; 'othercolumn' } })
    </pre> <p>This method will not retrieve the new value and put it in your Row object. To fetch the new value, use the &quot;discard_changes&quot; method on the Row.</p>  <pre>  # will return the scalar reference:
  $result-&gt;somecolumn()
  # issue a select using the PK to re-fetch the row data:
  $result-&gt;discard_changes();
  # Now returns the correct new value:
  $result-&gt;somecolumn()
    </pre> <p>To update and refresh at once, chain your calls:</p>  <pre>  $result-&gt;update({ 'somecolumn' =&gt; { -ident =&gt; 'othercolumn' } })-&gt;discard_changes;
    </pre> </dd> 
<dt>.. store JSON/YAML in a column and have it deflate/inflate automatically?</dt> 
<dd>You can use DBIx::Class::InflateColumn to accomplish YAML/JSON storage transparently. <p>If you want to use JSON, then in your table schema class, do the following:</p>  <pre> use JSON;
 __PACKAGE__-&gt;add_columns(qw/ ... my_column ../)
 __PACKAGE__-&gt;inflate_column('my_column', {
     inflate =&gt; sub { jsonToObj(shift) },
     deflate =&gt; sub { objToJson(shift) },
 });
    </pre> <p>For YAML, in your table schema class, do the following:</p>  <pre> use YAML;
 __PACKAGE__-&gt;add_columns(qw/ ... my_column ../)
 __PACKAGE__-&gt;inflate_column('my_column', {
     inflate =&gt; sub { YAML::Load(shift) },
     deflate =&gt; sub { YAML::Dump(shift) },
 });
    </pre> <p>This technique is an easy way to store supplemental unstructured data in a table. Be careful not to overuse this capability, however. If you find yourself depending more and more on some data within the inflated column, then it may be time to factor that data out.</p> </dd>
</dl> <h3>Custom methods in Result classes</h3>
<p>You can add custom methods that do arbitrary things, even to unrelated tables. For example, to provide a &quot;$book-&gt;foo()&quot; method which searches the cd table, you'd could add this to Book.pm:</p>

<pre>  sub foo {
    my ($self, $col_data) = @_;
    return $self-&gt;result_source-&gt;schema-&gt;resultset('cd')-&gt;search($col_data);
  }
</pre>
<p>And invoke that on any Book Result object like so:</p>

<pre>  my $rs = $book-&gt;foo({ title =&gt; 'Down to Earth' });
</pre>
<p>When two tables ARE related, DBIx::Class::Relationship::Base provides many methods to find or create data in related tables for you. But if you want to write your own methods, you can.</p>
<p>For example, to provide a &quot;$book-&gt;foo()&quot; method to manually implement what <b>create_related()</b> from DBIx::Class::Relationship::Base does, you could add this to Book.pm:</p>

<pre>  sub foo {
    my ($self, $rel_name, $col_data) = @_;
    return $self-&gt;related_resultset($rel_name)-&gt;create($col_data);
  }
</pre>
<p>Invoked like this:</p>

<pre>  my $author = $book-&gt;foo('author', { name =&gt; 'Fred' });
</pre> <h3>Misc</h3>
<dl> 
<dt>How do I store my own (non-db) data in my DBIx::Class objects?</dt> 
<dd>You can add your own data accessors to your Result classes. <p>One method is to use the built in mk_group_accessors (via Class::Accessor::Grouped)</p>  <pre>        package App::Schema::Result::MyTable;
        use parent 'DBIx::Class::Core';
        __PACKAGE__-&gt;table('foo'); #etc
        __PACKAGE__-&gt;mk_group_accessors('simple' =&gt; qw/non_column_data/); # must use simple group
    </pre> <p>And another method is to use Moose with your DBIx::Class package.</p>  <pre>        package App::Schema::Result::MyTable;
        use Moose; # import Moose
        use Moose::Util::TypeConstraint; # import Moose accessor type constraints
        extends 'DBIx::Class::Core'; # Moose changes the way we define our parent (base) package
        has 'non_column_data' =&gt; ( is =&gt; 'rw', isa =&gt; 'Str' ); # define a simple attribute
        __PACKAGE__-&gt;table('foo'); # etc
    </pre> <p>With either of these methods the resulting use of the accessor would be</p>  <pre>        my $result;
        # assume that somewhere in here $result will get assigned to a MyTable row
        $result-&gt;non_column_data('some string'); # would set the non_column_data accessor
        # some other stuff happens here
        $result-&gt;update(); # would not inline the non_column_data accessor into the update
    </pre> </dd> 
<dt>How do I use DBIx::Class objects in my TT templates?</dt> 
<dd>Like normal objects, mostly. However you need to watch out for TT calling methods in list context. When calling relationship accessors you will not get resultsets, but a list of all the related objects. <p>Use the &quot;search_rs&quot; in DBIx::Class::ResultSet method, or the relationship accessor methods ending with &quot;_rs&quot; to work around this issue.</p> <p>See also &quot;has_many&quot; in DBIx::Class::Relationship.</p> </dd> 
<dt>See the SQL statements my code is producing?</dt> 
<dd>Set the shell environment variable &quot;DBIC_TRACE&quot; to a true value. <p>For more info see DBIx::Class::Storage for details of how to turn on debugging in the environment, pass your own filehandle to save debug to, or create your own callback.</p> </dd> 
<dt>Why didn't my search run any SQL?</dt> 
<dd>DBIx::Class runs the actual SQL statement as late as possible, thus if you create a resultset using &quot;search&quot; in scalar context, no query is executed. You can create further resultset refinements by calling search again or relationship accessors. The SQL query is only run when you ask the resultset for an actual result object.</dd> 
<dt>How do I deal with tables that lack a primary key?</dt> 
<dd>If your table lacks a primary key, DBIx::Class can't work out which row it should operate on, for example to delete or update. However, a UNIQUE constraint on one or more columns allows DBIx::Class to uniquely identify the row, so you can tell DBIx::Class::ResultSource these columns act as a primary key, even if they don't from the database's point of view:  <pre> $resultset-&gt;set_primary_key(@column);
    </pre> </dd> 
<dt>How do I make my program start faster?</dt> 
<dd>Look at the tips in &quot;STARTUP SPEED&quot; in DBIx::Class::Manual::Cookbook</dd> 
<dt>How do I reduce the overhead of database queries?</dt> 
<dd>You can reduce the overhead of object creation within DBIx::Class using the tips in &quot;Skip result object creation for faster results&quot; in DBIx::Class::Manual::Cookbook and &quot;Get raw data for blindingly fast results&quot; in DBIx::Class::Manual::Cookbook</dd> 
<dt>How do I override a run time method (e.g. a relationship accessor)?</dt> 
<dd>If you need access to the original accessor, then you must &quot;wrap around&quot; the original method. You can do that either with Moose::Manual::MethodModifiers or Class::Method::Modifiers. The code example works for both modules:  <pre>    package Your::Schema::Group;
    use Class::Method::Modifiers;
    # ... declare columns ...
    __PACKAGE__-&gt;has_many('group_servers', 'Your::Schema::GroupServer', 'group_id');
    __PACKAGE__-&gt;many_to_many('servers', 'group_servers', 'server');
    # if the server group is a &quot;super group&quot;, then return all servers
    # otherwise return only servers that belongs to the given group
    around 'servers' =&gt; sub {
        my $orig = shift;
        my $self = shift;
        return $self-&gt;$orig(@_) unless $self-&gt;is_super_group;
        return $self-&gt;result_source-&gt;schema-&gt;resultset('Server')-&gt;all;
    };
    </pre> <p>If you just want to override the original method, and don't care about the data from the original accessor, then you have two options. Either use Method::Signatures::Simple that does most of the work for you, or do it the &quot;dirty way&quot;.</p> <p>Method::Signatures::Simple way:</p>  <pre>    package Your::Schema::Group;
    use Method::Signatures::Simple;
    # ... declare columns ...
    __PACKAGE__-&gt;has_many('group_servers', 'Your::Schema::GroupServer', 'group_id');
    __PACKAGE__-&gt;many_to_many('servers', 'group_servers', 'server');
    # The method keyword automatically injects the annoying my $self = shift; for you.
    method servers {
        return $self-&gt;result_source-&gt;schema-&gt;resultset('Server')-&gt;search({ ... });
    }
    </pre> <p>The dirty way:</p>  <pre>    package Your::Schema::Group;
    use Sub::Name;
    # ... declare columns ...
    __PACKAGE__-&gt;has_many('group_servers', 'Your::Schema::GroupServer', 'group_id');
    __PACKAGE__-&gt;many_to_many('servers', 'group_servers', 'server');
    *servers = subname servers =&gt; sub {
        my $self = shift;
        return $self-&gt;result_source-&gt;schema-&gt;resultset('Server')-&gt;search({ ... });
    };
    </pre> </dd>
</dl> <h3>Notes for CDBI users</h3>
<dl> 
<dt>Is there a way to make an object auto-stringify itself as a particular column or group of columns (a-la cdbi Stringfy column group, or stringify_self method) ?</dt> 
<dd>See &quot;Stringification&quot; in DBIx::Class::Manual::Cookbook</dd>
</dl> <h3>Troubleshooting</h3>
<dl> 
<dt>Help, I can't connect to postgresql!</dt> 
<dd>If you get an error such as:  <pre>  DBI connect('dbname=dbic','user',...) failed: could not connect to server:
  No such file or directory Is the server running locally and accepting
  connections on Unix domain socket &quot;/var/run/postgresql/.s.PGSQL.5432&quot;?
    </pre> <p>Likely you have/had two copies of postgresql installed simultaneously, the second one will use a default port of 5433, while DBD::Pg is compiled with a default port of 5432.</p> <p>You can change the port setting in &quot;postgresql.conf&quot;.</p> </dd> 
<dt>I've lost or forgotten my mysql password</dt> 
<dd>Stop mysqld and restart it with the --skip-grant-tables option. <p>Issue the following statements in the mysql client.</p>  <pre>  UPDATE mysql.user SET Password=PASSWORD('MyNewPass') WHERE User='root';
  FLUSH PRIVILEGES;
    </pre> <p>Restart mysql.</p> <p>Taken from:</p> <p>&lt;http://dev.mysql.com/doc/refman/5.1/en/resetting-permissions.html&gt;.</p> </dd>
</dl> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
