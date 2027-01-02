---
title: "DBIx::Class::ResultSet(3)"
name: "dbix-class-resultset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-resultset/"
description: "DBIx::Class::ResultSet – Represents a query used for fetching a set of results."
---

<p>DBIx::Class::ResultSet – Represents a query used for fetching a set of results.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $users_rs = $schema-&gt;resultset('User');
  while( $user = $users_rs-&gt;next) {
    print $user-&gt;username;
  }
  my $registered_users_rs = $schema-&gt;resultset('User')-&gt;search({ registered =&gt; 1 });
  my @cds_in_2005 = $schema-&gt;resultset('CD')-&gt;search({ year =&gt; 2005 })-&gt;all();</code></pre><h2>DESCRIPTION</h2>
<p>A ResultSet is an object which stores a set of conditions representing a query. It is the backbone of DBIx::Class (i.e. the really important/useful bit).</p>
<p>No SQL is executed on the database when a ResultSet is created, it just stores all the conditions needed to create the query.</p>
<p>A basic ResultSet representing the data of an entire table is returned by calling &quot;resultset&quot; on a DBIx::Class::Schema and passing in a Source name.</p>

<pre>  my $users_rs = $schema-&gt;resultset('User');
</pre>
<p>A new ResultSet is returned from calling &quot;search&quot; on an existing ResultSet. The new one will contain all the conditions of the original, plus any new conditions added in the &quot;search&quot; call.</p>
<p>A ResultSet also incorporates an implicit iterator. &quot;next&quot; and &quot;reset&quot; can be used to walk through all the DBIx::Class::Rows the ResultSet represents.</p>
<p>The query that the ResultSet represents is <b>only</b> executed against the database when these methods are called: &quot;find&quot;, &quot;next&quot;, &quot;all&quot;, &quot;first&quot;, &quot;single&quot;, &quot;count&quot;.</p>
<p>If a resultset is used in a numeric context it returns the &quot;count&quot;. However, if it is used in a boolean context it is <b>always</b> true. So if you want to check if a resultset has any results, you must use &quot;if $rs != 0&quot;.</p> <h2>EXAMPLES</h2> <h3>Chaining resultsets</h3>
<p>Let's say you've got a query that needs to be run to return some data to the user. But, you have an authorization system in place that prevents certain users from seeing certain information. So, you want to construct the basic query in one method, but add constraints to it in another.</p>

<pre>  sub get_data {
    my $self = shift;
    my $request = $self-&gt;get_request; # Get a request object somehow.
    my $schema = $self-&gt;result_source-&gt;schema;
    my $cd_rs = $schema-&gt;resultset('CD')-&gt;search({
      title =&gt; $request-&gt;param('title'),
      year =&gt; $request-&gt;param('year'),
    });
    $cd_rs = $self-&gt;apply_security_policy( $cd_rs );
    return $cd_rs-&gt;all();
  }
  sub apply_security_policy {
    my $self = shift;
    my ($rs) = @_;
    return $rs-&gt;search({
      subversive =&gt; 0,
    });
  }
</pre>
<p><i>Resolving conditions and attributes</i></p>
<p>When a resultset is chained from another resultset (e.g.: &quot;my $new_rs = $old_rs-&gt;search(\%extra_cond, \%attrs)&quot;), conditions and attributes with the same keys need resolving.</p>
<p>If any of &quot;columns&quot;, &quot;select&quot;, &quot;as&quot; are present, they reset the original selection, and start the selection &quot;clean&quot;.</p>
<p>The &quot;join&quot;, &quot;prefetch&quot;, &quot;+columns&quot;, &quot;+select&quot;, &quot;+as&quot; attributes are merged into the existing ones from the original resultset.</p>
<p>The &quot;where&quot; and &quot;having&quot; attributes, and any search conditions, are merged with an SQL &quot;AND&quot; to the existing condition from the original resultset.</p>
<p>All other attributes are overridden by any new ones supplied in the search attributes.</p> <h3>Multiple queries</h3>
<p>Since a resultset just defines a query, you can do all sorts of things with it with the same object.</p>

<pre>  # Don't hit the DB yet.
  my $cd_rs = $schema-&gt;resultset('CD')-&gt;search({
    title =&gt; 'something',
    year =&gt; 2009,
  });
  # Each of these hits the DB individually.
  my $count = $cd_rs-&gt;count;
  my $most_recent = $cd_rs-&gt;get_column('date_released')-&gt;max();
  my @records = $cd_rs-&gt;all;
</pre>
<p>And it's not just limited to SELECT statements.</p>

<pre>  $cd_rs-&gt;delete();
</pre>
<p>This is even cooler:</p>

<pre>  $cd_rs-&gt;create({ artist =&gt; 'Fred' });
</pre>
<p>Which is the same as:</p>

<pre>  $schema-&gt;resultset('CD')-&gt;create({
    title =&gt; 'something',
    year =&gt; 2009,
    artist =&gt; 'Fred'
  });
</pre>
<p>See: &quot;search&quot;, &quot;count&quot;, &quot;get_column&quot;, &quot;all&quot;, &quot;create&quot;.</p> <h3>Custom ResultSet classes</h3>
<p>To add methods to your resultsets, you can subclass DBIx::Class::ResultSet, similar to:</p>

<pre>  package MyApp::Schema::ResultSet::User;
  use strict;
  use warnings;
  use base 'DBIx::Class::ResultSet';
  sub active {
    my $self = shift;
    $self-&gt;search({ $self-&gt;current_source_alias . '.active' =&gt; 1 });
  }
  sub unverified {
    my $self = shift;
    $self-&gt;search({ $self-&gt;current_source_alias . '.verified' =&gt; 0 });
  }
  sub created_n_days_ago {
    my ($self, $days_ago) = @_;
    $self-&gt;search({
      $self-&gt;current_source_alias . '.create_date' =&gt; {
        '&lt;=',
      $self-&gt;result_source-&gt;schema-&gt;storage-&gt;datetime_parser-&gt;format_datetime(
        DateTime-&gt;now( time_zone =&gt; 'UTC' )-&gt;subtract( days =&gt; $days_ago )
      )}
    });
  }
  sub users_to_warn { shift-&gt;active-&gt;unverified-&gt;created_n_days_ago(7) }
  1;
</pre>
<p>See &quot;load_namespaces&quot; in DBIx::Class::Schema on how DBIC can discover and automatically attach Result-specific ResulSet classes.</p>
<p><i>ResultSet subclassing with Moose and similar constructor-providers</i></p>
<p>Using Moose or Moo in your ResultSet classes is usually overkill, but you may find it useful if your ResultSets contain a lot of business logic (e.g. &quot;has xml_parser&quot;, &quot;has json&quot;, etc) or if you just prefer to organize your code via roles.</p>
<p>In order to write custom ResultSet classes with Moo you need to use the following template. The BUILDARGS is necessary due to the unusual signature of the constructor provided by DBIC <br/> &quot;-&gt;new($source, \%args)&quot;.</p>

<pre>  use Moo;
  extends 'DBIx::Class::ResultSet';
  sub BUILDARGS { $_[2] || {} } # ::RS::new() expects my ($class, $rsrc, $args) = @_
  ...your code...
  1;
</pre>
<p>If you want to build your custom ResultSet classes with Moose, you need a similar, though a little more elaborate template in order to interface the inlining of the Moose-provided object constructor, with the DBIC one.</p>

<pre>  package MyApp::Schema::ResultSet::User;
  use Moose;
  use MooseX::NonMoose;
  extends 'DBIx::Class::ResultSet';
  sub BUILDARGS { $_[2] || {} } # ::RS::new() expects my ($class, $rsrc, $args) = @_
  ...your code...
  __PACKAGE__-&gt;meta-&gt;make_immutable;
  1;
</pre>
<p>The MooseX::NonMoose is necessary so that the Moose constructor does not entirely overwrite the DBIC one (in contrast Moo does this automatically). Alternatively, you can skip MooseX::NonMoose and get by with just Moose instead by doing:</p>

<pre>  __PACKAGE__-&gt;meta-&gt;make_immutable(inline_constructor =&gt; 0);
</pre> <h2>METHODS</h2> <h3>new</h3>
<dl> 
<dt>Arguments: $source, \%attrs?</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>The resultset constructor. Takes a source object (usually a DBIx::Class::ResultSourceProxy::Table) and an attribute hash (see &quot;ATTRIBUTES&quot; below). Does not perform any queries -- these are executed as needed by the other methods.</p>
<p>Generally you never construct a resultset manually. Instead you get one from e.g. a &quot;$schema-&gt;resultset('$source_name')&quot; or &quot;$another_resultset-&gt;search(...)&quot; (the later called in scalar context):</p>

<pre>  my $rs = $schema-&gt;resultset('CD')-&gt;search({ title =&gt; '100th Window' });
</pre>
<dl> 
<dt>WARNING</dt> 
<dd>If called on an object, proxies to &quot;new_result&quot; instead, so  <pre>  my $cd = $schema-&gt;resultset('CD')-&gt;new({ title =&gt; 'Spoon' });
    </pre> <p>will return a CD object, not a ResultSet, and is equivalent to:</p>  <pre>  my $cd = $schema-&gt;resultset('CD')-&gt;new_result({ title =&gt; 'Spoon' });
    </pre> <p>Please also keep in mind that many internals call &quot;new_result&quot; directly, so overloading this method with the idea of intercepting new result object creation <b>will not work</b>. See also warning pertaining to &quot;create&quot;.</p> </dd>
</dl> <h3>search</h3>
<dl> 
<dt>Arguments: $cond | undef, \%attrs?</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>

<pre>  my @cds    = $cd_rs-&gt;search({ year =&gt; 2001 }); # &quot;... WHERE year = 2001&quot;
  my $new_rs = $cd_rs-&gt;search({ year =&gt; 2005 });
  my $new_rs = $cd_rs-&gt;search([ { year =&gt; 2005 }, { year =&gt; 2004 } ]);
                 # year = 2005 OR year = 2004
</pre>
<p>In list context, &quot;-&gt;all()&quot; is called implicitly on the resultset, thus returning a list of result objects instead. To avoid that, use &quot;search_rs&quot;.</p>
<p>If you need to pass in additional attributes but no additional condition, call it as &quot;search(undef, \%attrs)&quot;.</p>

<pre>  # &quot;SELECT name, artistid FROM $artist_table&quot;
  my @all_artists = $schema-&gt;resultset('Artist')-&gt;search(undef, {
    columns =&gt; [qw/name artistid/],
  });
</pre>
<p>For a list of attributes that can be passed to &quot;search&quot;, see &quot;ATTRIBUTES&quot;. For more examples of using this function, see Searching. For a complete documentation for the first argument, see &quot;WHERE CLAUSES&quot; in SQL::Abstract::Classic and its extension DBIx::Class::SQLMaker.</p>
<p>For more help on using joins with search, see DBIx::Class::Manual::Joining.</p>
<p><i>CAVEAT</i></p>
<p>Note that &quot;search&quot; does not process/deflate any of the values passed in the SQL::Abstract::Classic-compatible search condition structure. This is unlike other condition-bound methods &quot;new_result&quot;, &quot;create&quot; and &quot;find&quot;. The user must ensure manually that any value passed to this method will stringify to something the RDBMS knows how to deal with. A notable example is the handling of DateTime objects, for more info see: &quot;Formatting DateTime objects in queries&quot; in DBIx::Class::Manual::Cookbook.</p> <h3>search_rs</h3>
<dl> 
<dt>Arguments: $cond, \%attrs?</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>This method does the same exact thing as <b>search()</b> except it will always return a resultset, even in list context.</p> <h3>search_literal</h3>
<p><b>CAVEAT</b>: &quot;search_literal&quot; is provided for Class::DBI compatibility and should only be used in that context. &quot;search_literal&quot; is a convenience method. It is equivalent to calling &quot;$schema-&gt;search(\[])&quot;, but if you want to ensure columns are bound correctly, use &quot;search&quot;.</p>
<p>See &quot;SEARCHING&quot; in DBIx::Class::Manual::Cookbook and &quot;Searching&quot; in DBIx::Class::Manual::FAQ for searching techniques that do not require &quot;search_literal&quot;.</p>
<dl> 
<dt>Arguments: $sql_fragment, @standalone_bind_values</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>

<pre>  my @cds   = $cd_rs-&gt;search_literal('year = ? AND title = ?', qw/2001 Reload/);
  my $newrs = $artist_rs-&gt;search_literal('name = ?', 'Metallica');
</pre>
<p>Pass a literal chunk of SQL to be added to the conditional part of the resultset query.</p>
<p>Example of how to use &quot;search&quot; instead of &quot;search_literal&quot;</p>

<pre>  my @cds = $cd_rs-&gt;search_literal('cdid = ? AND (artist = ? OR artist = ?)', (2, 1, 2));
  my @cds = $cd_rs-&gt;search(\[ 'cdid = ? AND (artist = ? OR artist = ?)', [ 'cdid', 2 ], [ 'artist', 1 ], [ 'artist', 2 ] ]);
</pre> <h3>find</h3>
<dl> 
<dt>Arguments: \%columns_values | @pk_values, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result | undef</dt> 

</dl>
<p>Finds and returns a single row based on supplied criteria. Takes either a hashref with the same format as &quot;create&quot; (including inference of foreign keys from related objects), or a list of primary key values in the same order as the primary columns declaration on the &quot;result_source&quot;.</p>
<p>In either case an attempt is made to combine conditions already existing on the resultset with the condition passed to this method.</p>
<p>To aid with preparing the correct query for the storage you may supply the &quot;key&quot; attribute, which is the name of a unique constraint (the unique constraint corresponding to the primary columns is always named &quot;primary&quot;). If the &quot;key&quot; attribute has been supplied, and DBIC is unable to construct a query that satisfies the named unique constraint fully ( non-NULL values for each column member of the constraint) an exception is thrown.</p>
<p>If no &quot;key&quot; is specified, the search is carried over all unique constraints which are fully defined by the available condition.</p>
<p>If no such constraint is found, &quot;find&quot; currently defaults to a simple search-&gt;(\%column_values) which may or may not do what you expect. Note that this fallback behavior may be deprecated in further versions. If you need to search with arbitrary conditions - use &quot;search&quot;. If the query resulting from this fallback produces more than one row, a warning to the effect is issued, though only the first row is constructed and returned as $result_object.</p>
<p>In addition to &quot;key&quot;, &quot;find&quot; recognizes and applies standard resultset attributes in the same way as &quot;search&quot; does.</p>
<p>Note that if you have extra concerns about the correctness of the resulting query you need to specify the &quot;key&quot; attribute and supply the entire condition as an argument to find (since it is not always possible to perform the combination of the resultset condition with the supplied one, especially if the resultset condition contains literal sql).</p>
<p>For example, to find a row by its primary key:</p>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;find(5);
</pre>
<p>You can also find a row by a specific unique constraint:</p>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;find(
    {
      artist =&gt; 'Massive Attack',
      title  =&gt; 'Mezzanine',
    },
    { key =&gt; 'cd_artist_title' }
  );
</pre>
<p>See also &quot;find_or_create&quot; and &quot;update_or_create&quot;.</p> <h3>search_related</h3>
<dl> 
<dt>Arguments: $rel_name, $cond?, \%attrs?</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>

<pre>  $new_rs = $cd_rs-&gt;search_related('artist', {
    name =&gt; 'Emo-R-Us',
  });
</pre>
<p>Searches the specified relationship, optionally specifying a condition and attributes for matching records. See &quot;ATTRIBUTES&quot; for more information.</p>
<p>In list context, &quot;-&gt;all()&quot; is called implicitly on the resultset, thus returning a list of result objects instead. To avoid that, use &quot;search_related_rs&quot;.</p>
<p>See also &quot;search_related_rs&quot;.</p> <h3>search_related_rs</h3>
<p>This method works exactly the same as search_related, except that it guarantees a resultset, even in list context.</p> <h3>cursor</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $cursor</dt> 

</dl>
<p>Returns a storage-driven cursor to the given resultset. See DBIx::Class::Cursor for more information.</p> <h3>single</h3>
<dl> 
<dt>Arguments: $cond?</dt> 
 
<dt>Return Value: $result | undef</dt> 

</dl>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;single({ year =&gt; 2001 });
</pre>
<p>Inflates the first result without creating a cursor if the resultset has any records in it; if not returns &quot;undef&quot;. Used by &quot;find&quot; as a lean version of &quot;search&quot;.</p>
<p>While this method can take an optional search condition (just like &quot;search&quot;) being a fast-code-path it does not recognize search attributes. If you need to add extra joins or similar, call &quot;search&quot; and then chain-call &quot;single&quot; on the DBIx::Class::ResultSet returned.</p>
<dl> 
<dt><b>Note</b></dt> 
<dd>As of 0.08100, this method enforces the assumption that the preceding query returns only one row. If more than one row is returned, you will receive a warning:  <pre>  Query returned more than one row
    </pre> <p>In this case, you should be using &quot;next&quot; or &quot;find&quot; instead, or if you really know what you are doing, use the &quot;rows&quot; attribute to explicitly limit the size of the resultset.</p> <p>This method will also throw an exception if it is called on a resultset prefetching has_many, as such a prefetch implies fetching multiple rows from the database in order to assemble the resulting object.</p> </dd>
</dl> <h3>get_column</h3>
<dl> 
<dt>Arguments: $cond?</dt> 
 
<dt>Return Value: $resultsetcolumn</dt> 

</dl>

<pre>  my $max_length = $rs-&gt;get_column('length')-&gt;max;
</pre>
<p>Returns a DBIx::Class::ResultSetColumn instance for a column of the ResultSet.</p> <h3>search_like</h3>
<dl> 
<dt>Arguments: $cond, \%attrs?</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>

<pre>  # WHERE title LIKE '%blue%'
  $cd_rs = $rs-&gt;search_like({ title =&gt; '%blue%'});
</pre>
<p>Performs a search, but uses &quot;LIKE&quot; instead of &quot;=&quot; as the condition. Note that this is simply a convenience method retained for ex Class::DBI users. You most likely want to use &quot;search&quot; with specific operators.</p>
<p>For more information, see DBIx::Class::Manual::Cookbook.</p>
<p>This method is deprecated and will be removed in 0.09. Use <b>search()</b> instead. An example conversion is:</p>

<pre>  -&gt;search_like({ foo =&gt; 'bar' });
  # Becomes
  -&gt;search({ foo =&gt; { like =&gt; 'bar' } });
</pre> <h3>slice</h3>
<dl> 
<dt>Arguments: $first, $last</dt> 
 
<dt>Return Value: $resultset (scalar context) | @result_objs (list context)</dt> 

</dl>
<p>Returns a resultset or object list representing a subset of elements from the resultset slice is called on. Indexes are from 0, i.e., to get the first three records, call:</p>

<pre>  my ($one, $two, $three) = $rs-&gt;slice(0, 2);
</pre> <h3>next</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $result | undef</dt> 

</dl>
<p>Returns the next element in the resultset (&quot;undef&quot; is there is none).</p>
<p>Can be used to efficiently iterate over records in the resultset:</p>

<pre>  my $rs = $schema-&gt;resultset('CD')-&gt;search;
  while (my $cd = $rs-&gt;next) {
    print $cd-&gt;title;
  }
</pre>
<p>Note that you need to store the resultset object, and call &quot;next&quot; on it. Calling &quot;resultset('Table')-&gt;next&quot; repeatedly will always return the first record from the resultset.</p> <h3>result_source</h3>
<dl> 
<dt>Arguments: $result_source?</dt> 
 
<dt>Return Value: $result_source</dt> 

</dl>
<p>An accessor for the primary ResultSource object from which this ResultSet is derived.</p> <h3>result_class</h3>
<dl> 
<dt>Arguments: $result_class?</dt> 
 
<dt>Return Value: $result_class</dt> 

</dl>
<p>An accessor for the class to use when creating result objects. Defaults to &quot;result_source-&gt;result_class&quot; - which in most cases is the name of the &quot;table&quot; class.</p>
<p>Note that changing the result_class will also remove any components that were originally loaded in the source class via load_components. Any overloaded methods in the original source class will not run.</p> <h3>count</h3>
<dl> 
<dt>Arguments: $cond, \%attrs?</dt> 
 
<dt>Return Value: $count</dt> 

</dl>
<p>Performs an SQL &quot;COUNT&quot; with the same query as the resultset was built with to find the number of elements. Passing arguments is equivalent to &quot;$rs-&gt;search ($cond, \%attrs)-&gt;count&quot;</p> <h3>count_rs</h3>
<dl> 
<dt>Arguments: $cond, \%attrs?</dt> 
 
<dt>Return Value: $count_rs</dt> 

</dl>
<p>Same as &quot;count&quot; but returns a DBIx::Class::ResultSetColumn object. This can be very handy for subqueries:</p>

<pre>  -&gt;search( { amount =&gt; $some_rs-&gt;count_rs-&gt;as_query } )
</pre>
<p>As with regular resultsets the SQL query will be executed only after the resultset is accessed via &quot;next&quot; or &quot;all&quot;. That would return the same single value obtainable via &quot;count&quot;.</p> <h3>count_literal</h3>
<p><b>CAVEAT</b>: &quot;count_literal&quot; is provided for Class::DBI compatibility and should only be used in that context. See &quot;search_literal&quot; for further info.</p>
<dl> 
<dt>Arguments: $sql_fragment, @standalone_bind_values</dt> 
 
<dt>Return Value: $count</dt> 

</dl>
<p>Counts the results in a literal query. Equivalent to calling &quot;search_literal&quot; with the passed arguments, then &quot;count&quot;.</p> <h3>all</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: @result_objs</dt> 

</dl>
<p>Returns all elements in the resultset.</p> <h3>reset</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $self</dt> 

</dl>
<p>Resets the resultset's cursor, so you can iterate through the elements again. Implicitly resets the storage cursor, so a subsequent &quot;next&quot; will trigger another query.</p> <h3>first</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $result | undef</dt> 

</dl>
<p>Resets the resultset (causing a fresh query to storage) and returns an object for the first result (or &quot;undef&quot; if the resultset is empty).</p> <h3>update</h3>
<dl> 
<dt>Arguments: \%values</dt> 
 
<dt>Return Value: $underlying_storage_rv</dt> 

</dl>
<p>Sets the specified columns in the resultset to the supplied values in a single query. Note that this will not run any accessor/set_column/update triggers, nor will it update any result object instances derived from this resultset (this includes the contents of the resultset cache if any). See &quot;update_all&quot; if you need to execute any on-update triggers or cascades defined either by you or a result component.</p>
<p>The return value is a pass through of what the underlying storage backend returned, and may vary. See &quot;execute&quot; in DBI for the most common case.</p>
<p><i>CAVEAT</i></p>
<p>Note that &quot;update&quot; does not process/deflate any of the values passed in. This is unlike the corresponding &quot;update&quot; in DBIx::Class::Row. The user must ensure manually that any value passed to this method will stringify to something the RDBMS knows how to deal with. A notable example is the handling of DateTime objects, for more info see: &quot;Formatting DateTime objects in queries&quot; in DBIx::Class::Manual::Cookbook.</p> <h3>update_all</h3>
<dl> 
<dt>Arguments: \%values</dt> 
 
<dt>Return Value: 1</dt> 

</dl>
<p>Fetches all objects and updates them one at a time via &quot;update&quot; in DBIx::Class::Row. Note that &quot;update_all&quot; will run DBIC defined triggers, while &quot;update&quot; will not.</p> <h3>delete</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $underlying_storage_rv</dt> 

</dl>
<p>Deletes the rows matching this resultset in a single query. Note that this will not run any delete triggers, nor will it alter the in_storage status of any result object instances derived from this resultset (this includes the contents of the resultset cache if any). See &quot;delete_all&quot; if you need to execute any on-delete triggers or cascades defined either by you or a result component.</p>
<p>The return value is a pass through of what the underlying storage backend returned, and may vary. See &quot;execute&quot; in DBI for the most common case.</p> <h3>delete_all</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: 1</dt> 

</dl>
<p>Fetches all objects and deletes them one at a time via &quot;delete&quot; in DBIx::Class::Row. Note that &quot;delete_all&quot; will run DBIC defined triggers, while &quot;delete&quot; will not.</p> <h3>populate</h3>
<dl> 
<dt>Arguments: [ \@column_list, \@row_values+ ] | [ \%col_data+ ]</dt> 
 
<dt>Return Value: \@result_objects (scalar context) | @result_objects (list context)</dt> 

</dl>
<p>Accepts either an arrayref of hashrefs or alternatively an arrayref of arrayrefs.</p>
<dl> 
<dt>NOTE</dt> 
<dd>The context of this method call has an important effect on what is submitted to storage. In void context data is fed directly to fastpath insertion routines provided by the underlying storage (most often &quot;execute_for_fetch&quot; in DBI), bypassing the new and insert calls on the Result class, including any augmentation of these methods provided by components. For example if you are using something like DBIx::Class::UUIDColumns to create primary keys for you, you will find that your PKs are empty. In this case you will have to explicitly force scalar or list context in order to create those values.</dd>
</dl>
<p>In non-void (scalar or list) context, this method is simply a wrapper for &quot;create&quot;. Depending on list or scalar context either a list of Result objects or an arrayref containing these objects is returned.</p>
<p>When supplying data in &quot;arrayref of arrayrefs&quot; invocation style, the first element should be a list of column names and each subsequent element should be a data value in the earlier specified column order. For example:</p>

<pre>  $schema-&gt;resultset(&quot;Artist&quot;)-&gt;populate([
    [ qw( artistid name ) ],
    [ 100, 'A Formally Unknown Singer' ],
    [ 101, 'A singer that jumped the shark two albums ago' ],
    [ 102, 'An actually cool singer' ],
  ]);
</pre>
<p>For the arrayref of hashrefs style each hashref should be a structure suitable for passing to &quot;create&quot;. Multi-create is also permitted with this syntax.</p>

<pre>  $schema-&gt;resultset(&quot;Artist&quot;)-&gt;populate([
     { artistid =&gt; 4, name =&gt; 'Manufactured Crap', cds =&gt; [
        { title =&gt; 'My First CD', year =&gt; 2006 },
        { title =&gt; 'Yet More Tweeny-Pop crap', year =&gt; 2007 },
      ],
     },
     { artistid =&gt; 5, name =&gt; 'Angsty-Whiny Girl', cds =&gt; [
        { title =&gt; 'My parents sold me to a record company', year =&gt; 2005 },
        { title =&gt; 'Why Am I So Ugly?', year =&gt; 2006 },
        { title =&gt; 'I Got Surgery and am now Popular', year =&gt; 2007 }
      ],
     },
  ]);
</pre>
<p>If you attempt a void-context multi-create as in the example above (each Artist also has the related list of CDs), and <b>do not</b> supply the necessary autoinc foreign key information, this method will proxy to the less efficient &quot;create&quot;, and then throw the Result objects away. In this case there are obviously no benefits to using this method over &quot;create&quot;.</p> <h3>pager</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $pager</dt> 

</dl>
<p>Returns a DBIx::Class::ResultSet::Pager object tied to the current resultset. Requires the &quot;page&quot; attribute to have been previously set on the resultset object, usually via a call to &quot;page&quot;.</p>
<p>To get the full count of entries for a paged resultset, call total_entries on the pager object.</p> <h3>page</h3>
<dl> 
<dt>Arguments: $page_number</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>Returns a resultset for the $page_number page of the resultset on which page is called, where each page contains a number of rows equal to the 'rows' attribute set on the resultset (10 by default).</p> <h3>new_result</h3>
<dl> 
<dt>Arguments: \%col_data</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Creates a new result object in the resultset's result class and returns it. The row is not inserted into the database at this point, call &quot;insert&quot; in DBIx::Class::Row to do that. Calling &quot;in_storage&quot; in DBIx::Class::Row will tell you whether the result object has been inserted or not.</p>
<p>Passes the hashref of input on to &quot;new&quot; in DBIx::Class::Row.</p> <h3>as_query</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \[ $sql, @bind_values ]</dt> 

</dl>
<p>Returns the SQL query and bind vars associated with the invocant.</p>
<p>This is generally used as the RHS for a subquery.</p> <h3>find_or_new</h3>
<dl> 
<dt>Arguments: \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  my $artist = $schema-&gt;resultset('Artist')-&gt;find_or_new(
    { artist =&gt; 'fred' }, { key =&gt; 'artists' });
  $cd-&gt;cd_to_producer-&gt;find_or_new({ producer =&gt; $producer },
                                   { key =&gt; 'primary' });
</pre>
<p>Find an existing record from this resultset using &quot;find&quot;. if none exists, instantiate a new result object and return it. The object will not be saved into your storage until you call &quot;insert&quot; in DBIx::Class::Row on it.</p>
<p>You most likely want this method when looking for existing rows using a unique constraint that is not the primary key, or looking for related rows.</p>
<p>If you want objects to be saved immediately, use &quot;find_or_create&quot; instead.</p>
<p><b>Note</b>: Make sure to read the documentation of &quot;find&quot; and understand the significance of the &quot;key&quot; attribute, as its lack may skew your search, and subsequently result in spurious new objects.</p>
<p><b>Note</b>: Take care when using &quot;find_or_new&quot; with a table having columns with default values that you intend to be automatically supplied by the database (e.g. an auto_increment primary key column). In normal usage, the value of such columns should NOT be included at all in the call to &quot;find_or_new&quot;, even when set to &quot;undef&quot;.</p> <h3>create</h3>
<dl> 
<dt>Arguments: \%col_data</dt> 
 
<dt>Return Value: $result</dt> 

</dl>
<p>Attempt to create a single new row or a row with multiple related rows in the table represented by the resultset (and related tables). This will not check for duplicate rows before inserting, use &quot;find_or_create&quot; to do that.</p>
<p>To create one row for this resultset, pass a hashref of key/value pairs representing the columns of the table and the values you wish to store. If the appropriate relationships are set up, foreign key fields can also be passed an object representing the foreign row, and the value will be set to its primary key.</p>
<p>To create related objects, pass a hashref of related-object column values <b>keyed on the relationship name</b>. If the relationship is of type &quot;multi&quot; (&quot;has_many&quot; in DBIx::Class::Relationship) - pass an arrayref of hashrefs. The process will correctly identify columns holding foreign keys, and will transparently populate them from the keys of the corresponding relation. This can be applied recursively, and will work correctly for a structure with an arbitrary depth and width, as long as the relationships actually exists and the correct column data has been supplied.</p>
<p>Instead of hashrefs of plain related data (key/value pairs), you may also pass new or inserted objects. New objects (not inserted yet, see &quot;new_result&quot;), will be inserted into their appropriate tables.</p>
<p>Effectively a shortcut for &quot;-&gt;new_result(\%col_data)-&gt;insert&quot;.</p>
<p>Example of creating a new row.</p>

<pre>  $person_rs-&gt;create({
    name=&gt;&quot;Some Person&quot;,
    email=&gt;&quot;somebody@someplace.com&quot;
  });
</pre>
<p>Example of creating a new row and also creating rows in a related &quot;has_many&quot; or &quot;has_one&quot; resultset. Note Arrayref.</p>

<pre>  $artist_rs-&gt;create(
     { artistid =&gt; 4, name =&gt; 'Manufactured Crap', cds =&gt; [
        { title =&gt; 'My First CD', year =&gt; 2006 },
        { title =&gt; 'Yet More Tweeny-Pop crap', year =&gt; 2007 },
      ],
     },
  );
</pre>
<p>Example of creating a new row and also creating a row in a related &quot;belongs_to&quot; resultset. Note Hashref.</p>

<pre>  $cd_rs-&gt;create({
    title=&gt;&quot;Music for Silly Walks&quot;,
    year=&gt;2000,
    artist =&gt; {
      name=&gt;&quot;Silly Musician&quot;,
    }
  });
</pre>
<dl> 
<dt>WARNING</dt> 
<dd>When subclassing ResultSet never attempt to override this method. Since it is a simple shortcut for &quot;$self-&gt;new_result($attrs)-&gt;insert&quot;, a lot of the internals simply never call it, so your override will be bypassed more often than not. Override either &quot;new&quot; in DBIx::Class::Row or &quot;insert&quot; in DBIx::Class::Row depending on how early in the &quot;create&quot; process you need to intervene. See also warning pertaining to &quot;new&quot;.</dd>
</dl> <h3>find_or_create</h3>
<dl> 
<dt>Arguments: \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  $cd-&gt;cd_to_producer-&gt;find_or_create({ producer =&gt; $producer },
                                      { key =&gt; 'primary' });
</pre>
<p>Tries to find a record based on its primary key or unique constraints; if none is found, creates one and returns that instead.</p>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;find_or_create({
    cdid   =&gt; 5,
    artist =&gt; 'Massive Attack',
    title  =&gt; 'Mezzanine',
    year   =&gt; 2005,
  });
</pre>
<p>Also takes an optional &quot;key&quot; attribute, to search by a specific key or unique constraint. For example:</p>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;find_or_create(
    {
      artist =&gt; 'Massive Attack',
      title  =&gt; 'Mezzanine',
    },
    { key =&gt; 'cd_artist_title' }
  );
</pre>
<p><b>Note</b>: Make sure to read the documentation of &quot;find&quot; and understand the significance of the &quot;key&quot; attribute, as its lack may skew your search, and subsequently result in spurious row creation.</p>
<p><b>Note</b>: Because <b>find_or_create()</b> reads from the database and then possibly inserts based on the result, this method is subject to a race condition. Another process could create a record in the table after the find has completed and before the create has started. To avoid this problem, use <b>find_or_create()</b> inside a transaction.</p>
<p><b>Note</b>: Take care when using &quot;find_or_create&quot; with a table having columns with default values that you intend to be automatically supplied by the database (e.g. an auto_increment primary key column). In normal usage, the value of such columns should NOT be included at all in the call to &quot;find_or_create&quot;, even when set to &quot;undef&quot;.</p>
<p>See also &quot;find&quot; and &quot;update_or_create&quot;. For information on how to declare unique constraints, see &quot;add_unique_constraint&quot; in DBIx::Class::ResultSource.</p>
<p>If you need to know if an existing row was found or a new one created use &quot;find_or_new&quot; and &quot;in_storage&quot; in DBIx::Class::Row instead. Don't forget to call &quot;insert&quot; in DBIx::Class::Row to save the newly created row to the database!</p>

<pre>  my $cd = $schema-&gt;resultset('CD')-&gt;find_or_new({
    cdid   =&gt; 5,
    artist =&gt; 'Massive Attack',
    title  =&gt; 'Mezzanine',
    year   =&gt; 2005,
  });
  if( !$cd-&gt;in_storage ) {
      # do some stuff
      $cd-&gt;insert;
  }
</pre> <h3>update_or_create</h3>
<dl> 
<dt>Arguments: \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  $resultset-&gt;update_or_create({ col =&gt; $val, ... });
</pre>
<p>Like &quot;find_or_create&quot;, but if a row is found it is immediately updated via &quot;$found_row-&gt;update (\%col_data)&quot;.</p>
<p>Takes an optional &quot;key&quot; attribute to search on a specific unique constraint. For example:</p>

<pre>  # In your application
  my $cd = $schema-&gt;resultset('CD')-&gt;update_or_create(
    {
      artist =&gt; 'Massive Attack',
      title  =&gt; 'Mezzanine',
      year   =&gt; 1998,
    },
    { key =&gt; 'cd_artist_title' }
  );
  $cd-&gt;cd_to_producer-&gt;update_or_create({
    producer =&gt; $producer,
    name =&gt; 'harry',
  }, {
    key =&gt; 'primary',
  });
</pre>
<p><b>Note</b>: Make sure to read the documentation of &quot;find&quot; and understand the significance of the &quot;key&quot; attribute, as its lack may skew your search, and subsequently result in spurious row creation.</p>
<p><b>Note</b>: Take care when using &quot;update_or_create&quot; with a table having columns with default values that you intend to be automatically supplied by the database (e.g. an auto_increment primary key column). In normal usage, the value of such columns should NOT be included at all in the call to &quot;update_or_create&quot;, even when set to &quot;undef&quot;.</p>
<p>See also &quot;find&quot; and &quot;find_or_create&quot;. For information on how to declare unique constraints, see &quot;add_unique_constraint&quot; in DBIx::Class::ResultSource.</p>
<p>If you need to know if an existing row was updated or a new one created use &quot;update_or_new&quot; and &quot;in_storage&quot; in DBIx::Class::Row instead. Don't forget to call &quot;insert&quot; in DBIx::Class::Row to save the newly created row to the database!</p> <h3>update_or_new</h3>
<dl> 
<dt>Arguments: \%col_data, { key =&gt; $unique_constraint, %attrs }?</dt> 
 
<dt>Return Value: $result</dt> 

</dl>

<pre>  $resultset-&gt;update_or_new({ col =&gt; $val, ... });
</pre>
<p>Like &quot;find_or_new&quot; but if a row is found it is immediately updated via &quot;$found_row-&gt;update (\%col_data)&quot;.</p>
<p>For example:</p>

<pre>  # In your application
  my $cd = $schema-&gt;resultset('CD')-&gt;update_or_new(
    {
      artist =&gt; 'Massive Attack',
      title  =&gt; 'Mezzanine',
      year   =&gt; 1998,
    },
    { key =&gt; 'cd_artist_title' }
  );
  if ($cd-&gt;in_storage) {
      # the cd was updated
  }
  else {
      # the cd is not yet in the database, let's insert it
      $cd-&gt;insert;
  }
</pre>
<p><b>Note</b>: Make sure to read the documentation of &quot;find&quot; and understand the significance of the &quot;key&quot; attribute, as its lack may skew your search, and subsequently result in spurious new objects.</p>
<p><b>Note</b>: Take care when using &quot;update_or_new&quot; with a table having columns with default values that you intend to be automatically supplied by the database (e.g. an auto_increment primary key column). In normal usage, the value of such columns should NOT be included at all in the call to &quot;update_or_new&quot;, even when set to &quot;undef&quot;.</p>
<p>See also &quot;find&quot;, &quot;find_or_create&quot; and &quot;find_or_new&quot;.</p> <h3>get_cache</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: \@result_objs | undef</dt> 

</dl>
<p>Gets the contents of the cache for the resultset, if the cache is set.</p>
<p>The cache is populated either by using the &quot;prefetch&quot; attribute to &quot;search&quot; or by calling &quot;set_cache&quot;.</p> <h3>set_cache</h3>
<dl> 
<dt>Arguments: \@result_objs</dt> 
 
<dt>Return Value: \@result_objs</dt> 

</dl>
<p>Sets the contents of the cache for the resultset. Expects an arrayref of objects of the same class as those produced by the resultset. Note that if the cache is set, the resultset will return the cached objects rather than re-querying the database even if the cache attr is not set.</p>
<p>The contents of the cache can also be populated by using the &quot;prefetch&quot; attribute to &quot;search&quot;.</p> <h3>clear_cache</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: undef</dt> 

</dl>
<p>Clears the cache for the resultset.</p> <h3>is_paged</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: true, if the resultset has been paginated</dt> 

</dl> <h3>is_ordered</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: true, if the resultset has been ordered with &quot;order_by&quot;.</dt> 

</dl> <h3>related_resultset</h3>
<dl> 
<dt>Arguments: $rel_name</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>Returns a related resultset for the supplied relationship name.</p>

<pre>  $artist_rs = $schema-&gt;resultset('CD')-&gt;related_resultset('Artist');
</pre> <h3>current_source_alias</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $source_alias</dt> 

</dl>
<p>Returns the current table alias for the result source this resultset is built on, that will be used in the SQL query. Usually it is &quot;me&quot;.</p>
<p>Currently the source alias that refers to the result set returned by a &quot;search&quot;/&quot;find&quot; family method depends on how you got to the resultset: it's &quot;me&quot; by default, but eg. &quot;search_related&quot; aliases it to the related result source name (and keeps &quot;me&quot; referring to the original result set). The long term goal is to make DBIx::Class always alias the current resultset as &quot;me&quot; (and make this method unnecessary).</p>
<p>Thus it's currently necessary to use this method in predefined queries (see &quot;Predefined searches&quot; in DBIx::Class::Manual::Cookbook) when referring to the source alias of the current result set:</p>

<pre>  # in a result set class
  sub modified_by {
    my ($self, $user) = @_;
    my $me = $self-&gt;current_source_alias;
    return $self-&gt;search({
      &quot;$me.modified&quot; =&gt; $user-&gt;id,
    });
  }
</pre>
<p>The alias of newly created resultsets can be altered by the alias attribute.</p> <h3>as_subselect_rs</h3>
<dl> 
<dt>Arguments: none</dt> 
 
<dt>Return Value: $resultset</dt> 

</dl>
<p>Act as a barrier to SQL symbols. The resultset provided will be made into a &quot;virtual view&quot; by including it as a subquery within the from clause. From this point on, any joined tables are inaccessible to -&gt;search on the resultset (as if it were simply where-filtered without joins). For example:</p>

<pre> my $rs = $schema-&gt;resultset('Bar')-&gt;search({'x.name' =&gt; 'abc'},{ join =&gt; 'x' });
 # 'x' now pollutes the query namespace
 # So the following works as expected
 my $ok_rs = $rs-&gt;search({'x.other' =&gt; 1});
 # But this doesn't: instead of finding a 'Bar' related to two x rows (abc and
 # def) we look for one row with contradictory terms and join in another table
 # (aliased 'x_2') which we never use
 my $broken_rs = $rs-&gt;search({'x.name' =&gt; 'def'});
 my $rs2 = $rs-&gt;as_subselect_rs;
 # doesn't work - 'x' is no longer accessible in $rs2, having been sealed away
 my $not_joined_rs = $rs2-&gt;search({'x.other' =&gt; 1});
 # works as expected: finds a 'table' row related to two x rows (abc and def)
 my $correctly_joined_rs = $rs2-&gt;search({'x.name' =&gt; 'def'});
</pre>
<p>Another example of when one might use this would be to select a subset of columns in a group by clause:</p>

<pre> my $rs = $schema-&gt;resultset('Bar')-&gt;search(undef, {
   group_by =&gt; [qw{ id foo_id baz_id }],
 })-&gt;as_subselect_rs-&gt;search(undef, {
   columns =&gt; [qw{ id foo_id }]
 });
</pre>
<p>In the above example normally columns would have to be equal to the group by, but because we isolated the group by into a subselect the above works.</p> <h3>throw_exception</h3>
<p>See &quot;throw_exception&quot; in DBIx::Class::Schema for details.</p> <h2>ATTRIBUTES</h2>
<p>Attributes are used to refine a ResultSet in various ways when searching for data. They can be passed to any method which takes an &quot;\%attrs&quot; argument. See &quot;search&quot;, &quot;search_rs&quot;, &quot;find&quot;, &quot;count&quot;.</p>
<p>Default attributes can be set on the result class using &quot;resultset_attributes&quot; in DBIx::Class::ResultSource. (Please read the CAVEATS on that feature before using it!)</p>
<p>These are in no particular order:</p> <h3>order_by</h3>
<dl> 
<dt>Value: ( $order_by | \@order_by | \%order_by )</dt> 

</dl>
<p>Which column(s) to order the results by.</p>
<p>[The full list of suitable values is documented in &quot;ORDER BY CLAUSES&quot; in SQL::Abstract::Classic; the following is a summary of common options.]</p>
<p>If a single column name, or an arrayref of names is supplied, the argument is passed through directly to SQL. The hashref syntax allows for connection-agnostic specification of ordering direction:</p>

<pre> For descending order:
  order_by =&gt; { -desc =&gt; [qw/col1 col2 col3/] }
 For explicit ascending order:
  order_by =&gt; { -asc =&gt; 'col' }
</pre>
<p>The old scalarref syntax (i.e. order_by =&gt; \'year DESC') is still supported, although you are strongly encouraged to use the hashref syntax as outlined above.</p> <h3>columns</h3>
<dl> 
<dt>Value: \@columns | \%columns | $column</dt> 

</dl>
<p>Shortcut to request a particular set of columns to be retrieved. Each column spec may be a string (a table column name), or a hash (in which case the key is the &quot;as&quot; value, and the value is used as the &quot;select&quot; expression). Adds the &quot;current_source_alias&quot; onto the start of any column without a &quot;.&quot; in it and sets &quot;select&quot; from that, then auto-populates &quot;as&quot; from &quot;select&quot; as normal. (You may also use the &quot;cols&quot; attribute, as in earlier versions of DBIC, but this is deprecated)</p>
<p>Essentially &quot;columns&quot; does the same as &quot;select&quot; and &quot;as&quot;.</p>

<pre>    columns =&gt; [ 'some_column', { dbic_slot =&gt; 'another_column' } ]
</pre>
<p>is the same as</p>

<pre>    select =&gt; [qw(some_column another_column)],
    as     =&gt; [qw(some_column dbic_slot)]
</pre>
<p>If you want to individually retrieve related columns (in essence perform manual &quot;prefetch&quot;) you have to make sure to specify the correct inflation slot chain such that it matches existing relationships:</p>

<pre>    my $rs = $schema-&gt;resultset('Artist')-&gt;search({}, {
        # required to tell DBIC to collapse has_many relationships
        collapse =&gt; 1,
        join     =&gt; { cds =&gt; 'tracks' },
        '+columns'  =&gt; {
          'cds.cdid'         =&gt; 'cds.cdid',
          'cds.tracks.title' =&gt; 'tracks.title',
        },
    });
</pre>
<p>Like elsewhere, literal SQL or literal values can be included by using a scalar reference or a literal bind value, and these values will be available in the result with &quot;get_column&quot; (see also SQL::Abstract::Classic/Literal SQL and value type operators&gt;):</p>

<pre>    # equivalent SQL: SELECT 1, 'a string', IF(my_column,?,?) ...
    # bind values: $true_value, $false_value
    columns =&gt; [
        {
            foo =&gt; \1,
            bar =&gt; \q{'a string'},
            baz =&gt; \[ 'IF(my_column,?,?)', $true_value, $false_value ],
        }
    ]
</pre> <h3>+columns</h3>
<p><b>NOTE:</b> You <b>MUST</b> explicitly quote '+columns' when using this attribute. Not doing so causes Perl to incorrectly interpret &quot;+columns&quot; as a bareword with a unary plus operator before it, which is the same as simply &quot;columns&quot;.</p>
<dl> 
<dt>Value: \@extra_columns</dt> 

</dl>
<p>Indicates additional columns to be selected from storage. Works the same as &quot;columns&quot; but adds columns to the current selection. (You may also use the &quot;include_columns&quot; attribute, as in earlier versions of DBIC, but this is deprecated)</p>

<pre>  $schema-&gt;resultset('CD')-&gt;search(undef, {
    '+columns' =&gt; ['artist.name'],
    join =&gt; ['artist']
  });
</pre>
<p>would return all CDs and include a 'name' column to the information passed to object inflation. Note that the 'artist' is the name of the column (or relationship) accessor, and 'name' is the name of the column accessor in the related table.</p> <h3>select</h3>
<dl> 
<dt>Value: \@select_columns</dt> 

</dl>
<p>Indicates which columns should be selected from the storage. You can use column names, or in the case of RDBMS back ends, function or stored procedure names:</p>

<pre>  $rs = $schema-&gt;resultset('Employee')-&gt;search(undef, {
    select =&gt; [
      'name',
      { count =&gt; 'employeeid' },
      { max =&gt; { length =&gt; 'name' }, -as =&gt; 'longest_name' }
    ]
  });
  # Equivalent SQL
  SELECT name, COUNT( employeeid ), MAX( LENGTH( name ) ) AS longest_name FROM employee
</pre>
<p><b>NOTE:</b> You will almost always need a corresponding &quot;as&quot; attribute when you use &quot;select&quot;, to instruct DBIx::Class how to store the result of the column.</p>
<p>Also note that the &quot;as&quot; attribute has <b>nothing to do</b> with the SQL-side &quot;AS&quot; identifier aliasing. You <b>can</b> alias a function (so you can use it e.g. in an &quot;ORDER BY&quot; clause), however this is done via the &quot;-as&quot; <b>select</b> <b>function attribute</b> supplied as shown in the example above.</p> <h3>+select</h3>
<p><b>NOTE:</b> You <b>MUST</b> explicitly quote '+select' when using this attribute. Not doing so causes Perl to incorrectly interpret &quot;+select&quot; as a bareword with a unary plus operator before it, which is the same as simply &quot;select&quot;.</p>
<dl> 
<dt>Value: \@extra_select_columns</dt> 

</dl>
<p>Indicates additional columns to be selected from storage. Works the same as &quot;select&quot; but adds columns to the current selection, instead of specifying a new explicit list.</p> <h3>as</h3>
<dl> 
<dt>Value: \@inflation_names</dt> 

</dl>
<p>Indicates DBIC-side names for object inflation. That is &quot;as&quot; indicates the slot name in which the column value will be stored within the Row object. The value will then be accessible via this identifier by the &quot;get_column&quot; method (or via the object accessor <b>if one</b> <b>with the same name already exists</b>) as shown below.</p>
<p>The &quot;as&quot; attribute has <b>nothing to do</b> with the SQL-side identifier aliasing &quot;AS&quot;. See &quot;select&quot; for details.</p>

<pre>  $rs = $schema-&gt;resultset('Employee')-&gt;search(undef, {
    select =&gt; [
      'name',
      { count =&gt; 'employeeid' },
      { max =&gt; { length =&gt; 'name' }, -as =&gt; 'longest_name' }
    ],
    as =&gt; [qw/
      name
      employee_count
      max_name_length
    /],
  });
</pre>
<p>If the object against which the search is performed already has an accessor matching a column name specified in &quot;as&quot;, the value can be retrieved using the accessor as normal:</p>

<pre>  my $name = $employee-&gt;name();
</pre>
<p>If on the other hand an accessor does not exist in the object, you need to use &quot;get_column&quot; instead:</p>

<pre>  my $employee_count = $employee-&gt;get_column('employee_count');
</pre>
<p>You can create your own accessors if required - see DBIx::Class::Manual::Cookbook for details.</p> <h3>+as</h3>
<p><b>NOTE:</b> You <b>MUST</b> explicitly quote '+as' when using this attribute. Not doing so causes Perl to incorrectly interpret &quot;+as&quot; as a bareword with a unary plus operator before it, which is the same as simply &quot;as&quot;.</p>
<dl> 
<dt>Value: \@extra_inflation_names</dt> 

</dl>
<p>Indicates additional inflation names for selectors added via &quot;+select&quot;. See &quot;as&quot;.</p> <h3>join</h3>
<dl> 
<dt>Value: ($rel_name | \@rel_names | \%rel_names)</dt> 

</dl>
<p>Contains a list of relationships that should be joined for this query. For example:</p>

<pre>  # Get CDs by Nine Inch Nails
  my $rs = $schema-&gt;resultset('CD')-&gt;search(
    { 'artist.name' =&gt; 'Nine Inch Nails' },
    { join =&gt; 'artist' }
  );
</pre>
<p>Can also contain a hash reference to refer to the other relation's relations. For example:</p>

<pre>  package MyApp::Schema::Track;
  use base qw/DBIx::Class/;
  __PACKAGE__-&gt;table('track');
  __PACKAGE__-&gt;add_columns(qw/trackid cd position title/);
  __PACKAGE__-&gt;set_primary_key('trackid');
  __PACKAGE__-&gt;belongs_to(cd =&gt; 'MyApp::Schema::CD');
  1;
  # In your application
  my $rs = $schema-&gt;resultset('Artist')-&gt;search(
    { 'track.title' =&gt; 'Teardrop' },
    {
      join     =&gt; { cd =&gt; 'track' },
      order_by =&gt; 'artist.name',
    }
  );
</pre>
<p>You need to use the relationship (not the table) name in conditions, because they are aliased as such. The current table is aliased as &quot;me&quot;, so you need to use me.column_name in order to avoid ambiguity. For example:</p>

<pre>  # Get CDs from 1984 with a 'Foo' track
  my $rs = $schema-&gt;resultset('CD')-&gt;search(
    {
      'me.year' =&gt; 1984,
      'tracks.name' =&gt; 'Foo'
    },
    { join =&gt; 'tracks' }
  );
</pre>
<p>If the same join is supplied twice, it will be aliased to &lt;rel&gt;_2 (and similarly for a third time). For e.g.</p>

<pre>  my $rs = $schema-&gt;resultset('Artist')-&gt;search({
    'cds.title'   =&gt; 'Down to Earth',
    'cds_2.title' =&gt; 'Popular',
  }, {
    join =&gt; [ qw/cds cds/ ],
  });
</pre>
<p>will return a set of all artists that have both a cd with title 'Down to Earth' and a cd with title 'Popular'.</p>
<p>If you want to fetch related objects from other tables as well, see &quot;prefetch&quot; below.</p>

<pre> NOTE: An internal join-chain pruner will discard certain joins while
 constructing the actual SQL query, as long as the joins in question do not
 affect the retrieved result. This for example includes 1:1 left joins
 that are not part of the restriction specification (WHERE/HAVING) nor are
 a part of the query selection.
</pre>
<p>For more help on using joins with search, see DBIx::Class::Manual::Joining.</p> <h3>collapse</h3>
<dl> 
<dt>Value: (0 | 1)</dt> 

</dl>
<p>When set to a true value, indicates that any rows fetched from joined has_many relationships are to be aggregated into the corresponding &quot;parent&quot; object. For example, the resultset:</p>

<pre>  my $rs = $schema-&gt;resultset('CD')-&gt;search({}, {
    '+columns' =&gt; [ qw/ tracks.title tracks.position / ],
    join =&gt; 'tracks',
    collapse =&gt; 1,
  });
</pre>
<p>While executing the following query:</p>

<pre>  SELECT me.*, tracks.title, tracks.position
    FROM cd me
    LEFT JOIN track tracks
      ON tracks.cdid = me.cdid
</pre>
<p>Will return only as many objects as there are rows in the CD source, even though the result of the query may span many rows. Each of these CD objects will in turn have multiple &quot;Track&quot; objects hidden behind the has_many generated accessor &quot;tracks&quot;. Without &quot;collapse =&gt; 1&quot;, the return values of this resultset would be as many CD objects as there are tracks (a &quot;Cartesian product&quot;), with each CD object containing exactly one of all fetched Track data.</p>
<p>When a collapse is requested on a non-ordered resultset, an order by some unique part of the main source (the left-most table) is inserted automatically. This is done so that the resultset is allowed to be &quot;lazy&quot; - calling $rs-&gt;next will fetch only as many rows as it needs to build the next object with all of its related data.</p>
<p>If an &quot;order_by&quot; is already declared, and orders the resultset in a way that makes collapsing as described above impossible (e.g. &quot;ORDER BY has_many_rel.column&quot; or &quot;ORDER BY RANDOM()&quot;), DBIC will automatically switch to &quot;eager&quot; mode and slurp the entire resultset before constructing the first object returned by &quot;next&quot;.</p>
<p>Setting this attribute on a resultset that does not join any has_many relations is a no-op.</p>
<p>For a more in-depth discussion, see &quot;PREFETCHING&quot;.</p> <h3>prefetch</h3>
<dl> 
<dt>Value: ($rel_name | \@rel_names | \%rel_names)</dt> 

</dl>
<p>This attribute is a shorthand for specifying a &quot;join&quot; spec, adding all columns from the joined related sources as &quot;+columns&quot; and setting &quot;collapse&quot; to a true value. It can be thought of as a rough <b>superset</b> of the &quot;join&quot; attribute.</p>
<p>For example, the following two queries are equivalent:</p>

<pre>  my $rs = $schema-&gt;resultset('Artist')-&gt;search({}, {
    prefetch =&gt; { cds =&gt; ['genre', 'tracks' ] },
  });
</pre>
<p>and</p>

<pre>  my $rs = $schema-&gt;resultset('Artist')-&gt;search({}, {
    join =&gt; { cds =&gt; ['genre', 'tracks' ] },
    collapse =&gt; 1,
    '+columns' =&gt; [
      (map
        { +{ &quot;cds.$_&quot; =&gt; &quot;cds.$_&quot; } }
        $schema-&gt;source('Artist')-&gt;related_source('cds')-&gt;columns
      ),
      (map
        { +{ &quot;cds.genre.$_&quot; =&gt; &quot;genre.$_&quot; } }
        $schema-&gt;source('Artist')-&gt;related_source('cds')-&gt;related_source('genre')-&gt;columns
      ),
      (map
        { +{ &quot;cds.tracks.$_&quot; =&gt; &quot;tracks.$_&quot; } }
        $schema-&gt;source('Artist')-&gt;related_source('cds')-&gt;related_source('tracks')-&gt;columns
      ),
    ],
  });
</pre>
<p>Both producing the following SQL:</p>

<pre>  SELECT  me.artistid, me.name, me.rank, me.charfield,
          cds.cdid, cds.artist, cds.title, cds.year, cds.genreid, cds.single_track,
          genre.genreid, genre.name,
          tracks.trackid, tracks.cd, tracks.position, tracks.title, tracks.last_updated_on, tracks.last_updated_at
    FROM artist me
    LEFT JOIN cd cds
      ON cds.artist = me.artistid
    LEFT JOIN genre genre
      ON genre.genreid = cds.genreid
    LEFT JOIN track tracks
      ON tracks.cd = cds.cdid
  ORDER BY me.artistid
</pre>
<p>While &quot;prefetch&quot; implies a &quot;join&quot;, it is ok to mix the two together, as the arguments are properly merged and generally do the right thing. For example, you may want to do the following:</p>

<pre>  my $artists_and_cds_without_genre = $schema-&gt;resultset('Artist')-&gt;search(
    { 'genre.genreid' =&gt; undef },
    {
      join =&gt; { cds =&gt; 'genre' },
      prefetch =&gt; 'cds',
    }
  );
</pre>
<p>Which generates the following SQL:</p>

<pre>  SELECT  me.artistid, me.name, me.rank, me.charfield,
          cds.cdid, cds.artist, cds.title, cds.year, cds.genreid, cds.single_track
    FROM artist me
    LEFT JOIN cd cds
      ON cds.artist = me.artistid
    LEFT JOIN genre genre
      ON genre.genreid = cds.genreid
  WHERE genre.genreid IS NULL
  ORDER BY me.artistid
</pre>
<p>For a more in-depth discussion, see &quot;PREFETCHING&quot;.</p> <h3>alias</h3>
<dl> 
<dt>Value: $source_alias</dt> 

</dl>
<p>Sets the source alias for the query. Normally, this defaults to &quot;me&quot;, but nested search queries (sub-SELECTs) might need specific aliases set to reference inner queries. For example:</p>

<pre>   my $q = $rs
      -&gt;related_resultset('CDs')
      -&gt;related_resultset('Tracks')
      -&gt;search({
         'track.id' =&gt; { -ident =&gt; 'none_search.id' },
      })
      -&gt;as_query;
   my $ids = $self-&gt;search({
      -not_exists =&gt; $q,
   }, {
      alias    =&gt; 'none_search',
      group_by =&gt; 'none_search.id',
   })-&gt;get_column('id')-&gt;as_query;
   $self-&gt;search({ id =&gt; { -in =&gt; $ids } })
</pre>
<p>This attribute is directly tied to &quot;current_source_alias&quot;.</p> <h3>page</h3>
<dl> 
<dt>Value: $page</dt> 

</dl>
<p>Makes the resultset paged and specifies the page to retrieve. Effectively identical to creating a non-pages resultset and then calling -&gt;page($page) on it.</p>
<p>If &quot;rows&quot; attribute is not specified it defaults to 10 rows per page.</p>
<p>When you have a paged resultset, &quot;count&quot; will only return the number of rows in the page. To get the total, use the &quot;pager&quot; and call &quot;total_entries&quot; on it.</p> <h3>rows</h3>
<dl> 
<dt>Value: $rows</dt> 

</dl>
<p>Specifies the maximum number of rows for direct retrieval or the number of rows per page if the page attribute or method is used.</p> <h3>offset</h3>
<dl> 
<dt>Value: $offset</dt> 

</dl>
<p>Specifies the (zero-based) row number for the first row to be returned, or the of the first row of the first page if paging is used.</p> <h3>software_limit</h3>
<dl> 
<dt>Value: (0 | 1)</dt> 

</dl>
<p>When combined with &quot;rows&quot; and/or &quot;offset&quot; the generated SQL will not include any limit dialect stanzas. Instead the entire result will be selected as if no limits were specified, and DBIC will perform the limit locally, by artificially advancing and finishing the resulting &quot;cursor&quot;.</p>
<p>This is the recommended way of performing resultset limiting when no sane RDBMS implementation is available (e.g. Sybase ASE using the Generic Sub Query hack)</p> <h3>group_by</h3>
<dl> 
<dt>Value: \@columns</dt> 

</dl>
<p>A arrayref of columns to group by. Can include columns of joined tables.</p>

<pre>  group_by =&gt; [qw/ column1 column2 ... /]
</pre> <h3>having</h3>
<dl> 
<dt>Value: $condition</dt> 

</dl>
<p>The HAVING operator specifies a <b>secondary</b> condition applied to the set after the grouping calculations have been done. In other words it is a constraint just like &quot;where&quot; (and accepting the same SQL::Abstract::Classic syntax) applied to the data as it exists after GROUP BY has taken place. Specifying &quot;having&quot; without &quot;group_by&quot; is a logical mistake, and a fatal error on most RDBMS engines.</p>
<p>E.g.</p>

<pre>  having =&gt; { 'count_employee' =&gt; { '&gt;=', 100 } }
</pre>
<p>or with an in-place function in which case literal SQL is required:</p>

<pre>  having =&gt; \[ 'count(employee) &gt;= ?', 100 ]
</pre> <h3>distinct</h3>
<dl> 
<dt>Value: (0 | 1)</dt> 

</dl>
<p>Set to 1 to automatically generate a &quot;group_by&quot; clause based on the selection (including intelligent handling of &quot;order_by&quot; contents). Note that the group criteria calculation takes place over the <b>final</b> selection. This includes any &quot;+columns&quot;, &quot;+select&quot; or &quot;order_by&quot; additions in subsequent &quot;search&quot; calls, and standalone columns selected via DBIx::Class::ResultSetColumn (&quot;get_column&quot;). A notable exception are the extra selections specified via &quot;prefetch&quot; - such selections are explicitly excluded from group criteria calculations.</p>
<p>If the final ResultSet also explicitly defines a &quot;group_by&quot; attribute, this setting is ignored and an appropriate warning is issued.</p> <h3>where</h3>
<p>Adds to the WHERE clause.</p>
<pre>  # only return rows WHERE deleted IS NULL for all searches
  __PACKAGE__-&gt;resultset_attributes({ where =&gt; { deleted =&gt; undef } });
</pre>
<p>Can be overridden by passing &quot;{ where =&gt; undef }&quot; as an attribute to a resultset.</p>
<p>For more complicated where clauses see &quot;WHERE CLAUSES&quot; in SQL::Abstract::Classic.</p> <h3>cache</h3>
<p>Set to 1 to cache search results. This prevents extra SQL queries if you revisit rows in your ResultSet:</p>

<pre>  my $resultset = $schema-&gt;resultset('Artist')-&gt;search( undef, { cache =&gt; 1 } );
  while( my $artist = $resultset-&gt;next ) {
    ... do stuff ...
  }
  $rs-&gt;first; # without cache, this would issue a query
</pre>
<p>By default, searches are not cached.</p>
<p>For more examples of using these attributes, see DBIx::Class::Manual::Cookbook.</p> <h3>for</h3>
<dl> 
<dt>Value: ( 'update' | 'shared' | \$scalar )</dt> 

</dl>
<p>Set to 'update' for a SELECT ... FOR UPDATE or 'shared' for a SELECT ... FOR SHARED. If \$scalar is passed, this is taken directly and embedded in the query.</p> <h2>PREFETCHING</h2>
<p>DBIx::Class supports arbitrary related data prefetching from multiple related sources. Any combination of relationship types and column sets are supported. If collapsing is requested, there is an additional requirement of selecting enough data to make every individual object uniquely identifiable.</p>
<p>Here are some more involved examples, based on the following relationship map:</p>

<pre>  # Assuming:
  My::Schema::CD-&gt;belongs_to( artist      =&gt; 'My::Schema::Artist'     );
  My::Schema::CD-&gt;might_have( liner_note  =&gt; 'My::Schema::LinerNotes' );
  My::Schema::CD-&gt;has_many(   tracks      =&gt; 'My::Schema::Track'      );
  My::Schema::Artist-&gt;belongs_to( record_label =&gt; 'My::Schema::RecordLabel' );
  My::Schema::Track-&gt;has_many( guests =&gt; 'My::Schema::Guest' );
  my $rs = $schema-&gt;resultset('Tag')-&gt;search(
    undef,
    {
      prefetch =&gt; {
        cd =&gt; 'artist'
      }
    }
  );
</pre>
<p>The initial search results in SQL like the following:</p>

<pre>  SELECT tag.*, cd.*, artist.* FROM tag
  JOIN cd ON tag.cd = cd.cdid
  JOIN artist ON cd.artist = artist.artistid
</pre>
<p>DBIx::Class has no need to go back to the database when we access the &quot;cd&quot; or &quot;artist&quot; relationships, which saves us two SQL statements in this case.</p>
<p>Simple prefetches will be joined automatically, so there is no need for a &quot;join&quot; attribute in the above search.</p>
<p>The &quot;prefetch&quot; attribute can be used with any of the relationship types and multiple prefetches can be specified together. Below is a more complex example that prefetches a CD's artist, its liner notes (if present), the cover image, the tracks on that CD, and the guests on those tracks.</p>

<pre>  my $rs = $schema-&gt;resultset('CD')-&gt;search(
    undef,
    {
      prefetch =&gt; [
        { artist =&gt; 'record_label'},  # belongs_to =&gt; belongs_to
        'liner_note',                 # might_have
        'cover_image',                # has_one
        { tracks =&gt; 'guests' },       # has_many =&gt; has_many
      ]
    }
  );
</pre>
<p>This will produce SQL like the following:</p>

<pre>  SELECT cd.*, artist.*, record_label.*, liner_note.*, cover_image.*,
         tracks.*, guests.*
    FROM cd me
    JOIN artist artist
      ON artist.artistid = me.artistid
    JOIN record_label record_label
      ON record_label.labelid = artist.labelid
    LEFT JOIN track tracks
      ON tracks.cdid = me.cdid
    LEFT JOIN guest guests
      ON guests.trackid = track.trackid
    LEFT JOIN liner_notes liner_note
      ON liner_note.cdid = me.cdid
    JOIN cd_artwork cover_image
      ON cover_image.cdid = me.cdid
  ORDER BY tracks.cd
</pre>
<p>Now the &quot;artist&quot;, &quot;record_label&quot;, &quot;liner_note&quot;, &quot;cover_image&quot;, &quot;tracks&quot;, and &quot;guests&quot; of the CD will all be available through the relationship accessors without the need for additional queries to the database.</p>
<p><i>CAVEATS</i></p>
<p>Prefetch does a lot of deep magic. As such, it may not behave exactly as you might expect.</p>
<ul> <li>Prefetch uses the &quot;cache&quot; to populate the prefetched relationships. This may or may not be what you want.</li> <li>If you specify a condition on a prefetched relationship, ONLY those rows that match the prefetched condition will be fetched into that relationship. This means that adding prefetch to a <b>search()</b> <b>may alter</b> what is returned by traversing a relationship. So, if you have &quot;Artist-&gt;has_many(CDs)&quot; and you do  <pre>  my $artist_rs = $schema-&gt;resultset('Artist')-&gt;search({
      'cds.year' =&gt; 2008,
  }, {
      join =&gt; 'cds',
  });
  my $count = $artist_rs-&gt;first-&gt;cds-&gt;count;
  my $artist_rs_prefetch = $artist_rs-&gt;search( {}, { prefetch =&gt; 'cds' } );
  my $prefetch_count = $artist_rs_prefetch-&gt;first-&gt;cds-&gt;count;
  cmp_ok( $count, '==', $prefetch_count, &quot;Counts should be the same&quot; );
    </pre> <p>That <b>cmp_ok()</b> may or may not pass depending on the datasets involved. In other words the &quot;WHERE&quot; condition would apply to the entire dataset, just like it would in regular SQL. If you want to add a condition only to the &quot;right side&quot; of a &quot;LEFT JOIN&quot; - consider declaring and using a relationship with a custom condition</p> </li>
</ul> <h2>DBIC BIND VALUES</h2>
<p>Because DBIC may need more information to bind values than just the column name and value itself, it uses a special format for both passing and receiving bind values. Each bind value should be composed of an arrayref of &quot;[ \%args =&gt; $val ]&quot;. The format of &quot;\%args&quot; is currently:</p>
<dl> 
<dt>dbd_attrs</dt> 
<dd>If present (in any form), this is what is being passed directly to bind_param. Note that different DBD's expect different bind args. (e.g. DBD::SQLite takes a single numerical type, while DBD::Pg takes a hashref if bind options.) <p>If this is specified, all other bind options described below are ignored.</p> </dd> 
<dt>sqlt_datatype</dt> 
<dd>If present, this is used to infer the actual bind attribute by passing to &quot;$resolved_storage-&gt;bind_attribute_by_data_type()&quot;. Defaults to the &quot;data_type&quot; from the add_columns column info. <p>Note that the data type is somewhat freeform (hence the sqlt_ prefix); currently drivers are expected to &quot;Do the Right Thing&quot; when given a common datatype name. (Not ideal, but that's what we got at this point.)</p> </dd> 
<dt>sqlt_size</dt> 
<dd>Currently used to correctly allocate buffers for <b>bind_param_inout()</b>. Defaults to &quot;size&quot; from the add_columns column info, or to a sensible value based on the &quot;data_type&quot;.</dd> 
<dt>dbic_colname</dt> 
<dd>Used to fill in missing sqlt_datatype and sqlt_size attributes (if they are explicitly specified they are never overridden). Also used by some weird DBDs, where the column name should be available at bind_param time (e.g. Oracle).</dd>
</dl>
<p>For backwards compatibility and convenience, the following shortcuts are supported:</p>

<pre>  [ $name =&gt; $val ] === [ { dbic_colname =&gt; $name }, $val ]
  [ \$dt  =&gt; $val ] === [ { sqlt_datatype =&gt; $dt }, $val ]
  [ undef,   $val ] === [ {}, $val ]
  $val              === [ {}, $val ]
</pre> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
