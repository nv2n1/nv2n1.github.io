---
title: "DBIx::Class::Relationship(3)"
name: "dbix-class-relationship"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-relationship/"
description: "DBIx::Class::Relationship – Inter-table relationships"
---

<p>DBIx::Class::Relationship – Inter-table relationships</p> <h2>SYNOPSIS</h2>
<pre><code>  ## Creating relationships
  MyApp::Schema::Actor-&gt;has_many('actorroles' =&gt; 'MyApp::Schema::ActorRole',
                                'actor');
  MyApp::Schema::Role-&gt;has_many('actorroles' =&gt; 'MyApp::Schema::ActorRole',
                                'role');
  MyApp::Schema::ActorRole-&gt;belongs_to('role' =&gt; 'MyApp::Schema::Role');
  MyApp::Schema::ActorRole-&gt;belongs_to('actor' =&gt; 'MyApp::Schema::Actor');
  MyApp::Schema::Role-&gt;many_to_many('actors' =&gt; 'actorroles', 'actor');
  MyApp::Schema::Actor-&gt;many_to_many('roles' =&gt; 'actorroles', 'role');
  ## Using relationships
  $schema-&gt;resultset('Actor')-&gt;find({ id =&gt; 1})-&gt;roles();
  $schema-&gt;resultset('Role')-&gt;find({ id =&gt; 1 })-&gt;actorroles-&gt;search_related('actor', { Name =&gt; 'Fred' });
  $schema-&gt;resultset('Actor')-&gt;add_to_roles({ Name =&gt; 'Sherlock Holmes'});</code></pre><p>See DBIx::Class::Manual::Cookbook for more.</p><h2>DESCRIPTION</h2>
<p>The word <i>Relationship</i> has a specific meaning in DBIx::Class, see the definition in the Glossary.</p>
<p>This class provides methods to set up relationships between the tables in your database model. Relationships are the most useful and powerful technique that DBIx::Class provides. To create efficient database queries, create relationships between any and all tables that have something in common, for example if you have a table Authors:</p>

<pre>  ID  | Name | Age
 ------------------
   1  | Fred | 30
   2  | Joe  | 32
</pre>
<p>and a table Books:</p>

<pre>  ID  | Author | Name
 --------------------
   1  |      1 | Rulers of the universe
   2  |      1 | Rulers of the galaxy
</pre>
<p>Then without relationships, the method of getting all books by Fred goes like this:</p>

<pre> my $fred = $schema-&gt;resultset('Author')-&gt;find({ Name =&gt; 'Fred' });
 my $fredsbooks = $schema-&gt;resultset('Book')-&gt;search({ Author =&gt; $fred-&gt;ID });
</pre>
<p>With a has_many relationship called &quot;books&quot; on Author (see below for details), we can do this instead:</p>

<pre> my $fredsbooks = $schema-&gt;resultset('Author')-&gt;find({ Name =&gt; 'Fred' })-&gt;books;
</pre>
<p>Each relationship sets up an accessor method on the Result objects that represent the items of your table. From ResultSet objects, the relationships can be searched using the &quot;search_related&quot; method. In list context, each returns a list of Result objects for the related class, in scalar context, a new ResultSet representing the joined tables is returned. Thus, the calls can be chained to produce complex queries. Since the database is not actually queried until you attempt to retrieve the data for an actual item, no time is wasted producing them.</p>

<pre> my $cheapfredbooks = $schema-&gt;resultset('Author')-&gt;find({
   Name =&gt; 'Fred',
 })-&gt;books-&gt;search_related('prices', {
   Price =&gt; { '&lt;=' =&gt; '5.00' },
 });
</pre>
<p>will produce a query something like:</p>

<pre> SELECT * FROM Author me
 LEFT JOIN Books books ON books.author = me.id
 LEFT JOIN Prices prices ON prices.book = books.id
 WHERE prices.Price &lt;= 5.00
</pre>
<p>all without needing multiple fetches.</p>
<p>Only the helper methods for setting up standard relationship types are documented here. For the basic, lower-level methods, and a description of all the useful *_related methods that you get for free, see DBIx::Class::Relationship::Base.</p> <h2>METHODS</h2>
<p>All helper methods are called similar to the following template:</p>

<pre>  __PACKAGE__-&gt;$method_name('rel_name', 'Foreign::Class', \%cond|\@cond|\&amp;cond?, \%attrs?);
</pre>
<p>Both &quot;cond&quot; and &quot;attrs&quot; are optional. Pass &quot;undef&quot; for &quot;cond&quot; if you want to use the default value for it, but still want to set &quot;attrs&quot;.</p>
<p>See &quot;condition&quot; in DBIx::Class::Relationship::Base for full documentation on definition of the &quot;cond&quot; argument.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on the attributes that are allowed in the &quot;attrs&quot; argument.</p> <h3>belongs_to</h3>
<dl> 
<dt>Arguments: $accessor_name, $related_class, $our_fk_column|\%cond|\@cond|\$cond?, \%attrs?</dt> 

</dl>
<p>Creates a relationship where the calling class stores the foreign class's primary key in one (or more) of the calling class columns. This relationship defaults to using $accessor_name as the column name in this class to resolve the join against the primary key from $related_class, unless $our_fk_column specifies the foreign key column in this class or &quot;cond&quot; specifies a reference to a join condition.</p>
<dl> 
<dt>accessor_name</dt> 
<dd>This argument is the name of the method you can call on a Result object to retrieve the instance of the foreign class matching this relationship. This is often called the &quot;relation(ship) name&quot;. <p>Use this accessor_name in &quot;join&quot; in DBIx::Class::ResultSet or &quot;prefetch&quot; in DBIx::Class::ResultSet to join to the foreign table indicated by this relationship.</p> </dd> 
<dt>related_class</dt> 
<dd>This is the class name of the table referenced by the foreign key in this class.</dd> 
<dt>our_fk_column</dt> 
<dd>The column name on this class that contains the foreign key. <p>OR</p> </dd> 
<dt>cond</dt> 
<dd>A hashref, arrayref or coderef specifying a custom join expression. For more info see &quot;condition&quot; in DBIx::Class::Relationship::Base.</dd>
</dl>

<pre>  # in a Book class (where Author has many Books)
  My::DBIC::Schema::Book-&gt;belongs_to(
    author =&gt;
    'My::DBIC::Schema::Author',
    'author_id'
  );
  # OR (same result)
  My::DBIC::Schema::Book-&gt;belongs_to(
    author =&gt;
    'My::DBIC::Schema::Author',
    { 'foreign.author_id' =&gt; 'self.author_id' }
  );
  # OR (similar result but uglier accessor name)
  My::DBIC::Schema::Book-&gt;belongs_to(
    author_id =&gt;
    'My::DBIC::Schema::Author'
  );
  # Usage
  my $author_obj = $book-&gt;author; # get author object
  $book-&gt;author( $new_author_obj ); # set author object
  $book-&gt;author_id(); # get the plain id
  # To retrieve the plain id if you used the ugly version:
  $book-&gt;get_column('author_id');
</pre>
<p>If some of the foreign key columns are nullable you probably want to set the join_type attribute to &quot;left&quot; explicitly so that SQL expressing this relation is composed with a &quot;LEFT JOIN&quot; (as opposed to &quot;INNER JOIN&quot; which is default for &quot;belongs_to&quot; relationships). This ensures that relationship traversal works consistently in all situations. (i.e. resultsets involving join or prefetch). The modified declaration is shown below:</p>

<pre>  # in a Book class (where Author has_many Books)
  __PACKAGE__-&gt;belongs_to(
    author =&gt;
    'My::DBIC::Schema::Author',
    'author',
    { join_type =&gt; 'left' }
  );
</pre>
<p>Cascading deletes are off by default on a &quot;belongs_to&quot; relationship. To turn them on, pass &quot;cascade_delete =&gt; 1&quot; in the $attr hashref.</p>
<p>By default, DBIC will return undef and avoid querying the database if a &quot;belongs_to&quot; accessor is called when any part of the foreign key IS NULL. To disable this behavior, pass &quot;undef_on_null_fk =&gt; 0&quot; in the &quot;\%attrs&quot; hashref.</p>
<p>NOTE: If you are used to Class::DBI relationships, this is the equivalent of &quot;has_a&quot;.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on relationship methods and valid relationship attributes. Also see DBIx::Class::ResultSet for a list of standard resultset attributes which can be assigned to relationships as well.</p> <h3>has_many</h3>
<dl> 
<dt>Arguments: $accessor_name, $related_class, $their_fk_column|\%cond|\@cond|\&amp;cond?, \%attrs?</dt> 

</dl>
<p>Creates a one-to-many relationship where the foreign class refers to this class's primary key. This relationship refers to zero or more records in the foreign table (e.g. a &quot;LEFT JOIN&quot;). This relationship defaults to using the end of this classes namespace as the foreign key in $related_class to resolve the join, unless $their_fk_column specifies the foreign key column in $related_class or &quot;cond&quot; specifies a reference to a join condition.</p>
<dl> 
<dt>accessor_name</dt> 
<dd>This argument is the name of the method you can call on a Result object to retrieve a resultset of the related class restricted to the ones related to the result object. In list context it returns the result objects. This is often called the &quot;relation(ship) name&quot;. <p>Use this accessor_name in &quot;join&quot; in DBIx::Class::ResultSet or &quot;prefetch&quot; in DBIx::Class::ResultSet to join to the foreign table indicated by this relationship.</p> </dd> 
<dt>related_class</dt> 
<dd>This is the class name of the table which contains a foreign key column containing PK values of this class.</dd> 
<dt>their_fk_column</dt> 
<dd>The column name on the related class that contains the foreign key. <p>OR</p> </dd> 
<dt>cond</dt> 
<dd>A hashref, arrayref or coderef specifying a custom join expression. For more info see &quot;condition&quot; in DBIx::Class::Relationship::Base.</dd>
</dl>

<pre>  # in an Author class (where Author has_many Books)
  # assuming related class is storing our PK in &quot;author_id&quot;
  My::DBIC::Schema::Author-&gt;has_many(
    books =&gt;
    'My::DBIC::Schema::Book',
    'author_id'
  );
  # OR (same result)
  My::DBIC::Schema::Author-&gt;has_many(
    books =&gt;
    'My::DBIC::Schema::Book',
    { 'foreign.author_id' =&gt; 'self.id' },
  );
  # OR (similar result, assuming related_class is storing our PK, in &quot;author&quot;)
  # (the &quot;author&quot; is guessed at from &quot;Author&quot; in the class namespace)
  My::DBIC::Schema::Author-&gt;has_many(
    books =&gt;
    'My::DBIC::Schema::Book',
  );
  # Usage
  # resultset of Books belonging to author
  my $booklist = $author-&gt;books;
  # resultset of Books belonging to author, restricted by author name
  my $booklist = $author-&gt;books({
    name =&gt; { LIKE =&gt; '%macaroni%' },
    { prefetch =&gt; [qw/book/],
  });
  # array of Book objects belonging to author
  my @book_objs = $author-&gt;books;
  # force resultset even in list context
  my $books_rs = $author-&gt;books;
  ( $books_rs ) = $obj-&gt;books_rs;
  # create a new book for this author, the relation fields are auto-filled
  $author-&gt;create_related('books', \%col_data);
  # alternative method for the above
  $author-&gt;add_to_books(\%col_data);
</pre>
<p>Three methods are created when you create a has_many relationship. The first method is the expected accessor method, $accessor_name(). The second is almost exactly the same as the accessor method but &quot;_rs&quot; is added to the end of the method name, eg $accessor_name_rs(). This method works just like the normal accessor, except that it always returns a resultset, even in list context. The third method, named &quot;add_to_$rel_name&quot;, will also be added to your Row items; this allows you to insert new related items, using the same mechanism as in &quot;create_related&quot; in DBIx::Class::Relationship::Base.</p>
<p>If you delete an object in a class with a &quot;has_many&quot; relationship, all the related objects will be deleted as well. To turn this behaviour off, pass &quot;cascade_delete =&gt; 0&quot; in the $attr hashref.</p>
<p>The cascaded operations are performed after the requested delete or update, so if your database has a constraint on the relationship, it will have deleted/updated the related records or raised an exception before DBIx::Class gets to perform the cascaded operation.</p>
<p>If you copy an object in a class with a &quot;has_many&quot; relationship, all the related objects will be copied as well. To turn this behaviour off, pass &quot;cascade_copy =&gt; 0&quot; in the $attr hashref. The behaviour defaults to &quot;cascade_copy =&gt; 1&quot;.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on relationship methods and valid relationship attributes. Also see DBIx::Class::ResultSet for a list of standard resultset attributes which can be assigned to relationships as well.</p> <h3>might_have</h3>
<dl> 
<dt>Arguments: $accessor_name, $related_class, $their_fk_column|\%cond|\@cond|\&amp;cond?, \%attrs?</dt> 

</dl>
<p>Creates an optional one-to-one relationship with a class. This relationship defaults to using $accessor_name as the foreign key in $related_class to resolve the join, unless $their_fk_column specifies the foreign key column in $related_class or &quot;cond&quot; specifies a reference to a join condition.</p>
<dl> 
<dt>accessor_name</dt> 
<dd>This argument is the name of the method you can call on a Result object to retrieve the instance of the foreign class matching this relationship. This is often called the &quot;relation(ship) name&quot;. <p>Use this accessor_name in &quot;join&quot; in DBIx::Class::ResultSet or &quot;prefetch&quot; in DBIx::Class::ResultSet to join to the foreign table indicated by this relationship.</p> </dd> 
<dt>related_class</dt> 
<dd>This is the class name of the table which contains a foreign key column containing PK values of this class.</dd> 
<dt>their_fk_column</dt> 
<dd>The column name on the related class that contains the foreign key. <p>OR</p> </dd> 
<dt>cond</dt> 
<dd>A hashref, arrayref or coderef specifying a custom join expression. For more info see &quot;condition&quot; in DBIx::Class::Relationship::Base.</dd>
</dl>

<pre>  # Author may have an entry in the pseudonym table
  My::DBIC::Schema::Author-&gt;might_have(
    pseudonym =&gt;
    'My::DBIC::Schema::Pseudonym',
    'author_id',
  );
  # OR (same result, assuming the related_class stores our PK)
  My::DBIC::Schema::Author-&gt;might_have(
    pseudonym =&gt;
    'My::DBIC::Schema::Pseudonym',
  );
  # OR (same result)
  My::DBIC::Schema::Author-&gt;might_have(
    pseudonym =&gt;
    'My::DBIC::Schema::Pseudonym',
    { 'foreign.author_id' =&gt; 'self.id' },
  );
  # Usage
  my $pname = $author-&gt;pseudonym; # to get the Pseudonym object
</pre>
<p>If you update or delete an object in a class with a &quot;might_have&quot; relationship, the related object will be updated or deleted as well. To turn off this behavior, add &quot;cascade_delete =&gt; 0&quot; to the $attr hashref.</p>
<p>The cascaded operations are performed after the requested delete or update, so if your database has a constraint on the relationship, it will have deleted/updated the related records or raised an exception before DBIx::Class gets to perform the cascaded operation.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on relationship methods and valid relationship attributes. Also see DBIx::Class::ResultSet for a list of standard resultset attributes which can be assigned to relationships as well.</p>
<p>Note that if you supply a condition on which to join, and the column in the current table allows nulls (i.e., has the &quot;is_nullable&quot; attribute set to a true value), than &quot;might_have&quot; will warn about this because it's naughty and you shouldn't do that. The warning will look something like:</p>

<pre>  &quot;might_have/has_one&quot; must not be on columns with is_nullable set to true (MySchema::SomeClass/key)
</pre>
<p>If you must be naughty, you can suppress the warning by setting &quot;DBIC_DONT_VALIDATE_RELS&quot; environment variable to a true value. Otherwise, you probably just meant to use &quot;DBIx::Class::Relationship/belongs_to&quot;.</p> <h3>has_one</h3>
<dl> 
<dt>Arguments: $accessor_name, $related_class, $their_fk_column|\%cond|\@cond|\&amp;cond?, \%attrs?</dt> 

</dl>
<p>Creates a one-to-one relationship with a class. This relationship defaults to using $accessor_name as the foreign key in $related_class to resolve the join, unless $their_fk_column specifies the foreign key column in $related_class or &quot;cond&quot; specifies a reference to a join condition.</p>
<dl> 
<dt>accessor_name</dt> 
<dd>This argument is the name of the method you can call on a Result object to retrieve the instance of the foreign class matching this relationship. This is often called the &quot;relation(ship) name&quot;. <p>Use this accessor_name in &quot;join&quot; in DBIx::Class::ResultSet or &quot;prefetch&quot; in DBIx::Class::ResultSet to join to the foreign table indicated by this relationship.</p> </dd> 
<dt>related_class</dt> 
<dd>This is the class name of the table which contains a foreign key column containing PK values of this class.</dd> 
<dt>their_fk_column</dt> 
<dd>The column name on the related class that contains the foreign key. <p>OR</p> </dd> 
<dt>cond</dt> 
<dd>A hashref, arrayref or coderef specifying a custom join expression. For more info see &quot;condition&quot; in DBIx::Class::Relationship::Base.</dd>
</dl>

<pre>  # Every book has exactly one ISBN
  My::DBIC::Schema::Book-&gt;has_one(
    isbn =&gt;
    'My::DBIC::Schema::ISBN',
    'book_id',
  );
  # OR (same result, assuming related_class stores our PK)
  My::DBIC::Schema::Book-&gt;has_one(
    isbn =&gt;
    'My::DBIC::Schema::ISBN',
  );
  # OR (same result)
  My::DBIC::Schema::Book-&gt;has_one(
    isbn =&gt;
    'My::DBIC::Schema::ISBN',
    { 'foreign.book_id' =&gt; 'self.id' },
  );
  # Usage
  my $isbn_obj = $book-&gt;isbn; # to get the ISBN object
</pre>
<p>Creates a one-to-one relationship with another class. This is just like &quot;might_have&quot;, except the implication is that the other object is always present. The only difference between &quot;has_one&quot; and &quot;might_have&quot; is that &quot;has_one&quot; uses an (ordinary) inner join, whereas &quot;might_have&quot; defaults to a left join.</p>
<p>The has_one relationship should be used when a row in the table must have exactly one related row in another table. If the related row might not exist in the foreign table, use the &quot;might_have&quot; in DBIx::Class::Relationship relationship.</p>
<p>In the above example, each Book in the database is associated with exactly one ISBN object.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on relationship methods and valid relationship attributes. Also see DBIx::Class::ResultSet for a list of standard resultset attributes which can be assigned to relationships as well.</p>
<p>Note that if you supply a condition on which to join, if the column in the current table allows nulls (i.e., has the &quot;is_nullable&quot; attribute set to a true value), than warnings might apply just as with &quot;might_have&quot; in DBIx::Class::Relationship.</p> <h3>many_to_many</h3>
<dl> 
<dt>Arguments: $accessor_name, $link_rel_name, $foreign_rel_name, \%attrs?</dt> 

</dl>
<p>&quot;many_to_many&quot; is a <i>Relationship bridge</i> which has a specific meaning in DBIx::Class, see the definition in the Glossary.</p>
<p>&quot;many_to_many&quot; is not strictly a relationship in its own right. Instead, it is a bridge between two resultsets which provide the same kind of convenience accessors as true relationships provide. Although the accessor will return a resultset or collection of objects just like has_many does, you cannot call &quot;related_resultset&quot; and similar methods which operate on true relationships.</p>
<dl> 
<dt>accessor_name</dt> 
<dd>This argument is the name of the method you can call on a Result object to retrieve the rows matching this relationship. <p>On a many_to_many, unlike other relationships, this cannot be used in &quot;search&quot; in DBIx::Class::ResultSet to join tables. Use the relations bridged across instead.</p> </dd> 
<dt>link_rel_name</dt> 
<dd>This is the accessor_name from the has_many relationship we are bridging from.</dd> 
<dt>foreign_rel_name</dt> 
<dd>This is the accessor_name of the belongs_to relationship in the link table that we are bridging across (which gives us the table we are bridging to).</dd>
</dl>
<p>To create a many_to_many relationship from Actor to Role:</p>

<pre>  My::DBIC::Schema::Actor-&gt;has_many( actor_roles =&gt;
                                     'My::DBIC::Schema::ActorRoles',
                                     'actor' );
  My::DBIC::Schema::ActorRoles-&gt;belongs_to( role =&gt;
                                            'My::DBIC::Schema::Role' );
  My::DBIC::Schema::ActorRoles-&gt;belongs_to( actor =&gt;
                                            'My::DBIC::Schema::Actor' );
  My::DBIC::Schema::Actor-&gt;many_to_many( roles =&gt; 'actor_roles',
                                         'role' );
</pre>
<p>And, for the reverse relationship, from Role to Actor:</p>

<pre>  My::DBIC::Schema::Role-&gt;has_many( actor_roles =&gt;
                                    'My::DBIC::Schema::ActorRoles',
                                    'role' );
  My::DBIC::Schema::Role-&gt;many_to_many( actors =&gt; 'actor_roles', 'actor' );
</pre>
<p>To add a role for your actor, and fill in the year of the role in the actor_roles table:</p>

<pre>  $actor-&gt;add_to_roles($role, { year =&gt; 1995 });
</pre>
<p>In the above example, ActorRoles is the link table class, and Role is the foreign class. The $link_rel_name parameter is the name of the accessor for the has_many relationship from this table to the link table, and the $foreign_rel_name parameter is the accessor for the belongs_to relationship from the link table to the foreign table.</p>
<p>To use many_to_many, existing relationships from the original table to the link table, and from the link table to the end table must already exist, these relation names are then used in the many_to_many call.</p>
<p>In the above example, the Actor class will have 3 many_to_many accessor methods set: &quot;roles&quot;, &quot;add_to_roles&quot;, &quot;set_roles&quot;, and similarly named accessors will be created for the Role class for the &quot;actors&quot; many_to_many relationship.</p>
<p>See &quot;attributes&quot; in DBIx::Class::Relationship::Base for documentation on relationship methods and valid relationship attributes. Also see DBIx::Class::ResultSet for a list of standard resultset attributes which can be assigned to relationships as well.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
