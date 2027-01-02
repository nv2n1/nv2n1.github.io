---
title: "Data::ObjectDriver(3)"
name: "data-objectdriver"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-objectdriver/"
description: "Data::ObjectDriver – Simple, transparent data interface, with caching"
---

<p>Data::ObjectDriver – Simple, transparent data interface, with caching</p> <h2>SYNOPSIS</h2>
<pre><code>    ## Set up your database driver code.
    package FoodDriver;
    sub driver {
        Data::ObjectDriver::Driver::DBI-&gt;new(
            dsn      =&gt; 'dbi:mysql:dbname',
            username =&gt; 'username',
            password =&gt; 'password',
        )
    }
    ## Set up the classes for your recipe and ingredient objects.
    package Recipe;
    use base qw( Data::ObjectDriver::BaseObject );
    __PACKAGE__-&gt;install_properties({
        columns     =&gt; [ 'recipe_id', 'title' ],
        datasource  =&gt; 'recipe',
        primary_key =&gt; 'recipe_id',
        driver      =&gt; FoodDriver-&gt;driver,
    });
    package Ingredient;
    use base qw( Data::ObjectDriver::BaseObject );
    __PACKAGE__-&gt;install_properties({
        columns     =&gt; [ 'ingredient_id', 'recipe_id', 'name', 'quantity' ],
        datasource  =&gt; 'ingredient',
        primary_key =&gt; [ 'recipe_id', 'ingredient_id' ],
        driver      =&gt; FoodDriver-&gt;driver,
    });
    ## And now, use them!
    my $recipe = Recipe-&gt;new;
    $recipe-&gt;title('Banana Milkshake');
    $recipe-&gt;save;
    my $ingredient = Ingredient-&gt;new;
    $ingredient-&gt;recipe_id($recipe-&gt;id);
    $ingredient-&gt;name('Bananas');
    $ingredient-&gt;quantity(5);
    $ingredient-&gt;save;
    ## Needs more bananas!
    $ingredient-&gt;quantity(10);
    $ingredient-&gt;save;
    ## Shorthand constructor
    my $ingredient = Ingredient-&gt;new(recipe_id=&gt; $recipe-&gt;id,
                                     name =&gt; 'Milk',
                                     quantity =&gt; 2);</code></pre><h2>DESCRIPTION</h2>
<p><i>Data::ObjectDriver</i> is an object relational mapper, meaning that it maps object-oriented design concepts onto a relational database.</p>
<p>It's inspired by, and descended from, the <i>MT::ObjectDriver</i> classes in Six Apart's Movable Type and TypePad weblogging products. But it adds in caching and partitioning layers, allowing you to spread data across multiple physical databases, without your application code needing to know where the data is stored.</p> <h2>METHODOLOGY</h2>
<p><i>Data::ObjectDriver</i> provides you with a framework for building database-backed applications. It provides built-in support for object caching and database partitioning, and uses a layered approach to allow building very sophisticated database interfaces without a lot of code.</p>
<p>You can build a driver that uses any number of caching layers, plus a partitioning layer, then a final layer that actually knows how to load data from a backend datastore.</p>
<p>For example, the following code:</p>

<pre>    my $driver = Data::ObjectDriver::Driver::Cache::Memcached-&gt;new(
            cache    =&gt; Cache::Memcached-&gt;new(
                            servers =&gt; [ '127.0.0.1:11211' ],
                        ),
            fallback =&gt; Data::ObjectDriver::Driver::Partition-&gt;new(
                            get_driver =&gt; \&amp;get_driver,
                        ),
    );
</pre>
<p>creates a new driver that supports both caching (using memcached) and partitioning.</p>
<p>It's useful to demonstrate the flow of a sample request through this driver framework. The following code:</p>

<pre>    my $ingredient = Ingredient-&gt;lookup([ $recipe-&gt;recipe_id, 1 ]);
</pre>
<p>would take the following path through the <i>Data::ObjectDriver</i> framework:</p>
<dl> 
<dt>1.</dt> 
<dd>The caching layer would look up the object with the given primary key in all of the specified memcached servers. <p>If the object was found in the cache, it would be returned immediately.</p> <p>If the object was not found in the cache, the caching layer would fall back to the driver listed in the <i>fallback</i> setting: the partitioning layer.</p> </dd> 
<dt>2.</dt> 
<dd>The partitioning layer does not know how to look up objects by itself--all it knows how to do is to give back a driver that <i>does</i> know how to look up objects in a backend datastore. <p>In our example above, imagine that we're partitioning our ingredient data based on the recipe that the ingredient is found in. For example, all of the ingredients for a &quot;Banana Milkshake&quot; would be found in one partition; all of the ingredients for a &quot;Chocolate Sundae&quot; might be found in another partition.</p> <p>So the partitioning layer needs to tell us which partition to look in to load the ingredients for <i>$recipe</i><i>-&gt;recipe_id</i>. If we store a <i>partition_id</i> column along with each <i></i><i>$recipe</i><i></i> object, that information can be loaded very easily, and the partitioning layer will then instantiate a <i>DBI</i> driver that knows how to load an ingredient from that recipe.</p> </dd> 
<dt>3.</dt> 
<dd>Using the <i>DBI</i> driver that the partitioning layer created, <i>Data::ObjectDriver</i> can look up the ingredient with the specified primary key. It will return that key back up the chain, giving each layer a chance to do something with it.</dd> 
<dt>4.</dt> 
<dd>The caching layer, when it receives the object loaded in Step 3, will store the object in memcached.</dd> 
<dt>5.</dt> 
<dd>The object will be passed back to the caller. Subsequent lookups of that same object will come from the cache.</dd>
</dl> <h2>HOW IS IT DIFFERENT?</h2>
<p><i>Data::ObjectDriver</i> differs from other similar frameworks (e.g. Class::DBI) in a couple of ways:</p>
<ul> <li>It has built-in support for caching.</li> <li>It has built-in support for data partitioning.</li> <li>Drivers are attached to classes, not to the application as a whole. <p>This is essential for partitioning, because your partition drivers need to know how to load a specific class of data.</p> <p>But it can also be useful for caching, because you may find that it doesn't make sense to cache certain classes of data that change constantly.</p> </li> <li>The driver class != the base object class. <p>All of the object classes you declare will descend from <i>Data::ObjectDriver::BaseObject</i>, and all of the drivers you instantiate or subclass will descend from <i>Data::ObjectDriver</i> itself.</p> <p>This provides a useful distinction between your data/classes, and the drivers that describe how to <b>act</b> on that data, meaning that an object based on <i>Data::ObjectDriver::BaseObject</i> is not tied to any particular type of driver.</p> </li>
</ul> <h2>USAGE</h2> <h3>Class-&gt;lookup($id)</h3>
<p>Looks up/retrieves a single object with the primary key <i>$id</i><i></i>, and returns the object.</p>
<p><i>$id</i><i></i> can be either a scalar or a reference to an array, in the case of a class with a multiple column primary key.</p> <h3>Class-&gt;lookup_multi(\@ids)</h3>
<p>Looks up/retrieves multiple objects with the IDs <i>\@ids</i>, which should be a reference to an array of IDs. As in the case of <i>lookup</i>, an ID can be either a scalar or a reference to an array.</p>
<p>Returns a reference to an array of objects <b>in the same order</b> as the IDs you passed in. Any objects that could not successfully be loaded will be represented in that array as an &quot;undef&quot; element.</p>
<p>So, for example, if you wanted to load 2 objects with the primary keys &quot;[ 5, 3 ]&quot; and &quot;[ 4, 2 ]&quot;, you'd call <i>lookup_multi</i> like this:</p>

<pre>    Class-&gt;lookup_multi([
        [ 5, 3 ],
        [ 4, 2 ],
    ]);
</pre>
<p>And if the first object in that list could not be loaded successfully, you'd get back a reference to an array like this:</p>

<pre>    [
        undef,
        $object
    ]
</pre>
<p>where <i>$object</i><i></i> is an instance of <i>Class</i>.</p> <h3>Class-&gt;search(\%terms [, \%options ])</h3>
<p>Searches for objects matching the terms <i>%terms</i><i></i>. In list context, returns an array of matching objects; in scalar context, returns a reference to a subroutine that acts as an iterator object, like so:</p>

<pre>    my $iter = Ingredient-&gt;search({ recipe_id =&gt; 5 });
    while (my $ingredient = $iter-&gt;()) {
        ...
    }
</pre>
<p>$iter is blessed in Data::ObjectDriver::Iterator package, so the above could also be written:</p>

<pre>    my $iter = Ingredient-&gt;search({ recipe_id =&gt; 5 });
    while (my $ingredient = $iter-&gt;next()) {
        ...
    }
</pre>
<p>The keys in <i>%terms</i><i></i> should be column names for the database table modeled by <i>Class</i> (and the values should be the desired values for those columns).</p>
<p><i>%options</i><i></i> can contain:</p>
<ul> <li>sort <p>The name of a column to use to sort the result set.</p> <p>Optional.</p> </li> <li>direction <p>The direction in which you want to sort the result set. Must be either &quot;ascend&quot; or &quot;descend&quot;.</p> <p>Optional.</p> </li> <li>limit <p>The value for a <i>LIMIT</i> clause, to limit the size of the result set.</p> <p>Optional.</p> </li> <li>offset <p>The offset to start at when limiting the result set.</p> <p>Optional.</p> </li> <li>fetchonly <p>A reference to an array of column names to fetch in the <i>SELECT</i> statement.</p> <p>Optional; the default is to fetch the values of all of the columns.</p> </li> <li>for_update <p>If set to a true value, the <i>SELECT</i> statement generated will include a <i>FOR UPDATE</i> clause.</p> </li> <li>comment <p>A sql comment to watermark the SQL query.</p> </li> <li>window_size <p>Used when requesting an iterator for the search method and selecting a large result set or a result set of unknown size. In such a case, no LIMIT clause is assigned, which can load all available objects into memory. Specifying &quot;window_size&quot; will load objects in manageable chunks. This will also cause any caching driver to be bypassed for issuing the search itself. Objects are still placed into the cache upon load.</p> <p>This attribute is ignored when the search method is invoked in an array context, or if a &quot;limit&quot; attribute is also specified that is smaller than the &quot;window_size&quot;.</p> </li>
</ul> <h3>Class-&gt;search(\@terms [, \%options ])</h3>
<p>This is an alternative calling signature for the search method documented above. When providing an array of terms, it allows for constructing complex expressions that mix 'and' and 'or' clauses. For example:</p>

<pre>    my $iter = Ingredient-&gt;search([ { recipe_id =&gt; 5 },
        -or =&gt; { calories =&gt; { value =&gt; 300, op =&gt; '&lt;' } } ]);
    while (my $ingredient = $iter-&gt;()) {
        ...
    }
</pre>
<p>Supported logic operators are: '-and', '-or', '-and_not', '-or_not'.</p> <h3>Class-&gt;add_trigger($trigger, \&amp;callback)</h3>
<p>Adds a trigger to all objects of class <i>Class</i>, such that when the event <i>$trigger</i><i></i> occurs to any of the objects, subroutine &amp;callback is run. Note that triggers will not occur for instances of <i>subclasses</i> of <i>Class</i>, only of <i>Class</i> itself. See TRIGGERS for the available triggers.</p> <h3>Class-&gt;call_trigger($trigger, [@callback_params])</h3>
<p>Invokes the triggers watching class <i>Class</i>. The parameters to send to the callbacks (in addition to <i>Class</i>) are specified in <i>@callback_params</i><i></i>. See TRIGGERS for the available triggers.</p> <h3>$obj-&gt;save</h3>
<p>Saves the object <i>$obj</i><i></i> to the database.</p>
<p>If the object is not yet in the database, <i>save</i> will automatically generate a primary key and insert the record into the database table. Otherwise, it will update the existing record.</p>
<p>If an error occurs, <i>save</i> will <i>croak</i>.</p>
<p>Internally, <i>save</i> calls <i>update</i> for records that already exist in the database, and <i>insert</i> for those that don't.</p> <h3>$obj-&gt;remove</h3>
<p>Removes the object <i>$obj</i><i></i> from the database.</p>
<p>If an error occurs, <i>remove</i> will <i>croak</i>.</p> <h3>Class-&gt;remove(\%terms, \%args)</h3>
<p>Removes objects found with the <i>%terms</i><i></i>. So it's a shortcut of:</p>

<pre>  my @obj = Class-&gt;search(\%terms, \%args);
  for my $obj (@obj) {
      $obj-&gt;remove;
  }
</pre>
<p>However, when you pass &quot;nofetch&quot; option set to %args, it won't create objects with &quot;search&quot;, but issues <i>DELETE</i> SQL directly to the database.</p>

<pre>  ## issues &quot;DELETE FROM tbl WHERE user_id = 2&quot;
  Class-&gt;remove({ user_id =&gt; 2 }, { nofetch =&gt; 1 });
</pre>
<p>This might be much faster and useful for tables without Primary Key, but beware that in this case <b>Triggers won't be fired</b> because no objects are instantiated.</p> <h3>Class-&gt;bulk_insert([col1, col2], [[d1,d2], [d1,d2]]);</h3>
<p>Bulk inserts data into the underlying table. The first argument is an array reference of columns names as specified in install_properties</p> <h3>$obj-&gt;add_trigger($trigger, \&amp;callback)</h3>
<p>Adds a trigger to the object <i>$obj</i><i></i>, such that when the event <i></i><i>$trigger</i><i></i> occurs to the object, subroutine &amp;callback is run. See TRIGGERS for the available triggers. Triggers are invoked in the order in which they are added.</p> <h3>$obj-&gt;call_trigger($trigger, [@callback_params])</h3>
<p>Invokes the triggers watching all objects of <i>$obj</i><i></i>'s class and the object <i></i><i>$obj</i><i></i> specifically for trigger event <i></i><i>$trigger</i><i></i>. The additional parameters besides <i></i><i>$obj</i><i></i>, if any, are passed as <i></i><i>@callback_params</i><i></i>. See TRIGGERS for the available triggers.</p> <h2>TRIGGERS</h2>
<p><i>Data::ObjectDriver</i> provides a trigger mechanism by which callbacks can be called at certain points in the life cycle of an object. These can be set on a class as a whole or individual objects (see USAGE).</p>
<p>Triggers can be added and called for these events:</p>
<ul> <li>pre_save -&gt; ($obj, $orig_obj) <p>Callbacks on the <i>pre_save</i> trigger are called when the object is about to be saved to the database. For example, use this callback to translate special code strings into numbers for storage in an integer column in the database. Note that this hook is also called when you &quot;remove&quot; the object.</p> <p>Modifications to <i>$obj</i><i></i> will affect the values passed to subsequent triggers and saved in the database, but not the original object on which the <i>save</i> method was invoked.</p> </li> <li>post_save -&gt; ($obj, $orig_obj) <p>Callbaks on the <i>post_save</i> triggers are called after the object is saved to the database. Use this trigger when your hook needs primary key which is automatically assigned (like auto_increment and sequence). Note that this hooks is <b>NOT</b> called when you remove the object.</p> </li> <li>pre_insert / post_insert / pre_update / post_update / pre_remove / post_remove -&gt; ($obj, $orig_obj) <p>Those triggers are fired before and after $obj is created, updated and deleted.</p> </li> <li>post_load -&gt; ($obj) <p>Callbacks on the <i>post_load</i> trigger are called when an object is being created from a database query, such as with the <i>lookup</i> and <i>search</i> class methods. For example, use this callback to translate the numbers your <i>pre_save</i> callback caused to be saved <i>back</i> into string codes.</p> <p>Modifications to <i>$obj</i><i></i> will affect the object passed to subsequent triggers and returned from the loading method.</p> <p>Note <i>pre_load</i> should only be used as a trigger on a class, as the object to which the load is occurring was not previously available for triggers to be added.</p> </li> <li>pre_search -&gt; ($class, $terms, $args) <p>Callbacks on the <i>pre_search</i> trigger are called when a content addressed query for objects of class <i>$class</i><i></i> is performed with the <i>search</i> method. For example, use this callback to translate the entry in <i></i><i>$terms</i><i></i> for your code string field to its appropriate integer value.</p> <p>Modifications to <i>$terms</i><i></i> and <i></i><i>$args</i><i></i> will affect the parameters to subsequent triggers and what objects are loaded, but not the original hash references used in the <i>search</i> query.</p> <p>Note <i>pre_search</i> should only be used as a trigger on a class, as <i>search</i> is never invoked on specific objects.</p> </li>
</ul> 
<p>The return values from your callbacks are ignored.</p><p>Note that the invocation of callbacks is the responsibility of the object driver. If you implement a driver that does not delegate to <i>Data::ObjectDriver::Driver::DBI</i>, it is <i>your</i> responsibility to invoke the appropriate callbacks with the <i>call_trigger</i> method.</p>  <h2>PROFILING</h2>
<p>For performance tuning, you can turn on query profiling by setting <i>$Data::ObjectDriver::PROFILE</i><i></i> to a true value. Or, alternatively, you can set the <i>DOD_PROFILE</i> environment variable to a true value before starting your application.</p>
<p>To obtain the profile statistics, get the global <i>Data::ObjectDriver::Profiler</i> instance:</p>

<pre>    my $profiler = Data::ObjectDriver-&gt;profiler;
</pre>
<p>Then see the documentation for <i>Data::ObjectDriver::Profiler</i> to see the methods on that class.</p>
<p>In some applications there are phases of execution in which no I/O operations should occur, but sometimes it's difficult to tell when, where, or if those I/O operations are happening. One approach to surfacing these situations is to set, either globally or locally, the $Data::ObjectDriver::RESTRICT_IO flag. If set, this will tell Data::ObjectDriver to die with some context rather than executing network calls for data.</p> <h2>TRANSACTIONS</h2>
<p>Transactions are supported by Data::ObjectDriver's default drivers. So each Driver is capable to deal with transactional state independently. Additionally &lt;Data::ObjectDriver::BaseObject&gt; class know how to turn transactions switch on for all objects.</p>
<p>In the case of a global transaction all drivers used during this time are put in a transactional state until the end of the transaction.</p> <h3>Example</h3>
<pre>    ## start a transaction
    Data::ObjectDriver::BaseObject-&gt;begin_work;
    $recipe = Recipe-&gt;new;
    $recipe-&gt;title('lasagnes');
    $recipe-&gt;save;
    my $ingredient = Ingredient-&gt;new;
    $ingredient-&gt;recipe_id($recipe-&gt;recipe_id);
    $ingredient-&gt;name(&quot;more layers&quot;);
    $ingredient-&gt;insert;
    $ingredient-&gt;remove;
    if ($you_are_sure) {
        Data::ObjectDriver::BaseObject-&gt;commit;
    }
    else {
        ## erase all trace of the above
        Data::ObjectDriver::BaseObject-&gt;rollback;
    }
</pre> <h3>Driver implementation</h3>
<p>Drivers have to implement the following methods:</p>
<ul> <li>begin_work to initialize a transaction</li> <li>rollback</li> <li>commit</li>
</ul> <h3>Nested transactions</h3>
<p>Are not supported and will result in warnings and the inner transactions to be ignored. Be sure to <b>end</b> each transaction and not to let et long running transaction open (i.e you should execute a rollback or commit for each open begin_work).</p> <h3>Transactions and DBI</h3>
<p>In order to make transactions work properly you have to make sure that the $dbh for each DBI drivers are shared among drivers using the same database (basically dsn).</p>
<p>One way of doing that is to define a <b>get_dbh()</b> subref in each DBI driver to return the same dbh if the dsn and attributes of the connection are identical.</p>
<p>The other way is to use the new configuration flag on the DBI driver that has been added specifically for this purpose: &quot;reuse_dbh&quot;.</p>

<pre>    ## example coming from the test suite
    __PACKAGE__-&gt;install_properties({
        columns =&gt; [ 'recipe_id', 'partition_id', 'title' ],
        datasource =&gt; 'recipes',
        primary_key =&gt; 'recipe_id',
        driver =&gt; Data::ObjectDriver::Driver::Cache::Cache-&gt;new(
            cache =&gt; Cache::Memory-&gt;new,
            fallback =&gt; Data::ObjectDriver::Driver::DBI-&gt;new(
                dsn      =&gt; 'dbi:SQLite:dbname=global.db',
                reuse_dbh =&gt; 1,  ## be sure that the corresponding dbh is shared
            ),
        ),
    });
</pre> <h2>EXAMPLES</h2> <h3>A Partitioned, Caching Driver</h3>
<pre>    package Ingredient;
    use strict;
    use base qw( Data::ObjectDriver::BaseObject );
    use Data::ObjectDriver::Driver::DBI;
    use Data::ObjectDriver::Driver::Partition;
    use Data::ObjectDriver::Driver::Cache::Cache;
    use Cache::Memory;
    use Carp;
    our $IDs;
    __PACKAGE__-&gt;install_properties({
        columns     =&gt; [ 'ingredient_id', 'recipe_id', 'name', 'quantity', ],
        datasource  =&gt; 'ingredients',
        primary_key =&gt; [ 'recipe_id', 'ingredient_id' ],
        driver      =&gt;
            Data::ObjectDriver::Driver::Cache::Cache-&gt;new(
                cache    =&gt; Cache::Memory-&gt;new( namespace =&gt; __PACKAGE__ ),
                fallback =&gt;
                    Data::ObjectDriver::Driver::Partition-&gt;new(
                        get_driver   =&gt; \&amp;get_driver,
                        pk_generator =&gt; \&amp;generate_pk,
                    ),
            ),
    });
    sub get_driver {
        my($terms) = @_;
        my $recipe;
        if (ref $terms eq 'HASH') {
            my $recipe_id = $terms-&gt;{recipe_id}
                or Carp::croak(&quot;recipe_id is required&quot;);
            $recipe = Recipe-&gt;lookup($recipe_id);
        } elsif (ref $terms eq 'ARRAY') {
            $recipe = Recipe-&gt;lookup($terms-&gt;[0]);
        }
        Carp::croak(&quot;Unknown recipe&quot;) unless $recipe;
        Data::ObjectDriver::Driver::DBI-&gt;new(
            dsn          =&gt; 'dbi:mysql:database=cluster' . $recipe-&gt;cluster_id,
            username     =&gt; 'foo',
            pk_generator =&gt; \&amp;generate_pk,
        );
    }
    sub generate_pk {
        my($obj) = @_;
        $obj-&gt;ingredient_id(++$IDs{$obj-&gt;recipe_id});
        1;
    }
    1;
</pre> <h2>FORK SAFETY</h2>
<p>As of version 0.21, <i>Data::ObjectDriver</i> resets internal database handles after <b><i>fork</i></b><i>(2)</i> is called, but only if POSIX::AtFork module is installed. Otherwise, <i>Data::ObjectDriver</i> is not fork-safe.</p> <h2>SUPPORTED DATABASES</h2>
<p><i>Data::ObjectDriver</i> is very modular and it's not very difficult to add new drivers.</p>
<ul> <li>MySQL is well supported and has been heavily tested.</li> <li>PostgreSQL has been used in production and should just work, too.</li> <li>SQLite is supported, but YMMV depending on the version. This is the backend used for the test suite.</li> <li>Oracle support has been added in 0.06</li>
</ul> <h2>LICENSE</h2>
<p><i>Data::ObjectDriver</i> is free software; you may redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR &amp; COPYRIGHT</h2>
<p>Except where otherwise noted, <i>Data::ObjectDriver</i> is Copyright 2005-2006 Six Apart, cpan@sixapart.com. All rights reserved.</p>
