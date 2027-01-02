---
title: "DBIx::Class::Relationship::Base(3)"
name: "dbix-class-relationship-base"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-relationship-base/"
description: "DBIx::Class::Relationship::Base – Inter-table relationships"
---

<p>DBIx::Class::Relationship::Base – Inter-table relationships</p> <h2>SYNOPSIS</h2>
<pre><code>  __PACKAGE__-&gt;add_relationship(
    spiders =&gt; 'My::DB::Result::Creatures',
    sub {
      my $args = shift;
      return {
        "$args-&gt;{foreign_alias}.id"   =&gt; { -ident =&gt; "$args-&gt;{self_alias}.id" },
        "$args-&gt;{foreign_alias}.type" =&gt; 'arachnid'
      };
    },
  );</code></pre><h2>DESCRIPTION</h2>
<p>This class provides methods to describe the relationships between the tables in your database model. These are the &quot;bare bones&quot; relationships methods, for predefined ones, look in DBIx::Class::Relationship.</p> <h2>METHODS</h2> <h3>add_relationship</h3>
<dl> 
<dt>Arguments: $rel_name, $foreign_class, $condition, $attrs</dt> 

</dl>

<pre>  __PACKAGE__-&gt;add_relationship('rel_name',
                                'Foreign::Class',
                                $condition, $attrs);
</pre>
<p>Create a custom relationship between one result source and another source, indicated by its class name.</p>
<p><i>condition</i></p>
<p>The condition argument describes the &quot;ON&quot; clause of the &quot;JOIN&quot; expression used to connect the two sources when creating SQL queries.</p>
<p>Simple equality</p>
<p>To create simple equality joins, supply a hashref containing the remote table column name as the key(s) prefixed by 'foreign.', and the corresponding local table column name as the value(s) prefixed by 'self.'. Both &quot;foreign&quot; and &quot;self&quot; are pseudo aliases and must be entered literally. They will be replaced with the actual correct table alias when the SQL is produced.</p>
<p>For example given:</p>

<pre>  My::Schema::Author-&gt;has_many(
    books =&gt; 'My::Schema::Book',
    { 'foreign.author_id' =&gt; 'self.id' }
  );
</pre>
<p>A query like:</p>

<pre>  $author_rs-&gt;search_related('books')-&gt;next
</pre>
<p>will result in the following &quot;JOIN&quot; clause:</p>

<pre>  ... FROM author me LEFT JOIN book books ON books.author_id = me.id ...
</pre>
<p>This describes a relationship between the &quot;Author&quot; table and the &quot;Book&quot; table where the &quot;Book&quot; table has a column &quot;author_id&quot; containing the ID value of the &quot;Author&quot;.</p>
<p>Similarly:</p>

<pre>  My::Schema::Book-&gt;has_many(
    editions =&gt; 'My::Schema::Edition',
    {
      'foreign.publisher_id' =&gt; 'self.publisher_id',
      'foreign.type_id'      =&gt; 'self.type_id',
    }
  );
  ...
  $book_rs-&gt;search_related('editions')-&gt;next
</pre>
<p>will result in the &quot;JOIN&quot; clause:</p>

<pre>  ... FROM book me
      LEFT JOIN edition editions ON
           editions.publisher_id = me.publisher_id
       AND editions.type_id = me.type_id ...
</pre>
<p>This describes the relationship from &quot;Book&quot; to &quot;Edition&quot;, where the &quot;Edition&quot; table refers to a publisher and a type (e.g. &quot;paperback&quot;):</p>
<p>Multiple groups of simple equality conditions</p>
<p>As is the default in SQL::Abstract::Classic, the key-value pairs will be &quot;AND&quot;ed in the resulting &quot;JOIN&quot; clause. An &quot;OR&quot; can be achieved with an arrayref. For example a condition like:</p>

<pre>  My::Schema::Item-&gt;has_many(
    related_item_links =&gt; My::Schema::Item::Links,
    [
      { 'foreign.left_itemid'  =&gt; 'self.id' },
      { 'foreign.right_itemid' =&gt; 'self.id' },
    ],
  );
</pre>
<p>will translate to the following &quot;JOIN&quot; clause:</p>

<pre> ... FROM item me JOIN item_relations related_item_links ON
         related_item_links.left_itemid = me.id
      OR related_item_links.right_itemid = me.id ...
</pre>
<p>This describes the relationship from &quot;Item&quot; to &quot;Item::Links&quot;, where &quot;Item::Links&quot; is a many-to-many linking table, linking items back to themselves in a peer fashion (without a &quot;parent-child&quot; designation)</p>
<p>Custom join conditions</p>

<pre>  NOTE: The custom join condition specification mechanism is capable of
  generating JOIN clauses of virtually unlimited complexity. This may limit
  your ability to traverse some of the more involved relationship chains the
  way you expect, *and* may bring your RDBMS to its knees. Exercise care
  when declaring relationships as described here.
</pre>
<p>To specify joins which describe more than a simple equality of column values, the custom join condition coderef syntax can be used. For example:</p>

<pre>  My::Schema::Artist-&gt;has_many(
    cds_80s =&gt; 'My::Schema::CD',
    sub {
      my $args = shift;
      return {
        &quot;$args-&gt;{foreign_alias}.artist&quot; =&gt; { -ident =&gt; &quot;$args-&gt;{self_alias}.artistid&quot; },
        &quot;$args-&gt;{foreign_alias}.year&quot;   =&gt; { '&gt;', &quot;1979&quot;, '&lt;', &quot;1990&quot; },
      };
    }
  );
  ...
  $artist_rs-&gt;search_related('cds_80s')-&gt;next;
</pre>
<p>will result in the &quot;JOIN&quot; clause:</p>

<pre>  ... FROM artist me LEFT JOIN cd cds_80s ON
        cds_80s.artist = me.artistid
    AND cds_80s.year &lt; ?
    AND cds_80s.year &gt; ?
</pre>
<p>with the bind values:</p>

<pre>   '1990', '1979'
</pre>
<p>&quot;$args-&gt;{foreign_alias}&quot; and &quot;$args-&gt;{self_alias}&quot; are supplied the same values that would be otherwise substituted for &quot;foreign&quot; and &quot;self&quot; in the simple hashref syntax case.</p>
<p>The coderef is expected to return a valid SQL::Abstract::Classic query-structure, just like what one would supply as the first argument to &quot;search&quot; in DBIx::Class::ResultSet. The return value will be passed directly to DBIx::Class::SQLMaker and the resulting SQL will be used verbatim as the &quot;ON&quot; clause of the &quot;JOIN&quot; statement associated with this relationship.</p>
<p>While every coderef-based condition must return a valid &quot;ON&quot; clause, it may elect to additionally return a simplified <b>optional</b> join-free condition consisting of a hashref with <b>all keys being fully qualified names of columns</b> <b>declared on the corresponding result source</b>. This boils down to two scenarios:</p>
<ul> <li>When relationship resolution is invoked after &quot;$result-&gt;$rel_name&quot;, as opposed to &quot;$rs-&gt;related_resultset($rel_name)&quot;, the $result object is passed to the coderef as &quot;$args-&gt;{self_result_object}&quot;.</li> <li>Alternatively when the user-space invokes resolution via &quot;$result-&gt;set_from_related( $rel_name =&gt; $foreign_values_or_object )&quot;, the corresponding data is passed to the coderef as &quot;$args-&gt;{foreign_values}&quot;, <b>always</b> in the form of a hashref. If a foreign result object is supplied (which is valid usage of &quot;set_from_related&quot;), its values will be extracted into hashref form by calling get_columns.</li>
</ul>
<p>Note that the above scenarios are mutually exclusive, that is you will be supplied none or only one of &quot;self_result_object&quot; and &quot;foreign_values&quot;. In other words if you define your condition coderef as:</p>

<pre>  sub {
    my $args = shift;
    return (
      {
        &quot;$args-&gt;{foreign_alias}.artist&quot; =&gt; { -ident =&gt; &quot;$args-&gt;{self_alias}.artistid&quot; },
        &quot;$args-&gt;{foreign_alias}.year&quot;   =&gt; { '&gt;', &quot;1979&quot;, '&lt;', &quot;1990&quot; },
      },
      ! $args-&gt;{self_result_object} ? () : {
        &quot;$args-&gt;{foreign_alias}.artist&quot; =&gt; $args-&gt;{self_result_object}-&gt;artistid,
        &quot;$args-&gt;{foreign_alias}.year&quot;   =&gt; { '&gt;', &quot;1979&quot;, '&lt;', &quot;1990&quot; },
      },
      ! $args-&gt;{foreign_values} ? () : {
        &quot;$args-&gt;{self_alias}.artistid&quot; =&gt; $args-&gt;{foreign_values}{artist},
      }
    );
  }
</pre>
<p>Then this code:</p>

<pre>    my $artist = $schema-&gt;resultset(&quot;Artist&quot;)-&gt;find({ id =&gt; 4 });
    $artist-&gt;cds_80s-&gt;all;
</pre>
<p>Can skip a &quot;JOIN&quot; altogether and instead produce:</p>

<pre>    SELECT cds_80s.cdid, cds_80s.artist, cds_80s.title, cds_80s.year, cds_80s.genreid, cds_80s.single_track
      FROM cd cds_80s
      WHERE cds_80s.artist = ?
        AND cds_80s.year &lt; ?
        AND cds_80s.year &gt; ?
</pre>
<p>With the bind values:</p>

<pre>    '4', '1990', '1979'
</pre>
<p>While this code:</p>

<pre>    my $cd = $schema-&gt;resultset(&quot;CD&quot;)-&gt;search({ artist =&gt; 1 }, { rows =&gt; 1 })-&gt;single;
    my $artist = $schema-&gt;resultset(&quot;Artist&quot;)-&gt;new({});
    $artist-&gt;set_from_related('cds_80s');
</pre>
<p>Will properly set the &quot;$artist-&gt;artistid&quot; field of this new object to 1</p>
<p>Note that in order to be able to use &quot;set_from_related&quot; (and by extension $result-&gt;create_related), the returned join free condition <b>must</b> contain only plain values/deflatable objects. For instance the &quot;year&quot; constraint in the above example prevents the relationship from being used to create related objects using &quot;$artst-&gt;create_related( cds_80s =&gt; { title =&gt; 'blah' } )&quot; (an exception will be thrown).</p>
<p>In order to allow the user to go truly crazy when generating a custom &quot;ON&quot; clause, the $args hashref passed to the subroutine contains some extra metadata. Currently the supplied coderef is executed as:</p>

<pre>  $relationship_info-&gt;{cond}-&gt;({
    self_resultsource   =&gt; The resultsource instance on which rel_name is registered
    rel_name            =&gt; The relationship name (does *NOT* always match foreign_alias)
    self_alias          =&gt; The alias of the invoking resultset
    foreign_alias       =&gt; The alias of the to-be-joined resultset (does *NOT* always match rel_name)
    # only one of these (or none at all) will ever be supplied to aid in the
    # construction of a join-free condition
    self_result_object  =&gt; The invocant *object* itself in case of a call like
                           $result_object-&gt;$rel_name( ... )
    foreign_values      =&gt; A *hashref* of related data: may be passed in directly or
                           derived via -&gt;get_columns() from a related object in case of
                           $result_object-&gt;set_from_related( $rel_name, $foreign_result_object )
    # deprecated inconsistent names, will be forever available for legacy code
    self_rowobj         =&gt; Old deprecated slot for self_result_object
    foreign_relname     =&gt; Old deprecated slot for rel_name
  });
</pre>
<p><i>attributes</i></p>
<p>The standard ResultSet attributes may be used as relationship attributes. In particular, the 'where' attribute is useful for filtering relationships:</p>

<pre>     __PACKAGE__-&gt;has_many( 'valid_users', 'MyApp::Schema::User',
        { 'foreign.user_id' =&gt; 'self.user_id' },
        { where =&gt; { valid =&gt; 1 } }
    );
</pre>
<p>The following attributes are also valid:</p>
<dl> 
<dt>join_type</dt> 
<dd>Explicitly specifies the type of join to use in the relationship. Any SQL join type is valid, e.g. &quot;LEFT&quot; or &quot;RIGHT&quot;. It will be placed in the SQL command immediately before &quot;JOIN&quot;.</dd> 
<dt>proxy =&gt; $column | \@columns | \%column</dt> 
<dd>The 'proxy' attribute can be used to retrieve values, and to perform updates if the relationship has 'cascade_update' set. The 'might_have' and 'has_one' relationships have this set by default; if you want a proxy to update across a 'belongs_to' relationship, you must set the attribute yourself.</dd>
</dl> <dl> 
<dt>\@columns</dt> 
<dd>An arrayref containing a list of accessors in the foreign class to create in the main class. If, for example, you do the following:  <pre>  MyApp::Schema::CD-&gt;might_have(liner_notes =&gt; 'MyApp::Schema::LinerNotes',
    undef, {
      proxy =&gt; [ qw/notes/ ],
    });
    </pre> <p>Then, assuming MyApp::Schema::LinerNotes has an accessor named notes, you can do:</p>  <pre>  my $cd = MyApp::Schema::CD-&gt;find(1);
  $cd-&gt;notes('Notes go here'); # set notes -- LinerNotes object is
                               # created if it doesn't exist
    </pre> <p>For a 'belongs_to relationship, note the 'cascade_update':</p>  <pre>  MyApp::Schema::Track-&gt;belongs_to( cd =&gt; 'MyApp::Schema::CD', 'cd,
      { proxy =&gt; ['title'], cascade_update =&gt; 1 }
  );
  $track-&gt;title('New Title');
  $track-&gt;update; # updates title in CD
    </pre> </dd> 
<dt>\%column</dt> 
<dd>A hashref where each key is the accessor you want installed in the main class, and its value is the name of the original in the foreign class.  <pre>  MyApp::Schema::Track-&gt;belongs_to( cd =&gt; 'MyApp::Schema::CD', 'cd', {
      proxy =&gt; { cd_title =&gt; 'title' },
  });
    </pre> <p>This will create an accessor named &quot;cd_title&quot; on the $track result object.</p> </dd>
</dl> <p>NOTE: you can pass a nested struct too, for example:</p>

<pre>  MyApp::Schema::Track-&gt;belongs_to( cd =&gt; 'MyApp::Schema::CD', 'cd', {
    proxy =&gt; [ 'year', { cd_title =&gt; 'title' } ],
  });
</pre> <dl> 
<dt>accessor</dt> 
<dd>Specifies the type of accessor that should be created for the relationship. Valid values are &quot;single&quot; (for when there is only a single related object), &quot;multi&quot; (when there can be many), and &quot;filter&quot; (for when there is a single related object, but you also want the relationship accessor to double as a column accessor). For &quot;multi&quot; accessors, an add_to_* method is also created, which calls &quot;create_related&quot; for the relationship.</dd> 
<dt>is_foreign_key_constraint</dt> 
<dd>If you are using SQL::Translator to create SQL for you and you find that it is creating constraints where it shouldn't, or not creating them where it should, set this attribute to a true or false value to override the detection of when to create constraints.</dd> 
<dt>cascade_copy</dt> 
<dd>If &quot;cascade_copy&quot; is true on a &quot;has_many&quot; relationship for an object, then when you copy the object all the related objects will be copied too. To turn this behaviour off, pass &quot;cascade_copy =&gt; 0&quot; in the $attr hashref. <p>The behaviour defaults to &quot;cascade_copy =&gt; 1&quot; for &quot;has_many&quot; relationships.</p> </dd> 
<dt>cascade_delete</dt> 
<dd>By default, DBIx::Class cascades deletes across &quot;has_many&quot;, &quot;has_one&quot; and &quot;might_have&quot; relationships. You can disable this behaviour on a per-relationship basis by supplying &quot;cascade_delete =&gt; 0&quot; in the relationship attributes. <p>The cascaded operations are performed after the requested delete, so if your database has a constraint on the relationship, it will have deleted/updated the related records or raised an exception before DBIx::Class gets to perform the cascaded operation.</p> </dd> 
<dt>cascade_update</dt> 
<dd>By default, DBIx::Class cascades updates across &quot;has_one&quot; and &quot;might_have&quot; relationships. You can disable this behaviour on a per-relationship basis by supplying &quot;cascade_update =&gt; 0&quot; in the relationship attributes. <p>The &quot;belongs_to&quot; relationship does not update across relationships by default, so if you have a 'proxy' attribute on a belongs_to and want to use 'update' on it, you must set &quot;cascade_update =&gt; 1&quot;.</p> <p>This is not a RDMS style cascade update - it purely means that when an object has update called on it, all the related objects also have update called. It will not change foreign keys automatically - you must arrange to do this yourself.</p> </dd> 
<dt>on_delete / on_update</dt> 
<dd>If you are using SQL::Translator to create SQL for you, you can use these attributes to explicitly set the desired &quot;ON DELETE&quot; or &quot;ON UPDATE&quot; constraint type. If not supplied the SQLT parser will attempt to infer the constraint type by interrogating the attributes of the <b>opposite</b> relationship. For any 'multi' relationship with &quot;cascade_delete =&gt; 1&quot;, the corresponding belongs_to relationship will be created with an &quot;ON DELETE CASCADE&quot; constraint. For any relationship bearing &quot;cascade_copy =&gt; 1&quot; the resulting belongs_to constraint will be &quot;ON UPDATE CASCADE&quot;. If you wish to disable this autodetection, and just use the RDBMS' default constraint type, pass &quot;on_delete =&gt; undef&quot; or &quot;on_delete =&gt; ''&quot;, and the same for &quot;on_update&quot; respectively.</dd> 
<dt>is_deferrable</dt> 
<dd>Tells SQL::Translator that the foreign key constraint it creates should be deferrable. In other words, the user may request that the constraint be ignored until the end of the transaction. Currently, only the PostgreSQL producer actually supports this.</dd> 
<dt>add_fk_index</dt> 
<dd>Tells SQL::Translator to add an index for this constraint. Can also be specified globally in the args to &quot;deploy&quot; in DBIx::Class::Schema or &quot;create_ddl_dir&quot; in DBIx::Class::Schema. Default is on, set to 0 to disable.</dd>
</dl> <h3>register_relationship</h3>
<dl> 
<dt>Arguments: $rel_name, $rel_info</dt> 

</dl>
<p>Registers a relationship on the class. This is called internally by DBIx::Class::ResultSourceProxy to set up Accessors and Proxies.</p> <h3>related_resultset</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: $related_resultset</dt> 

</dl>

<pre>  $rs = $cd-&gt;related_resultset('artist');
</pre>
<p>Returns a DBIx::Class::ResultSet for the relationship named $rel_name.</p> <h3>$relationship_accessor</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $result | $related_resultset | undef</dt> 

</dl>

<pre>  # These pairs do the same thing
  $result = $cd-&gt;related_resultset('artist')-&gt;single;  # has_one relationship
  $result = $cd-&gt;artist;
  $rs = $cd-&gt;related_resultset('tracks');           # has_many relationship
  $rs = $cd-&gt;tracks;
</pre>
<p>This is the recommended way to traverse through relationships, based on the &quot;accessor&quot; name given in the relationship definition.</p>
<p>This will return either a Result or a ResultSet, depending on if the relationship is &quot;single&quot; (returns only one row) or &quot;multi&quot; (returns many rows). The method may also return &quot;undef&quot; if the relationship doesn't exist for this instance (like in the case of &quot;might_have&quot; relationships).</p> <h3>search_related</h3>
<dl> 
<dt>Arguments: $rel_name, $cond?, \%attrs?</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>
<p>Run a search on a related resultset. The search will be restricted to the results represented by the DBIx::Class::ResultSet it was called upon.</p>
<p>See &quot;search_related&quot; in DBIx::Class::ResultSet for more information.</p> <h3>search_related_rs</h3>
<p>This method works exactly the same as search_related, except that it guarantees a resultset, even in list context.</p> <h3>count_related</h3>
<dl> 
<dt>Arguments: $rel_name, $cond?, \%attrs?</dt> 
 
<dt>Return Value: $count</dt> 

</dl>
<p>Returns the count of all the rows in the related resultset, restricted by the current result or where conditions.</p> <h3>new_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Create a new result object of the related foreign class. It will magically set any foreign key columns of the new object to the related primary key columns of the source object for you. The newly created result will not be saved into your storage until you call &quot;insert&quot; in DBIx::Class::Row on it.</p> <h3>create_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  my $result = $obj-&gt;create_related($rel_name, \%col_data);
</pre>
<p>Creates a new result object, similarly to new_related, and also inserts the result's data into your storage medium. See the distinction between &quot;create&quot; and &quot;new&quot; in DBIx::Class::ResultSet for details.</p> <h3>find_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data | @pk_values, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result | undef</dt> 

</dl>

<pre>  my $result = $obj-&gt;find_related($rel_name, \%col_data);
</pre>
<p>Attempt to find a related object using its primary key or unique constraints. See &quot;find&quot; in DBIx::Class::ResultSet for details.</p> <h3>find_or_new_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Find a result object of a related class. See &quot;find_or_new&quot; in DBIx::Class::ResultSet for details.</p> <h3>find_or_create_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Find or create a result object of a related class. See &quot;find_or_create&quot; in DBIx::Class::ResultSet for details.</p> <h3>update_or_create_related</h3>
<dl> 
<dt>Arguments: $rel_name, \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Update or create a result object of a related class. See &quot;update_or_create&quot; in DBIx::Class::ResultSet for details.</p> <h3>set_from_related</h3>
<dl> 
<dt>Arguments: $rel_name, $result</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  $book-&gt;set_from_related('author', $author_obj);
  $book-&gt;author($author_obj);                      ## same thing
</pre>
<p>Set column values on the current object, using related values from the given related object. This is used to associate previously separate objects, for example, to set the correct author for a book, find the Author object, then call set_from_related on the book.</p>
<p>This is called internally when you pass existing objects as values to &quot;create&quot; in DBIx::Class::ResultSet, or pass an object to a belongs_to accessor.</p>
<p>The columns are only set in the local copy of the object, call update to update them in the storage.</p> <h3>update_from_related</h3>
<dl> 
<dt>Arguments: $rel_name, $result</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  $book-&gt;update_from_related('author', $author_obj);
</pre>
<p>The same as &quot;set_from_related&quot;, but the changes are immediately updated in storage.</p> <h3>delete_related</h3>
<dl> 
<dt>Arguments: $rel_name, $cond?, \%attrs?</dt> 
 
<dt>Return Value: $underlying_storage_rv</dt> 

</dl>
<p>Delete any related row, subject to the given conditions. Internally, this calls:</p>

<pre>  $self-&gt;search_related(@_)-&gt;delete
</pre>
<p>And returns the result of that.</p> <h3>add_to_$rel</h3>
<p><b>Currently only available for </b><b>&quot;has_many&quot;</b><b>, </b><b>&quot;many_to_many&quot;</b><b> and 'multi' type</b> <b>relationships.</b></p>
<p><i>has_many / multi</i></p>
<dl> 
<dt>Arguments: \%col_data</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Creates/inserts a new result object. Internally, this calls:</p>

<pre>  $self-&gt;create_related($rel, @_)
</pre>
<p>And returns the result of that.</p>
<p><i>many_to_many</i></p>
<dl> 
<dt>Arguments: (\%col_data | $result), \%link_col_data?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  my $role = $schema-&gt;resultset('Role')-&gt;find(1);
  $actor-&gt;add_to_roles($role);
      # creates a My::DBIC::Schema::ActorRoles linking table result object
  $actor-&gt;add_to_roles({ name =&gt; 'lead' }, { salary =&gt; 15_000_000 });
      # creates a new My::DBIC::Schema::Role result object and the linking table
      # object with an extra column in the link
</pre>
<p>Adds a linking table object. If the first argument is a hash reference, the related object is created first with the column values in the hash. If an object reference is given, just the linking table object is created. In either case, any additional column values for the linking table object can be specified in &quot;\%link_col_data&quot;.</p>
<p>See &quot;many_to_many&quot; in DBIx::Class::Relationship for additional details.</p> <h3>set_$rel</h3>
<p><b>Currently only available for </b><b>&quot;many_to_many&quot;</b><b> relationships.</b></p>
<dl> 
<dt>Arguments: (\@hashrefs_of_col_data | \@result_objs), $link_vals?</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  my $actor = $schema-&gt;resultset('Actor')-&gt;find(1);
  my @roles = $schema-&gt;resultset('Role')-&gt;search({ role =&gt;
     { '-in' =&gt; ['Fred', 'Barney'] } } );
  $actor-&gt;set_roles(\@roles);
     # Replaces all of $actor's previous roles with the two named
  $actor-&gt;set_roles(\@roles, { salary =&gt; 15_000_000 });
     # Sets a column in the link table for all roles
</pre>
<p>Replace all the related objects with the given reference to a list of objects. This does a &quot;delete&quot; <b>on the link table resultset</b> to remove the association between the current object and all related objects, then calls &quot;add_to_$rel&quot; repeatedly to link all the new objects.</p>
<p>Note that this means that this method will <b>not</b> delete any objects in the table on the right side of the relation, merely that it will delete the link between them.</p>
<p>Due to a mistake in the original implementation of this method, it will also accept a list of objects or hash references. This is <b>deprecated</b> and will be removed in a future version.</p> <h3>remove_from_$rel</h3>
<p><b>Currently only available for </b><b>&quot;many_to_many&quot;</b><b> relationships.</b></p>
<dl> 
<dt>Arguments: $result</dt> 
 
<dt>Return Value: not defined</dt> 

</dl>

<pre>  my $role = $schema-&gt;resultset('Role')-&gt;find(1);
  $actor-&gt;remove_from_roles($role);
      # removes $role's My::DBIC::Schema::ActorRoles linking table result object
</pre>
<p>Removes the link between the current object and the related object. Note that the related object itself won't be deleted unless you call -&gt;<b>delete()</b> on it. This method just removes the link between the two objects.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
