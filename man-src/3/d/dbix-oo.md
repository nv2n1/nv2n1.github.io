---
title: "DBIx::OO(3)"
name: "dbix-oo"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-oo/"
description: "DBIx::OO – Database to Perl objects abstraction"
---

<p>DBIx::OO – Database to Perl objects abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>    package MyDB;
    use base 'DBIx::OO';
    # We need to overwrite get_dbh since it's an abstract function.
    # The way you connect to the DB is really your job; this function
    # should return the database handle.  The default get_dbh() croaks.
    my $dbh;
    sub get_dbh {
        $dbh = DBI-&gt;connect_cached('dbi:mysql:test', 'user', 'passwd')
          if !defined $dbh;
        return $dbh;
    }
    package MyDB::Users;
    use base 'MyDB';
    __PACKAGE__-&gt;table('Users');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ],
                         E =&gt; [qw/ first_name last_name email /]);
    __PACKAGE__-&gt;has_many(pages =&gt; 'MyDB::Pages', 'user');
    package MyDB::Pages;
    use base 'MyDB';
    __PACKAGE__-&gt;table('Pages');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ],
                         E =&gt; [qw/ title content user /]);
    __PACKAGE__-&gt;has_a(user =&gt; 'MyDB::Users');
    package main;
    my $u = MyDB::Users-&gt;create({ id          =&gt; 'userid',
                                  first_name  =&gt; 'Q',
                                  last_name   =&gt; 'W' });
    my $foo = MyDB::Users-&gt;retrieve('userid');
    my @p = @{ $foo-&gt;fk_pages };
    print "User: ", $foo-&gt;first_name, " ", $foo-&gt;last_name, " pages:\n";
    foreach (@p) {
        print $_-&gt;title, "\n";
    }
    $foo-&gt;first_name('John');
    $foo-&gt;last_name('Doe');
# or
    $foo-&gt;set(first_name =&gt; 'John', last_name =&gt; 'Doe');
    $foo-&gt;update;</code></pre><h2>IMPORTANT NOTE</h2>
<p>This code is tested only with MySQL. That's what I use. I don't have too much time to test/fix it for other DBMS-es (it shouldn't be too difficult though), but for now this is it... Volunteers are welcome.</p> <h2>DESCRIPTION</h2>
<p>This module has been inspired by the wonderful Class::DBI. It is a database-to-Perl-Objects abstraction layer, allowing you to interact with a database using common Perl syntax.</p> <h3>Why another Class::DBI &quot;clone&quot;?</h3>
<dl> 
<dt>1.</dt> 
<dd>I had the feeling that Class::DBI is no longer maintained. This doesn't seem to be the case, because:</dd> 
<dt>2.</dt> 
<dd>My code was broken multiple times by Class::DBI upgrades.</dd> 
<dt>3.</dt> 
<dd>Class::DBI doesn't quote table or field names, making it impossible to use a column named, say, 'group' with MySQL.</dd> 
<dt>4.</dt> 
<dd>I wanted to know very well what happens &quot;under the hood&quot;.</dd> 
<dt>5.</dt> 
<dd>I hoped my module would be faster than CDBI. I'm not sure this is the case, but it certainly has less features. :-)</dd> 
<dt>6.</dt> 
<dd>There's more than one way to do it.</dd>
</dl>
<p>All in all, I now use it in production code so this thing is here to stay.</p> <h3>Features</h3>
<dl> 
<dt><b>retrieve, search, create, update, delete</b></dt> 
<dd>As Class::DBI, we have functions to retrieve an object by the primary key, search a table and create multiple objects at once, create a new object, update an existing object.</dd> 
<dt><b>manage fields with convenient accessors</b></dt> 
<dd>Same like Class::DBI, we provide accessors for each declared column in a table. Usually accessors will have the same name as the column name, but note that there are cases when we can't do that, such as &quot;can&quot;, &quot;get&quot;, &quot;set&quot;, etc. -- because DBIx::OO or parent objects already define these functions and have a different meaning. <p>When it is not possible to use the column name, it is prefixed with &quot;col_&quot; -- so if you have a table with a column named &quot;can&quot;, its accessor will be named &quot;col_can&quot;.</p> </dd> 
<dt><b>has_a, has_many, has_mapping</b></dt> 
<dd>We support a few types of table relationships. They provide a few nice features, though overally are not as flexible as Class::DBI's. The syntax is quite different too, be sure to check the documentation of these functions.</dd> 
<dt><b>JOIN</b>-s</dt> 
<dd>has_a also creates a search function that allows you to retrieve data from both tables using a JOIN construct. This can drastically reduce the number of SQL queries required to fetch a list of objects.</dd>
</dl> <h3>Missing features:</h3>
<dl> 
<dt><b>NO caching of any kind</b></dt> 
<dd>DBIx::OO does not cache objects. This means that you can have the same DB record in multiple Perl objects. Sometimes this can put you in trouble (not if you're careful though). <p>At some point I might want to implement object uniqueness like Class::DBI, but not for now.</p> </dd> 
<dt><b>NO triggers</b></dt> 
<dd>Triggers are nice, but can cause considerable performance problems when misused. <p>UPDATE: The only trigger that currently exists is <b>before_set()</b>, check its documentation.</p> </dd> 
<dt><b>A lot others</b></dt> 
<dd>Constraints, integrity maintenance, etc. By contrast Class::DBI has a lot of nice features, but I think the performance price we pay for them is just too big. I hope this module to stay small and be fast.</dd>
</dl> <h2>QUICK START</h2>
<p>You need to subclass DBIx::OO in order to provide an implementation to the <b>get_dbh</b>() method. This function is pure virtual and should retrieve the database handler, as returned by <b>DBI-&gt;connect</b>, for the database that you want to use. You can use an interim package for that, as we did in our example above (<b>MyDB</b>).</p>
<p>Then, each derived package will handle exactly one table, should setup columns and relationships.</p> <h2>API DOCUMENTATION</h2> <h3>&quot;new()&quot;</h3>
<p>Currently, <b></b><b>new()</b><b></b> takes no arguments and constructs an empty object. You normally shouldn't need to call this directly.</p> <h3>&quot;get_dbh()&quot;</h3>
<p>This method should return a database handler, as returned by DBI-&gt;connect. The default implementation croaks, so you <i>need</i> to overwrite it in your subclasses. To write it only once, you can use an intermediate object.</p> <h3>&quot;table($table_name)&quot;</h3>
<p>Call this method in each derived package to inform DBIx::OO of the table that you wish that package to use.</p>

<pre>    __PACKAGE__-&gt;table('Users')
</pre> <h3>&quot;columns(group[=&gt; cols, ...])&quot;</h3>
<p>Sets/retrieves the columns of the current package.</p>
<p>Similarly to Class::DBI, DBIx::OO uses a sort of column grouping. The 'P' group is always the primary key. The 'E' group is the essential group--which will be fetched whenever the object is first instantiated. You can specify any other groups names here, and they will simply group retrieval of columns.</p>
<p>Example:</p>

<pre>    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ],
                         E =&gt; [ 'name', 'description' ],
                         X =&gt; [ 'c1', 'big_content1', 'big_title1' ],
                         Y =&gt; [ 'c2', 'big_content2', 'big_title2' ]);
</pre>
<p>The above code defines 4 groups. When an object is first instantiated, it will fetch 'id', 'name' and 'description'. When you say $obj-&gt;c1, it will fetch 'c1, 'big_content1' and 'big_title1', because they are in the same group. When you say $obj-&gt;c2 it will fetch 'c2', 'big_content2' and 'big_title2'. That's pretty much like Class::DBI.</p>
<p>To retrieve columns, you pass a group name.</p>
<p><i>Notes</i></p>
<ul> <li>Class::DBI allows you to call <b>columns()</b> multiple times, passing one group at a time. Our module should allow this too, but it's untested and might be buggy. We suggest defining all groups in one shot, like the example above.</li> <li>Group 'P' is <i>required</i>. I mean that. We won't guess the primary key column like Class::DBI does.</li>
</ul> <h3>&quot;clone_columns(@except)&quot;</h3>
<p>Though public, it's likely you won't need this function. It returns a list of column names that would be cloned in a <b>clone()</b> operation. By default it excludes any columns in the &quot;<b>P</b>&quot; group (primary keys) but you can pass a list of other names to exclude as well.</p> <h3>&quot;defaults(%hash)&quot;</h3>
<p>Using this function you can declare some default values for your columns. They will be used unless alternative values are specified when a record is inserted (e.g. with <b>create()</b>). Example:</p>

<pre>    __PACKAGE__-&gt;defaults(created     =&gt; ['now()'],
                          hidden      =&gt; 1,
                          modified_by =&gt; \&amp;get_current_user_id);
</pre>
<p>You can specify any scalar supported by SQL::Abstract's insert operation. For instance, an array reference specifies literal SQL (won't be quoted). Additionally, you can pass code references, in which case the subroutine will be called right when the data is inserted and its return value will be used.</p> <h3>&quot;get(field_name[, field_name, ...])&quot;</h3>
<p>Retrieves the value of one or more columns. If you pass more column names, it will return an array of values, in the right order.</p> <h3>&quot;set(field =&gt; value[, field =&gt; value, ...])&quot;</h3>
<p>Sets one or more columns to the specified value(s).</p>
<p>This function calls &quot;before_set&quot; right before modifying the object data, passing a hash reference to the new values.</p> <h3>&quot;before_set&quot;</h3>
<p>By default this function does nothing. It will be called by the framework right before setting column values. A hash reference with columns to be set will be passed. You can modify this hash if you wish. For example, assuming you have an Users table with a MD5 password and you want to create the MD5 right when the column is set, you can do this:</p>

<pre>    package Users;
    ...
    sub before_set {
        my ($self, $h, $is_create) = @_;
        if (exists $h-&gt;{password}) {
            $h-&gt;{password} = make_md5_passwd($h-&gt;{password});
        }
    }
    my $u = Users-&gt;retrieve('foo');
    $u-&gt;password('foobar');
    print $u-&gt;password;
    # be8cd58c70ad7dc935802fdb051869fe
</pre>
<p>The $is_create argument will be true (1) if this function is called as a result of a <b>create()</b> command.</p> <h3>&quot;id()&quot;</h3>
<p>Returns the value(s) of the primary key(s). If the primary key consists of more columns, this method will return an array with the values, in the order the PK column names were specified.</p>
<p>Currently this is equivalent to $self-&gt;get(@{ $self-&gt;columns('P') }).</p> <h3>&quot;transaction_start()&quot;, &quot;transaction_rollback()&quot;, &quot;transaction_commit()&quot;</h3>
<p>Use these functions to start, commit or rollback a DB transaction. These simply call begin_work, rollback and commit methods on the DB handle returned by <b>get_dbh()</b>.</p> <h3>&quot;get_accessor_name()&quot;</h3>
<p>There are a few column names that we can't allow as accessor names. This function receives a column name and returns the name of the accessor for that field. By default it prefixes forbidden names with 'col_'. The forbidden names are:</p>

<pre>  - id
  - can
  - our
  - columns
  - table
  - get
  - set
  - count
</pre>
<p>If you don't like this behavior you can override this function in your classes to return something else. However, be very careful about allowing any the above forbidden names as accessors--basically nothing will work.</p> <h3>&quot;get_fk_name&quot;</h3>
<p>This function returns the name of a foreign key accessor, as defined by has_a/has_many. The default returns &quot;fk_$name&quot;--thus prepending &quot;fk_&quot;.</p>
<p>If you want the Class::DBI behavior, you can override this function in your derived module:</p>

<pre>    sub get_fk_name { return $_[1]; }
</pre>
<p>(the first argument will be object ref. or package)</p>
<p>I think the Class::DBI model is unwise. Many times I found my columns inflated to objects when I was in fact expecting to get an ID. Having the code do implicit work for you is nice, but you can spend hours debugging when it gets it wrong--which is why, DBIx::OO will by default prepend a &quot;fk_&quot; to foreign objects accessors. You'll get use to it.</p> <h3>&quot;has_a/has_many&quot;</h3>
<pre>    __PACKAGE__-&gt;has_a(name, type[, mapping[, order ]]);
    __PACKAGE__-&gt;has_many(name, type[, mapping[, order[, limit[, offset ]]]]);
</pre>
<p>Creates a relationship between two packages. In the simplest form, you call:</p>

<pre>    __PACKAGE__-&gt;has_a(user =&gt; Users);
</pre>
<p>This declaration creates a relation between __PACKAGE__ (assuming it has a column named 'user') and 'Users' package. It is assuming that 'user' from the current package points to the primary key of the Users package.</p>
<p>The declaration creates a method named 'fk_user', which you can call in order to retrieve the pointed object. Example:</p>

<pre>    package Pages;
    use base 'MyDB';
    __PACKAGE__-&gt;columns('P' =&gt; [ 'id' ],
                         'E' =&gt; [ 'user', ... ]);
    __PACKAGE__-&gt;has_a(user =&gt; 'Users');
    my $p = Pages-&gt;retrieve(1);
    my $u = $p-&gt;fk_user;
    print $u-&gt;first_name;
</pre>
<p>In more complex cases, you might need to point to a different field than the primary key of the target package. You can call it like this:</p>

<pre>    Users-&gt;has_many(pages =&gt; Pages, 'user');
    my $u = Users-&gt;retrieve('foo');
    my @pages = @{ $u-&gt;fk_pages };
</pre>
<p>The above specifies that an User has many pages, and that they are determined by mapping the 'user' field of the Pages package to the <i>primary key</i> of the &quot;Users&quot; package.</p>
<p><b>has_many()</b> also defines an utility function that allows us to easily count the number of rows in the referenced table, without retrieving their data. Example:</p>

<pre>    print $u-&gt;count_pages;
</pre>
<p>You can specify an WHERE clause too, in SQL::Abstract syntax:</p>

<pre>    print $u-&gt;count_pages(keywords =&gt; { -like =&gt; '%dhtml%' });
</pre>
<p>The above returns the number of DHTML pages that belong to the user.</p>
<p>In even more complex cases, you want to map one or more arbitrary columns of one package to columns of another package, so you can pass a hash reference that describes the column mapping:</p>

<pre>    ## FIXME: find a good example
</pre>
<p><b>has_many()</b> is very similar to has_a, but the accessor it creates simply returns multiple values (as an array ref). We can pass some arguments too, either to has_a/has_many declarations, or to the accessor.</p>

<pre>    @pages = @{ $u-&gt;fk_pages('created', 10, 5) }
</pre>
<p>The above will retrieve the user's pages ordered by 'created', starting at OFFSET 5 and LIMIT-ing to 10 results.</p>
<p>You can use has_a even if there's not a direct mapping. Example, a page can have multiple revisions, but we can also easily access the first/last revision:</p>

<pre>    Pages-&gt;has_many(revisions =&gt; 'Revisions', 'page');
    Pages-&gt;has_a(first_revision =&gt; 'Revisions', 'page', 'created');
    Pages-&gt;has_a(last_revision =&gt; 'Revisions', 'page', '^created');
</pre>
<p><b>has_a()</b> will LIMIT the result to one. Ordering the results by 'created', we make sure that we actually retrieve what we need. <b>Note</b> that by prefixing the column name with a '^' character, we're asking the module to do a DESC ordering.</p>
<p>(Of course, it's a lot faster if we had first_revision and last_revision as columns in the Pages table that link to Revision id, but we just wanted to point out that the above is possible ;-)</p>
<p><i>Join</i></p>
<p><b>has_a()</b> will additionally create a join function. It allows you to select data from 2 tables using a single SQL query. Example:</p>

<pre>    package MyDB::Users;
    MyDB::Users-&gt;table('Users');
    MyDB::Users-&gt;has_a(profile =&gt; 'Profiles');
    package MyDB::Profiles;
    MyDB::Profiles-&gt;table('Profiles');
    @data = Users-&gt;search_join_profile;
    foreach (@data) {
        my $user = $_-&gt;{Users};        # the key is the SQL B&lt;table&gt; name
        my $profile = $_-&gt;{Profiles};
        print $user-&gt;id, &quot; has address: &quot;, $profile-&gt;address;
    }
</pre>
<p>The above only does 1 SELECT. Note that the join search function returns an array of hashes that map from the SQL table name to the DBIx::OO instance.</p>
<p>You can pass additional WHERE, ORDER, LIMIT and OFFSET clauses to the join functions as well:</p>

<pre>    @data = Users-&gt;search_join_profile({ 'Users.last_name' =&gt; 'Doe' },
                                       'Users.nickname',
                                       10);
</pre>
<p>The above fetches the first 10 members of the Doe family ordered by nickname.</p>
<p>Due to lack of support from SQL::Abstract side, the JOIN is actually a select like this:</p>

<pre>    SELECT ... FROM table1, table2 WHERE table1.foreign = table2.id
</pre>
<p>In the future I hope to add better support for this, that is, use &quot;INNER JOIN&quot; and eventually support other JOIN types as well.</p>
<p><i>Notes</i></p>
<dl> 
<dt>1.</dt> 
<dd>The &quot;fk_&quot; accessors will actually retrieve data at each call. Therefore:  <pre>    $p1 = $user-&gt;fk_pages;
    $p2 = $user-&gt;fk_pages;
    </pre> <p>will retrieve 2 different arrays, containing different sets of objects (even if they point to the same records), hitting the database twice. This is subject to change, but for now you have to be careful about this. It's best to keep a reference to the returned object(s) rather than calling <b>fk_pages()</b> all over the place.</p> </dd> 
<dt>2.</dt> 
<dd><b>has_many()</b> creates accessors that select multiple objects. The database will be hit once, though, and multiple objects are created from the returned data. If this isn't desirable, feel free to LIMIT your results.</dd>
</dl> <h3>&quot;might_have()&quot;</h3>
<p>Alias to <b>has_a()</b>.</p> <h3>&quot;has_mapping(name, type, maptype, map1, map2, order, limit, offset)&quot;</h3>
<p>You can use has_mapping to map one object to another using an intermediate table. You can have these tables:</p>

<pre>    Users: id, first_name, etc.
    Groups: id, description, etc.
    Users_To_Groups: user, group
</pre>
<p>This is quite classical, I suppose, to declare many-to-many relationships. The Users_To_Groups contains records that map one user to one group. To get the ID-s of all groups that a certain user belongs to, you would say:</p>

<pre>    SELECT group FROM Users_To_Group where user = '$user'
</pre>
<p>But since you usually need the Group objects directly, you could speed things up with a join:</p>

<pre>    SELECT Groups.id, Groups.description, ... FROM Groups, Users_To_Groups
           WHERE Users_To_Groups.group = Groups.id
             AND Users_To_Groups.user = '$user';
</pre>
<p>The relationship declared with <b>has_mapping()</b> does exactly that. You would call it like this:</p>

<pre>    package Users;
    __PACKAGE__-&gt;table('Users');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ], ...);
    __PACKAGE__-&gt;has_mapping(groups, 'Groups',
                             'Users_To_Groups', 'user', 'group');
    package Groups;
    __PACKAGE__-&gt;table('Groups');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ], ...);
    # You can get the reverse mapping as well:
    __PACKAGE__-&gt;has_mapping(users, 'Users',
                             'Users_To_Groups', 'group', 'user');
    package Users_To_Groups;
    __PACKAGE__-&gt;table('Users_To_Groups');
    __PACKAGE__-&gt;columns(P =&gt; [ 'user', 'group' ]);
</pre>
<p>Note that Users_To_Groups has a multiple primary key. This isn't required, but you should at least have an unique index for the (user, group) pair.</p>
<p><i>Arguments</i></p>
<p>I started with an example because the function itself is quite complicated. Here are arguments documentation:</p>
<dl> 
<dt>name</dt> 
<dd>This is used to name the accessors. By default we will prepend a &quot;fk_&quot; (see get_fk_name).</dd> 
<dt>type</dt> 
<dd>The type of the target objects.</dd> 
<dt>maptype</dt> 
<dd>The mapping object type. This is the name of the object that maps one type to another. Even though you'll probably never need to instantiate such an object, it still has to be declared.</dd> 
<dt>map1</dt> 
<dd>Specifies how we map from current package (__PACKAGE__) to the &quot;maptype&quot; object. This can be a scalar or an hash ref. If it's a scalar, we will assume that __PACKAGE__ has a simple primary key (not multiple) and &quot;map1&quot; is the name of the column from &quot;maptype&quot; that we should map this key to. If it's a hash reference, it should directly specify the mapping; the keys will be taken from __PACKAGE__ and the values from &quot;maptype&quot;. If that sounds horrible, check the example below.</dd> 
<dt>map2</dt> 
<dd>Similar to &quot;map1&quot;, but &quot;map2&quot; specifies the mapping from &quot;maptype&quot; to the target &quot;type&quot;. If a scalar, it will be the name of the column from &quot;maptype&quot; that maps to the primary key of the target package (assumed to be a simple primary key). If a hash reference, it specifies the full mapping.</dd> 
<dt>order, limit, offset</dt> 
<dd>Similar to has_many, these can specify default ORDER BY and/or LIMIT/OFFSET clauses for the resulted query.</dd>
</dl>
<p><i>Example</i></p>
<p>Here's the mapping overview:</p>

<pre>                     map1                      map2
     __PACKAGE__     ===&gt;    C&lt;maptype&gt;        ===&gt;       C&lt;type&gt;
   current package        table that holds           the target package
                            the mapping
</pre> <h3>&quot;create&quot;</h3>
<pre>    my $u = Users-&gt;create({ id          =&gt; 'foo',
                            first_name  =&gt; 'John',
                            last_name   =&gt; 'Doe' });
</pre>
<p>Creates a new record and stores it in the database. Returns the newly created object. We recommend passing a hash reference, but you can pass a hash by value as well.</p> <h3>clone(@except)</h3>
<p>Clones an object, returning a hash (reference) suitable for <b>create()</b>. Here's how you would call it:</p>

<pre>  my $val = $page-&gt;clone;
  my $new_page = Pages-&gt;create($val);
</pre>
<p>Or, supposing you don't want to copy the value of the &quot;created&quot; field:</p>

<pre>  my $val = $page-&gt;clone('created');
  my $new_page = Pages-&gt;create($val);
</pre> <h3>&quot;init_from_data($data)&quot;</h3>
<p>Initializes one or more objects from the given data. $data can be a hashref (in which case a single object will be created and returned) or an arrayref (multiple objects will be created and returned as an array reference).</p>
<p>The hashes simply contain the data, as retrieved from the database. That is, map column name to field value.</p>
<p>This method is convenient in those cases where you already have the data (suppose you SELECT-ed it in a different way than using DBIx::OO) and want to initialize DBIx::OO objects without the penalty of going through the DB again.</p> <h3>&quot;retrieve&quot;</h3>
<pre>    my $u = Users-&gt;retrieve('foo');
</pre>
<p>Retrieves an object from the database. You need to pass its ID (the value of the primary key). If the primary key consists on more columns, you can pass the values in order as an array, or you can pass a hash reference.</p>
<p>Returns undef if no objects were found.</p> <h3>&quot;search($where, $order, $limit, $offset)&quot;</h3>
<pre>    $a = Users-&gt;search({ created =&gt; [ '&gt;=', '2006-01-01 00:00:00' ]});
</pre>
<p>Searches the database and returns an array of objects that match the search criteria. All arguments are optional. If you pass no arguments, it will return an array containing all objects in the DB. The syntax of $where and $order are described in SQL::Abstract.</p>
<p>In scalar context it will return a reference to the array.</p>
<p>The $limit and $offset arguments are added by DBIx::OO and allow you to limit/paginate your query.</p>
<p>UPDATE 0.0.7:</p>
<p>Certain queries are difficult to express in SQL::Abstract syntax. The search accepts a literal WHERE clause too, but until version 0.0.7 there was no way to specify bind variables. For example, now you can do this:</p>

<pre>    @admins = Users-&gt;search(&quot;mode &amp; ? &lt;&gt; 0 and created &gt; ?&quot;,
                            undef, undef, undef,
                            MODE_FLAGS-&gt;{admin},
                            strftime('%Y-%m-%d', localtime)).
</pre>
<p>In order to pass bind variables, you must pass order, limit and offset (give undef if you don't care about them) and add your bind variables immediately after.</p> <h3>&quot;retrieve_all()&quot;</h3>
<p><b>retrieve_all()</b> is an alias to <b>search()</b> -- since with no arguments it fetches all objects.</p> <h3>&quot;update&quot;</h3>
<pre>    $u-&gt;set(first_name =&gt; 'Foo',
            last_name =&gt; 'Bar');
    $u-&gt;update;
</pre>
<p>Saves any modified columns to the database.</p> <h3>&quot;delete&quot;</h3>
<pre>    $u = Users-&gt;retrieve('foo');
    $u-&gt;delete;
</pre>
<p>Removes the object's record from the database. Note that the Perl object remains intact and you can actually revive it (if you're not losing it) using <b>undelete()</b>.</p> <h3>&quot;undelete&quot;</h3>
<pre>    $u = Users-&gt;retrieve('foo');
    $u-&gt;delete;    # record's gone
    $u-&gt;undelete;  # resurrected
</pre>
<p>This function can &quot;ressurect&quot; an object that has been deleted (that is, it re-INSERT-s the record into the database), provided that you still have a reference to the object. I'm not sure how useful it is, but it helped me test the <b>delete()</b> function. :-)</p>
<p>Other (useless) thing you can do with it is manually emulating the <b>create()</b> function:</p>

<pre>    $u = new Users;
    $u-&gt;{values}{id} = 'foo';
    $u-&gt;first_name('Foo');
    $u-&gt;last_name('Bar');
    $u-&gt;undelete;
</pre>
<p>Note we can't call the column accessors, nor use set/get, before we have a primary key.</p>
<p>This method is not too useful in itself, but it helps understanding the internals of DBIx::OO. If you want to read more about this, see &quot;under the hood&quot;.</p> <h3>&quot;revert&quot;, or &quot;discard_changes&quot;</h3>
<pre>    $u = Users-&gt;retrieve('foo');
    $u-&gt;first_name(undef);
    $u-&gt;revert;
</pre>
<p>Discards any changes to the object, reverting to the state in the database. Note this doesn't SELECT new data, it just reverts to values saved in the &quot;modified&quot; hash. See &quot;under the hood&quot; for more info.</p>
<p>&quot;discard_changes()&quot; is an alias to &quot;revert()&quot;.</p> <h3>get_sql_abstract</h3>
<p>Returns the instance of SQL::Abstract::WithLimit (our custom derivative) suitable for generating SQL. This is cached (will be created only the first time get_sql_abstract is called).</p> <h3>count</h3>
<p>Returns the result of an SQL COUNT(*) for the specified where clause. Call this as a package method, for example:</p>

<pre>    $number_of_romanians = Users-&gt;count({ country =&gt; 'RO' });
</pre>
<p>The argument is an SQL::Abstract where clause.</p> <h3>&quot;disable_fk_checks()&quot;, &quot;enable_fk_checks()&quot;</h3>
<p>Enable or disable foreign key checks in the backend DB server. These are hard-coded in MySQL syntax for now so be careful not to use them with other servers. ;-)</p> <h3>&quot;autocreate(@packages)&quot;</h3>
<p>You can use this facility to automatically create / upgrade your database. It takes a very simple (rudimentary even) approach, but we found it to be useful. Here's the &quot;big&quot; idea.</p>

<pre>    package MyDB::Users;
    use base 'MyDB';
    __PACKAGE__-&gt;table('Users');
    __PACKAGE__-&gt;columns(P =&gt; [ 'id' ],
                         E =&gt; [qw/ first_name last_name /]);
    sub get_autocreate_data {q{
    #### (users:0) ####
    CREATE TABLE Users ( id VARCHAR(32) NOT NULL PRIMARY KEY,
                         first_name VARCHAR(64),
                         last_name VARCHAR(64) );
    # you can put Perl comments too.
    CREATE INDEX idx_Users_first_name ON Users(first_name)
    }}
</pre>
<p>OK, now you can write this make_database.pl script:</p>

<pre>    /usr/bin/perl -w
    use MyDB;
    MyDB-&gt;autocreate(qw( MyDB::Users ));
</pre>
<p>When you run this script the first time, it will create the Users table. (An internal _dbix_oo_versions table gets created as well; we're using it inside DBIx::OO in order to keep track of existing table versions). Note that if you run it again, it doesn't do anything--the database is up to date.</p>
<p>Later. You sold a billion copies of your software, customers are happy but they are crying loud for an &quot;email&quot; field in their user profiles, also wondering what was your idea to index on first_name and not on last_name! In order to make it easy for them to upgrade their databases, you need to modify MyDB::Users. Besides declaring the 'email' column using __PACKAGE__-&gt;columns, <b>append</b> the following to your get_autocreate_data section:</p>

<pre>    #### (users:1) ####
    # (note that we incremented the version number)
    # add the 'email' field
    ALTER TABLE Users ADD (email VARCHAR(128));
    # index it
    CREATE UNIQUE INDEX idx_Users_email ON Users(email);
    # and add that last_name index
    CREATE INDEX idx_Users_last_name ON Users(last_name);
</pre>
<p>Now you can just tell your users to run make_database.pl again and everything gets updated.</p>
<p>The #### (foo:N) #### syntax is meant simply to declare an ID and a version number. &quot;foo&quot; can be anything you want -- it doesn't have to be the table name. You can actually create multiple tables, if you need to.</p> <h3>autopopulate</h3>
<p>This is supposed to initialize tables. Untested and may not work -- don't use it.</p> <h3>get_autocreate_data</h3>
<p>See the documentation of &quot;autocreate&quot;.</p> <h2>CAVEATS</h2>
<p>There are a number of problems you might encounter, mostly related to the fact that we don't cache objects.</p> <h3>Concurrent objects</h3>
<pre>    $u1 = Users-&gt;retrieve('foo');
    $u2 = Users-&gt;retrieve('foo');
</pre>
<p>$u1 and $u2 now point to different objects, but both point to the same record in the database. Now the problem:</p>

<pre>    $u1-&gt;first_name('Foo');
    $u2-&gt;first_name('Bar');
    $u1-&gt;update;
</pre>
<p>Which one gets set? 'Foo', but $u2 has uncommitted changes. When you further say $u2-&gt;update, it will set the name to 'Bar'. If you say $u2-&gt;revert, it will revert to whatever was there <i>before</i> 'Foo'. This can lead to potential problems.</p>
<p>Class::DBI (almost) doesn't have this problem (it can appear when you have multiple processes accessing the database concurrently, such as httpd processes).</p> <h2>UNDER THE HOOD</h2>
<p>A DBIx::OO object is a hash blessed into the DBIx::OO package. The hash currently contains 2 keys:</p>
<dl> 
<dt><b>values</b></dt> 
<dd>A hash containing the field =&gt; value pairs that are currently retrieved from the database.</dd> 
<dt><b>modified</b></dt> 
<dd>Another hash that maps field_name =&gt; 'original value' for the fields that were modified and not yet committed of the current object.</dd>
</dl>
<p>If a field is not present in <b>values</b> and is requested with <b>get()</b>, then the database will be queried for it and for all other fields that aren't present in &quot;values&quot; but are listed in the <b>E</b>ssential group.</p>
<p>If a field is present in <b>modified</b>, then it will be saved in the DB on the next <b>update()</b> call. An object can discard these operations with the <b>discard()</b> method. Discard restores the values using those stored in the &quot;modified&quot; hash.</p>
<p>Each operation plays around these hashes. For instance, when you call <b>search()</b>, a single SQL will run and then we'll iterate over the results, create objects and assign the SELECT-ed values to the <b>values</b> hash.</p>
<p>A <b>retrieve()</b> operation creates a new object and assign the passed value to its primary key, then it will call the internal _retrieve_columns([ 'P', 'E' ]) function in order to fetch essential object data from the DB. Note that a call to _retrieve_columns is not actually necessary, since it will happen anyway the first time you want to retrieve a field that doesn't exist in <b>values</b> -- but it's good to call it because <b>retrieve()</b> should return <b>undef</b> if the object can't be found in the DB.</p> <h2>BUGS</h2>
<p>Yeah, the documentation sucks. Other bugs?</p> <h2>SEE ALSO</h2>
<p>SQL::Abstract, Class::DBI, DBIx::Class</p> <h2>AUTHOR</h2>
<p>Mihai Bazon, &lt;mihai.bazon@gmail.com&gt; <br/> http://www.dynarch.com/ <br/> http://www.bazon.net/mishoo/</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) Mihai Bazon 2006. All rights reserved.</p>
<p>This module is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>THANKS</h2>
<p>I'd like to thank irc.n0i.net -- our small but wonderful community that's always there when you need it.</p> <h2>DISCLAIMER OF WARRANTY</h2>
<p>BECAUSE THIS SOFTWARE IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY FOR THE SOFTWARE, TO THE EXTENT PERMITTED BY APPLICABLE LAW. EXCEPT WHEN OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES PROVIDE THE SOFTWARE &quot;AS IS&quot; WITHOUT WARRANTY OF ANY KIND, EITHER EXPRESSED OR IMPLIED, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE. THE ENTIRE RISK AS TO THE QUALITY AND PERFORMANCE OF THE SOFTWARE IS WITH YOU. SHOULD THE SOFTWARE PROVE DEFECTIVE, YOU ASSUME THE COST OF ALL NECESSARY SERVICING, REPAIR, OR CORRECTION.</p>
<p>IN NO EVENT UNLESS REQUIRED BY APPLICABLE LAW OR AGREED TO IN WRITING WILL ANY COPYRIGHT HOLDER, OR ANY OTHER PARTY WHO MAY MODIFY AND/OR REDISTRIBUTE THE SOFTWARE AS PERMITTED BY THE ABOVE LICENCE, BE LIABLE TO YOU FOR DAMAGES, INCLUDING ANY GENERAL, SPECIAL, INCIDENTAL, OR CONSEQUENTIAL DAMAGES ARISING OUT OF THE USE OR INABILITY TO USE THE SOFTWARE (INCLUDING BUT NOT LIMITED TO LOSS OF DATA OR DATA BEING RENDERED INACCURATE OR LOSSES SUSTAINED BY YOU OR THIRD PARTIES OR A FAILURE OF THE SOFTWARE TO OPERATE WITH ANY OTHER SOFTWARE), EVEN IF SUCH HOLDER OR OTHER PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.</p>
