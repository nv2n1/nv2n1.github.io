---
title: "Rose::DB::Object::Tutorial(3)"
name: "rose-db-object-tutorial"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-tutorial/"
description: "Rose::DB::Object::Tutorial – A guided tour of the basics of Rose::DB::Object"
---

<p>Rose::DB::Object::Tutorial – A guided tour of the basics of Rose::DB::Object</p> <h2>INTRODUCTION</h2>
<p>This document provides a step-by-step introduction to the Rose::DB::Object module distribution. It demonstrates all of the important features using a semi-realistic example database. This tutorial does not replace the actual documentation for each module, however. The &quot;reference&quot; documentation found in each &quot;.pm&quot; file is still essential, and contains some good examples of its own.</p>
<p>This tutorial provides a gradual introduction to Rose::DB::Object. It also describes &quot;best practices&quot; for using Rose::DB::Object in the most robust, maintainable manner. If you're just trying to get a feel for what's possible, you can skip to the end and take a look at the completed example database and associated Perl code. But I recommend reading the tutorial from start to finish at least once.</p>
<p>The examples will start simple and get progressively more complex. You, the developer, have to decide which level of complexity or abstraction is appropriate for your particular task.</p> <h2>CONVENTIONS</h2>
<p>Some of the examples in this tutorial will use the fictional &quot;My::&quot; namespace prefix. Some will use no prefix at all. Your code should use whatever namespace you deem appropriate. Usually, it will be something like &quot;MyCorp::MyProject::&quot; (i.e., your corporation, organization, and/or project). I've chosen to use &quot;My::&quot; or to omit the prefix entirely simply because this produces shorter class names, which will help this tutorial stay within an 80-column width.</p>
<p>For the sake of brevity, the &quot;use strict&quot; directive and associated &quot;my&quot; declarations have also been omitted from the example code. Needless to say, you should always &quot;use strict&quot; in your actual code.</p>
<p>Similarly, the traditional &quot;1;&quot; true value used at the end of each &quot;.pm&quot; file has been omitted from the examples. Don't forget to add this to the end of your actual Perl module files.</p>
<p>Although most of the examples in this tutorial use the base.pm module to set up inheritance, directly modifying the @ISA package variable usually works just as well. In situations where there are circular relationships between classes, the &quot;use base ...&quot; form may be preferable because it runs at compile-time, whereas @ISA modification happens at run-time. In either case, it's a good idea to set up inheritance as early as possible in each module.</p>

<pre>    package Product;
    # Set up inheritance first
    use base qw(Rose::DB::Object);
    # Then do other stuff...
    ...
</pre> <h2>TUTORIAL</h2> <h3>Preface</h3>
<p>Before doing anything useful with Rose::DB::Object, it's necessary to create and configure a Rose::DB subclass through which Rose::DB::Object-derived objects will access the database.</p>
<p>To get up to speed quickly with Rose::DB, read the Rose::DB::Tutorial documentation. The rest of this tutorial will assume the existence of a &quot;My::DB&quot; class created as described in the Rose::DB tutorial. Here's a possible incarnation of the &quot;My::DB&quot; class.</p>

<pre>    package My::DB;
    use base qw(Rose::DB);
    __PACKAGE__-&gt;use_private_registry;
    __PACKAGE__-&gt;register_db(
      driver   =&gt; 'pg',
      database =&gt; 'mydb',
      host     =&gt; 'localhost',
      username =&gt; 'devuser',
      password =&gt; 'mysecret',
    );
</pre>
<p>Read the Rose::DB tutorial for an explanation of this code.</p>
<p>The PostgreSQL database will be used in the examples in this tutorial, but the features demonstrated will not be specific to that database. If you are following along with a different database, you may have to adjust the specific syntax used in the SQL table creation statements, but all of the same features should be present in some form.</p>
<p>This tutorial is based on a fictional database schema for a store-like application. Both the database schema the corresponding Perl classes will evolve over the course of this document.</p> <h3>Getting started</h3>
<p>Let's start with a single table in our fictional store database.</p>

<pre>    CREATE TABLE products
    (
      id      SERIAL NOT NULL PRIMARY KEY,
      name    VARCHAR(255) NOT NULL,
      price   DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      UNIQUE(name)
    );
</pre>
<p>Here's a basic Rose::DB::Object class to front that table:</p>

<pre>    package Product;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [ qw(id name price) ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
    );
</pre>
<p>The steps are simple:</p>
<dl> 
<dt>1. Inherit from Rose::DB::Object.</dt> 
 
<dt>2. Name the table.</dt> 
 
<dt>3. Name the columns.</dt> 
 
<dt>4. Name the primary key column(s).</dt> 
 
<dt>5. Add unique keys (if any).</dt> 
 
<dt>6. Initialize. (Implied at the end of the setup call)</dt> 

</dl>
<p>Operations 2 through 6 are done through the setup method on the metadata object associated with this class. The table must have a primary key, and may have zero or more unique keys. The primary key and each unique key may contain multiple columns.</p>
<p>Of course, earlier it was established that Rose::DB needs to be set up for any Rose::DB::Object class to work properly. To that end, this tutorial assumes the existence of a Rose::DB subclass named My::DB that is set up according to the best practices of Rose::DB. We need to make the &quot;Product&quot; class use My::DB. Here's one way to do it:</p>

<pre>    package Product;
    use My::DB;
    use base qw(Rose::DB::Object);
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [ qw(id name price) ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
    );
    sub init_db { My::DB-&gt;new }
</pre>
<p>Now &quot;Product&quot; will create a My::DB object when it needs to connect to the database.</p>
<p>Note that the &quot;My::DB-&gt;new&quot; call in init_db() means that each &quot;Product&quot; object will have its own, private &quot;My::DB&quot; object. See the section below, &quot;A brief digression: database objects&quot;, for an explanation of this setup and some alternatives.</p>
<p><i>Setting up your own base class</i></p>
<p>Looking forward, it's likely that all of our Rose::DB::Object-derived classes will want to use My::DB objects when connecting to the database. It's tedious to repeat this code in all of those classes. A common base class can provide a single, shared location for that code.</p>

<pre>    package My::DB::Object;
    use My::DB;
    use base qw(Rose::DB::Object);
    sub init_db { My::DB-&gt;new }
</pre>
<p>(Again, note that all &quot;My::DB::Object&quot;-derived objects will get their own &quot;My::DB&quot; objects given this definition of init_db(). See the &quot;digression&quot; section below for more information.)</p>
<p>Now the &quot;Product&quot; class can inherit from &quot;My::DB::Object&quot; instead of inheriting from Rose::DB::Object directly.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [ qw(id name price) ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
    );
</pre>
<p>This use of a common base class is strongly recommended. You will see this pattern repeated in the Rose::DB tutorial as well. The creation of seemingly &quot;trivial&quot; subclasses is a cheap and easy way to ensure ease of extensibility later on.</p>
<p>For example, imagine we want to add a copy() method to all of our database objects. If they all inherit directly from &quot;Rose::DB::Object&quot;, that's not easy to do. But if they all inherit from &quot;My::DB::Object&quot;, we can just add the copy() method to that class.</p>
<p>The lesson is simple: when in doubt, subclass. A few minutes spent now can save you a lot more time down the road.</p>
<p><i>Rose::DB::Object in action</i></p>
<p>Now that we have our &quot;Product&quot; class all set up, let's see what we can do with it.</p>
<p>Get and set column values</p>
<p>By default, each column has a combined accessor/mutator method. When passed a value, the column value is set and returned. When called with no arguments, the value is simply returned.</p>

<pre>    $p-&gt;name('Bike'); # set name
    print $p-&gt;name;   # get name
</pre>
<p>Since Rose::DB::Object inherits from Rose::Object, each object method is also a valid constructor argument.</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Cane', price =&gt; 1.99);
    print $p-&gt;price; # 1.99
</pre>
<p>Load</p>
<p>An object can be loaded based on a primary key.</p>

<pre>    $p = Product-&gt;new(id =&gt; 1); # primary key
    $p-&gt;load; # Load the object from the database
</pre>
<p>An object can also be loaded based on a unique key:</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Sled'); # unique key
    $p-&gt;load; # Load the object from the database
</pre>
<p>If there is no row in the database table with the specified primary or unique key value, the call to <b>load()</b> will fail. Under the default error mode, an exception will be thrown. To safely check whether or not such a row exists, use the &quot;speculative&quot; parameter.</p>

<pre>    $p = Product-&gt;new(id =&gt; 1);
    unless($p-&gt;load(speculative =&gt; 1))
    {
      print &quot;No such product with id = 1&quot;;
    }
</pre>
<p>Regardless of the error mode, <b>load()</b> will simply return true or false when the &quot;speculative&quot; parameter is used.</p>
<p>Insert</p>
<p>To insert a row, create an object and then save it.</p>

<pre>    $p = Product-&gt;new(id =&gt; 123, name =&gt; 'Widget', price =&gt; 4.56);
    $p-&gt;save; # Insert the object into the database
</pre>
<p>The default error mode will throw an exception if anything goes wrong during the save, so we don't have to check the return value.</p>
<p>Here's another variation:</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Widget', price =&gt; 1.23);
    $p-&gt;save;
    print $p-&gt;id; # print the auto-generated primary key value
</pre>
<p>Since the primary key of the &quot;products&quot; table, &quot;id&quot;, is a SERIAL column, a new primary key value will be automatically generated if one is not specified. After the object is saved, we can retrieve the auto-generated value.</p>
<p>Update</p>
<p>To update a row, simply save an object that has been previously loaded or saved.</p>

<pre>    $p1 = Product-&gt;new(name =&gt; 'Sprocket', price =&gt; 9.99);
    $p1-&gt;save; # Insert a new object into the database
    $p1-&gt;price(12.00);
    $p1-&gt;save; # Update the object in the database
    $p2 = Product-&gt;new(id =&gt; 1);
    $p2-&gt;load; # Load an existing object
    $p2-&gt;name($p2-&gt;name . ' Mark II');
    $p2-&gt;save; # Update the object in the database
</pre>
<p>Delete</p>
<p>An object can be deleted based on a primary key or a unique key.</p>

<pre>    $p = Product-&gt;new(id =&gt; 1); # primary key
    $p-&gt;delete; # Delete the object from the database
    $p = Product-&gt;new(name =&gt; 'Sled'); # unique key
    $p-&gt;delete; # Delete the object from the database
</pre>
<p>The delete method will return true if the row was deleted or did not exist, false otherwise.</p>
<p>It works just as well with objects that have been loaded or saved.</p>

<pre>    $p1 = Product-&gt;new(name =&gt; 'Sprocket', price =&gt; 9.99);
    $p1-&gt;save;   # Insert a new object into the database
    $p1-&gt;delete; # Now delete the object
    $p2 = Product-&gt;new(id =&gt; 1);
    $p2-&gt;load;   # Load an existing object
    $p2-&gt;delete; # Now delete the object
</pre>
<p><i>Multiple objects</i></p>
<p>The examples above show SELECT, INSERT, UPDATE, and DELETE operations on one row at time based on primary or unique keys. What about manipulating rows based on other criteria? What about manipulating multiple rows simultaneously? Enter Rose::DB::Object::Manager, or just &quot;the manager&quot; for short.</p>
<p>But why is there a separate class for dealing with multiple objects? Why not simply add more methods to the object itself? Say, a search() method to go alongside <b>load()</b>, <b>save()</b>, <b>delete()</b> and friends? There are several reasons.</p>
<p>First, it's somewhat &quot;semantically impure&quot; for the class that represents a single row to also be the class that's used to fetch multiple rows. It's also important to keep the object method namespace as sparsely populated as possible. Each new object method prevents a column with the same name from using that method name. Rose::DB::Object tries to keep the list of reserved method names as small as possible.</p>
<p>Second, inevitably, classes grow. It's important for the object manager class to be separate from the object class itself so each class can grow happily in isolation, with no potential for namespace or functionality clashes.</p>
<p>All of that being said, Rose::DB::Object::Manager does include support for adding manager methods to the object class. Obviously, this practice is not recommended, but it exists if you really want it.</p>
<p>Anyway, let's see some examples. Making a manager class is simply a matter of inheriting from Rose::DB::Object::Manager, specifying the object class, and then creating a series of appropriately named wrapper methods.</p>

<pre>    package Product::Manager;
    use base qw(Rose::DB::Object::Manager);
    sub object_class { 'Product' }
    __PACKAGE__-&gt;make_manager_methods('products');
</pre>
<p>The call to <b>make_manager_methods()</b> creates the following methods:</p>

<pre>    get_products
    get_products_iterator
    get_products_count
    delete_products
    update_products
</pre>
<p>The names are pretty much self-explanatory. You can read the Rose::DB::Object::Manager documentation for all the gory details. The important thing to note is that the methods were all named based on the &quot;products&quot; argument to <b>make_manager_methods()</b>. You can see how &quot;products&quot; has been incorporated into each of the method names.</p>
<p>This naming scheme is just a suggestion. You can name these methods anything you want (using the &quot;methods&quot; parameter to the <b>make_manager_methods()</b> call), or you can even write the methods yourself. Each of these methods is a merely a thin wrapper around the generically-named methods in Rose::DB::Object::Manager. The wrappers pass the specified object class to the generic methods.</p>
<p>The Perl code for the &quot;Product::Manager&quot; class shown above can be generated automatically by calling the perl_manager_class method on the Rose::DB::Object::Metadata that's associated with the &quot;Product&quot; class. Similarly, the make_manager_class method called on the &quot;Product&quot; metadata object will both generate the code and evaluate it for you, automating the entire process of creating a manager class from within your Rose::DB::Object-derived class.</p>

<pre>    package Product;
    use base qw(Rose::DB::Object);
    ...
    # This actually creates the Product::Manager class 
    # as shown in the code sample above.
    __PACKAGE__-&gt;meta-&gt;make_manager_class('products');
</pre>
<p>As the comment says, the call to make_manager_class will create a standalone &quot;Product::Manager&quot; class in memory. See the documentation for the perl_manager_class and make_manager_class methods for more information.</p>
<p>If you decide not to heed my advice, but instead decide to create these methods inside your Rose::DB::Object-derived class directly, you can do so by calling <b>make_manager_methods()</b> from within your object class.</p>

<pre>    package Product;
    use Rose::DB::Object::Manager;
    use base 'My::DB::Object';
    ...    
    Rose::DB::Object::Manager-&gt;make_manager_methods('products');
</pre>
<p>This will be the last you see of this technique in this tutorial. All of the examples will assume that the recommended approach is used instead.</p>
<p>Fetching objects</p>
<p>The most common task for the manager is fetching multiple objects. We'll use the get_products() method to do that. It's based on the <b>get_objects()</b> method, which takes many parameters.</p>
<p>One (optional) parameter is the now-familiar db object used to connect to the database. This parameter is valid for all Rose::DB::Object::Manager methods. In the absence of this parameter, the <b>init_db()</b> method of the object class will be called in order to create one.</p>
<p>Passing no arguments at all will simply fetch every &quot;Product&quot; object in the database.</p>

<pre>    $products = Product::Manager-&gt;get_products();
    foreach my $product (@$products)
    {
      print $product-&gt;name, &quot;\n&quot;;
    }
</pre>
<p>The return value is a reference to an array of &quot;Product&quot; objects. Now let's go to the other extreme.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; '%Hat' },
          id   =&gt; { ge =&gt; 7 },
          or   =&gt; 
          [
            price =&gt; 15.00,
            price =&gt; { lt =&gt; 10.00 },
          ],
        ],
        sort_by =&gt; 'name',
        limit   =&gt; 10,
        offset  =&gt; 50);
</pre>
<p>That call produces SQL that looks something like this:</p>

<pre>    SELECT id, name, price FROM products WHERE
      name LIKE '%Hat' AND
      id &gt;= 7 AND
      (price = 15.00 OR price &lt; 10.00)
    ORDER BY name
    LIMIT 10 OFFSET 50
</pre>
<p>Manager queries support nested boolean logic and several different kinds of comparison operators. For a full explanation of all the options, see the Rose::DB::Object::Manager documentation.</p>
<p>The iterator method takes the same kinds of arguments, but returns an iterator that will fetch the objects from the database one at a time.</p>

<pre>    $iterator = Product::Manager-&gt;get_products_iterator(...);
    while($product = $iterator-&gt;next)
    {
      print $product-&gt;id, ' ', $product-&gt;name, &quot;\n&quot;;
      $iterator-&gt;finish  if(...); # exit early?
    }
    print $iterator-&gt;total; # total iterated over
</pre>
<p>Note that this is a &quot;real&quot; iterator. Objects not iterated over are not fetched from the database at all.</p>
<p>Counting objects</p>
<p>Counting objects is straightforward. The get_products_count() method takes the same kinds of arguments as get_products() and get_products_iterator(). It returns the count.</p>

<pre>    $num_cheap_products = 
      Product::Manager-&gt;get_products_count(
        query =&gt; [ price =&gt; { lt =&gt; 1.00 } ]);
</pre>
<p>Deleting objects</p>
<p>The delete_products() method accepts the same kinds of &quot;query&quot; arguments as the manager methods described above, only it uses the parameter name &quot;where&quot; instead.</p>

<pre>    $num_rows_deleted =
      Product::Manager-&gt;delete_products(
        where =&gt;
        [
          id    =&gt; { ne =&gt; 123 },
          name  =&gt; { like =&gt; 'Wax%' },
        ]);
</pre>
<p>Updating objects</p>
<p>The update_products() method accepts the same kinds of arguments as the delete_products() method, plus a &quot;set&quot; parameter to specify the actual update information.</p>

<pre>    $num_rows_updated =
      Product::Manager-&gt;update_products(
        set =&gt;
        {
          price =&gt; 5.00,
        },
        where =&gt;
        [
          price =&gt; 4.99,
          id    =&gt; { gt =&gt; 100 },
        ]);
</pre>
<p><i>The end of the beginning</i></p>
<p>This section has covered the <i>bare minimum</i> usage and functionality of the Rose::DB::Object module distribution. Using these features alone, you can automate the basic CRUD operations (Create, Retrieve, Update, and Delete) for single or multiple objects. But it's almost a shame to stop at this point. There's a lot more that Rose::DB::Object can do for you. The &quot;sweet spot&quot; of effort vs. results is much farther along the curve.</p>
<p>In the next section, we will expand upon our &quot;Product&quot; class and tap more of Rose::DB::Object's features. But first...</p>
<p><i>A brief digression: database objects</i></p>
<p>The Rose::DB-derived database object used by each Rose::DB::Object-derived object is available via the db object attribute.</p>

<pre>    $p = Product-&gt;new(...);
    $db = $p-&gt;db; # My::DB object
</pre>
<p>You can read the Rose::DB documentation to explore the capabilities of these db objects. Most of the time, you won't have to be concerned about them. But it's sometime useful to deal with them directly.</p>
<p>The first thing to understand is where the database object comes from. If the db attribute doesn't exist, it is created by calling <b>init_db()</b>. The typical init_db() method simply builds a new database object and returns it. (See the Rose::DB tutorial for an explanation of the possible arguments to <b>new()</b>, and why there are none in the call below.)</p>

<pre>    package Product;
    ...
    sub init_db { My::DB-&gt;new }
</pre>
<p>This means that each &quot;Product&quot; object will have its own &quot;My::DB&quot; object, and therefore (in the absence of modules like Apache::DBI) its own connection to the database.</p>
<p>If this not what you want, you can make init_db() return the same &quot;My::DB&quot; object to every &quot;Product&quot; object. This will make it harder to ensure that the database handle will be closed when all &quot;Product&quot; objects go out of scope, but that may not be important for your application. The easiest way to do this is to call new_or_cached instead of new.</p>

<pre>    package Product;
    ...
    sub init_db { My::DB-&gt;new_or_cached }
</pre>
<p>Since init_db() is only called if a &quot;Product&quot; object does not already have a db object, another way to share a single &quot;My::DB&quot; object with several &quot;Product&quot; objects is to do so explicitly, either by pre-creating the &quot;My::DB&quot; object:</p>

<pre>    $db = My::DB-&gt;new; # will share this db with the Products below
    $p1 = Product-&gt;new(db =&gt; $db, ...);
    $p2 = Product-&gt;new(db =&gt; $db, ...);
    $p3 = Product-&gt;new(db =&gt; $db, ...);
</pre>
<p>or by letting one of the &quot;Product&quot; objects provide the db for the rest.</p>

<pre>    $p1 = Product-&gt;new(...);
    $p2 = Product-&gt;new(db =&gt; $p1-&gt;db, ...); # use $p1's db
    $p3 = Product-&gt;new(db =&gt; $p1-&gt;db, ...); # use $p1's db
</pre>
<p>A note for mod_perl users: when using Apache::DBI, even if each &quot;Product&quot; has its own &quot;My::DB&quot; object, remember that they will all share a single underlying DBI database handle. That is, each Rose::DB-derived object of a given type and domain will eventually call DBI's <b>connect()</b> method with the same arguments, and therefore return the same, cached database handle when running under Apache::DBI. The default cache implementation underlying the new_or_cached method is also mod_perl-aware and will cooperate with Apache::DBI.</p>
<p>Here's an example where sharing a database object is important: creating several &quot;Product&quot; objects in a single transaction.</p>

<pre>    $db = My::DB-&gt;new;
    $db-&gt;begin_work; # Start transaction
    # Use this $db with each product object
    $p1 = Product-&gt;new(name =&gt; 'Bike', db =&gt; $db);
    $p1-&gt;save;
    $p2 = Product-&gt;new(name =&gt; 'Sled', db =&gt; $db);
    $p2-&gt;save;
    $p3 = Product-&gt;new(name =&gt; 'Kite', db =&gt; $db);
    $p3-&gt;save;
    if(...) # Now either commit them all or roll them all back
    {
      $db-&gt;commit;
    }
    else
    {
      $db-&gt;rollback;    
    }
</pre>
<p>Cross-database migration is another important use for explicitly shared db objects. Here's how to move a product from a production database to an archive database.</p>

<pre>    $production_db = My::DB-&gt;new('production');
    $archive_db    = My::DB-&gt;new('archive');
    # Load bike from production database
    $p = Product-&gt;new(name =&gt; 'Bike', db =&gt; $production_db);
    $p-&gt;load;
    # Save the bike into the archive database
    $p-&gt;db($archive_db);
    $p-&gt;save(insert =&gt; 1); # force an insert instead of an update
    # Delete the bike from the production database
    $p-&gt;db($production_db);
    $p-&gt;delete;
</pre> <h3>Mainstream usage</h3>
<p>Let's imagine that the &quot;products&quot; table has expanded. It now looks like this.</p>

<pre>    CREATE TABLE products
    (
      id      SERIAL NOT NULL PRIMARY KEY,
      name    VARCHAR(255) NOT NULL,
      price   DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      status  VARCHAR(128) NOT NULL DEFAULT 'inactive' 
                CHECK(status IN ('inactive', 'active', 'defunct')),
      date_created  TIMESTAMP NOT NULL DEFAULT NOW(),
      release_date  TIMESTAMP,
      UNIQUE(name)
    );
</pre>
<p>We could do a straightforward expansion of the &quot;Product&quot; class as designed in the previous section.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [ qw(id name price status date_created release_date) ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
    );
</pre>
<p>But now we're faced with a few problems. First, while the &quot;status&quot; column only accepts a few pre-defined values, our &quot;Product&quot; object will gladly accept any status value. But maybe that's okay because the database will reject invalid values, causing an exception will be thrown when the object is saved.</p>
<p>The date/time fields are more troubling. What is the format of a valid value for a TIMESTAMP column in PostgreSQL? Consulting the PostgreSQL documentation will yield the answer, I suppose. But now all the code that uses &quot;Product&quot; objects has to be sure to format the &quot;date_created&quot; and &quot;release_date&quot; values accordingly. That's even more difficult if some of those values come from external sources, such as a web form.</p>
<p>Worse, what if we decide to change databases in the future? We'd have to hunt down every single place where a &quot;date_created&quot; or &quot;release_date&quot; value is set and then modify the formatting to match whatever format the new database wants. Oh, and we'll have to look that up too. Blah.</p>
<p>Finally, what about all those default values? The &quot;price&quot; column already had a default value, but now two more columns also have defaults. True, the database will take care of this when a row is inserted, but now the Perl object is diverging more and more from the database representation.</p>
<p>Let's solve all of these problems. If we more accurately describe the columns, Rose::DB::Object will do the rest.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'products',
      columns =&gt;
      [
        id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
        price =&gt; 
        {
          type      =&gt; 'decimal',
          precision =&gt; 10,
          scale     =&gt; 2,
          not_null  =&gt; 1,
          default   =&gt; 0.00 
        },
        status =&gt; 
        {
          type     =&gt; 'varchar', 
          length   =&gt; 128,
          not_null =&gt; 1, 
          default  =&gt; 'inactive', 
          check_in =&gt; [ 'inactive', 'active', 'defunct' ],
        },
        date_created =&gt; { type =&gt; 'timestamp', not_null =&gt; 1, 
                          default =&gt; 'now()' },
        release_date =&gt; { type =&gt; 'timestamp' },
      ],
      unique_key =&gt; 'name',
      
      allow_inline_column_values =&gt; 1,
    );
</pre>
<p>Before examining what new functionality this new class gives us, there are a few things to note about the definition. First, the primary key is no longer specified with the <b>primary_key_columns()</b> method. Instead, the &quot;id&quot; column has its &quot;primary_key&quot; attribute set to a true value in its description.</p>
<p>Second, note the default value for the &quot;date_created&quot; column. It's a string containing a call to the PL/SQL function now(), which can actually only be run within the database. But thanks to the allow_inline_column_values attribute being set to a true value, Rose::DB::Object will pass the string &quot;<b>now()</b>&quot; through to the database as-is.</p>
<p>In the case of &quot;creation date&quot; columns like this, it's often better to let the database provide the value as close as possible to the very moment the row is created. On the other hand, this will mean that any newly created &quot;Product&quot; object will have a &quot;strange&quot; value for that column (the string &quot;<b>now()</b>&quot;) until/unless it is re-loaded from the database. It's a trade-off.</p>
<p>Let's see the new &quot;Product&quot; class in action. The defaults work as expected.</p>

<pre>    $p = Product-&gt;new;
    print $p-&gt;status; # 'inactive'
    print $p-&gt;price;  # 0.00
</pre>
<p>The &quot;status&quot; method now restricts its input, throwing an exception if the input is invalid.</p>

<pre>    $p-&gt;status('nonesuch'); # Boom!  Invalid status: 'nonesuch'
</pre>
<p>The timestamp columns now accept any value that Rose::DateTime::Util's <b>parse_date()</b> method can understand.</p>

<pre>    $p-&gt;release_date('2005-01-22 18:00:57');
    $p-&gt;release_date('12/24/1980 10am');
</pre>
<p>See the Rose::DateTime::Util documentation for a full list of acceptable formats.</p>
<p>Inside a &quot;Product&quot; object, date/time information is stored in DateTime objects.</p>

<pre>    $dt = $p-&gt;release_date; # DateTime object
</pre>
<p>Since DateTime objects can be modified in-place, doing a formerly thorny task like date math is now trivial.</p>

<pre>    $p-&gt;release_date-&gt;add(days =&gt; 1);
</pre>
<p>The release_date() method also accepts a DateTime object as an input, of course:</p>

<pre>    $p-&gt;release_date(DateTime-&gt;new(...));
</pre>
<p>There are even a few convenience functions triggered by passing a name/value pair.</p>

<pre>    # Thursday, December 25th 1980 at 10:00:00 AM
    print $p-&gt;release_date(format =&gt; '%A, %B %E %Y at %t');
    # Clone the DateTime object, truncate the clone, and return it
    $month_start = $p-&gt;release_date(truncate =&gt; 'month');
    print $month_start-&gt;strftime('%Y-%m-%d'); # 1980-12-01
</pre>
<p>Conveniently, Rose::DB::Object::Manager queries can also use any values that the corresponding column methods will accept. For example, here's a query that filters on the &quot;release_date&quot; column using a DateTime object.</p>

<pre>    $last_week = DateTime-&gt;now-&gt;subtract(weeks =&gt; 1);
    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          release_date =&gt; { lt =&gt; $last_week },
        ],
        sort_by =&gt; 'release_date');
</pre>
<p>The upshot is that you no longer have to be concerned about the details of the date/time format(s) understood by the underlying database. You're also free to use DateTime objects as a convenient interchange format in your code.</p>
<p>This ability isn't just limited to date/time columns. Any data type that requires special formatting in the database, and/or is more conveniently dealt with as a more &quot;rich&quot; value on the Perl side of the fence is fair game for this treatment.</p>
<p>Some other examples include the bitfield column type, which is represented by a Bit::Vector object on the Perl side, and the boolean column type which evaluates the &quot;truth&quot; of its arguments and coerces the value accordingly. In all cases, column values are automatically formatted as required by the native column data types in the database.</p>
<p>In some circumstances, Rose::DB::Object can even &quot;fake&quot; a data type for use with a database that does not natively support it. For example, the array column type is natively supported by PostgreSQL, but it will also work with MySQL using a VARCHAR column as a stand-in.</p>
<p>Finally, if you're concerned about the performance implications of &quot;inflating&quot; column values from strings and numbers into (relatively) large objects, rest assured that such inflation is only done as needed. For example, an object with ten date/time columns can be loaded, modified, and saved without ever creating a single DateTime object, provided that none of the date/time columns were among those whose values were modified.</p>
<p>Put another way, the methods that service the columns have an awareness of the producer and consumer of their data. When data is coming from the database, the column methods accept it as-is. When data is being sent to the database, it is formatted appropriately, if necessary. If a column value was not modified since it was loaded from the database, then the value that was loaded is simply returned as-is. In this way, data can make a round-trip without ever being inflated, deflated, or formatted.</p>
<p>This behavior is not a requirement of all column methods, but it is a recommended practice--one followed by all the column classes that are part of the Rose::DB::Object distribution.</p> <h3>Auto-initialization and the convention manager</h3>
<p>The &quot;Product&quot; class set up in the previous section is useful, but it also takes significantly more typing to set up. Over the long term, it's still a clear win. On the other hand, a lot of the details in the column descriptions are already known by the database: column types, default values, maximum lengths, etc. It would be handy if we could ask the database for this information instead of looking it up and typing it in manually.</p>
<p>This process of interrogating the database in order to extract metadata is called &quot;auto-initialization.&quot; There's an entire section of the Rose::DB::Object::Metadata documentation dedicated to the topic. The executive summary is that auto-initialization saves work in the short-run, but with some long-term costs. Read the friendly manual for the details. For the purposes of this tutorial, I will simply demonstrate the features, culminating in the suggested best practice.</p>
<p>Let's start by applying auto-initialization to the &quot;Product&quot; class.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;table('products');
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
</pre>
<p>Believe it or not, that class is equivalent to the previous incarnation, right down to the details of the columns and the unique key. As long as the table is specified, Rose::DB::Object will dig all the rest of the information out of the database. Handy!</p>
<p>In fact, that class can be shortened even further with the help of the convention manager.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
</pre>
<p>Now even the table is left unspecified. How does Rose::DB::Object know what to do in this case? Why, by convention, of course. The default convention manager dictates that class names are singular and TitleCased, and their corresponding table names are lowercase and plural. Thus, the omitted table name in the &quot;Product&quot; class is, by convention, assumed to be named &quot;products&quot;.</p>
<p>Like auto-initialization, the convention manager is handy, but may also present some maintenance issues. I tend to favor a more explicitly approach, but I can also imagine scenarios where the convention manager is a good fit.</p>
<p>Keep in mind that customized convention managers are possible, allowing individual organizations or projects to define their own conventions. You can read all about it in the Rose::DB::Object::ConventionManager documentation.</p>
<p>Anyway, back to auto-initialization. Yes, <b>auto_initialize()</b> will dig out all sorts of interesting and important information for you. Unfortunately, it will dig that information out <i>every single time the class is loaded</i>. Worse, this class will fail to load at all if a database connection is not immediately available.</p>
<p>Auto-initialization seems like something that is best done only once, with the results being saved in a more conventional form. That's just what Rose::DB::Object::Metadata's code generation functions are designed to do. The &quot;perl_*&quot; family of methods can generate snippets of Perl code, or even entire classes, based on the results of the auto-initialization process. They'll even honor some basic code formatting directives.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;table('products');
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
    print __PACKAGE__-&gt;meta-&gt;perl_class_definition(indent =&gt; 2,
                                                   braces =&gt; 'bsd');
</pre>
<p>Here's the output of that print statement. A few long lines were manually wrapped, but it's otherwise unmodified.</p>

<pre>  package Product;
  use strict;
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    columns =&gt;
    [
      id           =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name         =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      price        =&gt; { type =&gt; 'numeric', default =&gt; '0.00', 
                        not_null =&gt; 1, precision =&gt; 10, scale =&gt; 2 },
      vendor_id    =&gt; { type =&gt; 'integer' },
      status       =&gt; { type =&gt; 'varchar', default =&gt; 'inactive', 
                        length =&gt; 128, not_null =&gt; 1 },
      date_created =&gt; { type =&gt; 'timestamp', default =&gt; 'now()', 
                        not_null =&gt; 1 },
      release_date =&gt; { type =&gt; 'timestamp' },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_keys =&gt; [ 'name' ],
    allow_inline_column_values =&gt; 1,
  );
  1;
</pre>
<p>Copy and paste that output back into the &quot;Product.pm&quot; file and you're in business.</p>
<p>The door is open to further automation through scripts that call the methods demonstrated above. Although it's my inclination to work towards a static, explicit type of class definition, the tools are there for those who prefer a more dynamic approach.</p> <h3>Foreign keys</h3>
<p>When a column in one table references a row in another table, the referring table is said to have a &quot;foreign key.&quot; As with primary and unique keys, Rose::DB::Object supports foreign keys made up of more than one column.</p>
<p>In the context of Rose::DB::Object, a foreign key is a database-supported construct that ensures that any non-null value in a foreign key column actually refers to an existing row in the foreign table. Databases that enforce this constraint are said to support &quot;referential integrity.&quot; Foreign keys are only applicable to Rose::DB::Object-derived classes when the underlying database supports &quot;native&quot; foreign keys and enforces referential integrity.</p>
<p>While it's possible to define foreign keys in a Rose::DB::Object-derived class even if there is no support for them in the database, this is considered bad practice. If you're just trying to express some sort of relationship between two tables, there's a more appropriate way to do so. (More on that in the next section.)</p>
<p>Let's add a foreign key to the &quot;products&quot; table. First, we'll need to create the table that the foreign key will reference.</p>

<pre>    CREATE TABLE vendors
    (
      id    SERIAL NOT NULL PRIMARY KEY,
      name  VARCHAR(255) NOT NULL,
      UNIQUE(name)
    );
</pre>
<p>When dealing with any kind of inter-table relationship, Rose::DB::Object requires a Rose::DB::Object-derived class fronting each participating table. So we need a class for the &quot;vendors&quot; table.</p>

<pre>    package Vendor;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'vendors',
      columns =&gt;
      [
        id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      ],
      unique_key =&gt; 'name',
    );
</pre>
<p>Now we'll add the foreign key to our ever-growing &quot;products&quot; table.</p>

<pre>    CREATE TABLE products
    (
      id      SERIAL NOT NULL PRIMARY KEY,
      name    VARCHAR(255) NOT NULL,
      price   DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      vendor_id  INT REFERENCES vendors (id),
      status  VARCHAR(128) NOT NULL DEFAULT 'inactive' 
                CHECK(status IN ('inactive', 'active', 'defunct')),
      date_created  TIMESTAMP NOT NULL DEFAULT NOW(),
      release_date  TIMESTAMP,
      UNIQUE(name)
    );
</pre>
<p>Finally, here's how the foreign key definition looks in the Perl class.</p>

<pre>    package Product;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'products',
      columns =&gt;
      [
        id           =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
        name         =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
        price        =&gt; { type =&gt; 'numeric', default =&gt; '0.00', 
                          not_null =&gt; 1, precision =&gt; 10, scale =&gt; 2 },
        vendor_id    =&gt; { type =&gt; 'integer' },
        status       =&gt; { type =&gt; 'varchar', default =&gt; 'inactive', 
                          length =&gt; 128, not_null =&gt; 1 },
        date_created =&gt; { type =&gt; 'timestamp', default =&gt; 'now()', 
                          not_null =&gt; 1 },
        release_date =&gt; { type =&gt; 'timestamp' },
      ],
      primary_key_columns =&gt; [ 'id' ],
      unique_keys =&gt; [ 'name' ],
      allow_inline_column_values =&gt; 1,
      foreign_keys =&gt;
      [
        vendor =&gt;
        {
          class       =&gt; 'Vendor',
          key_columns =&gt; { vendor_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>Note that a &quot;vendor_id&quot; column is added to the column list. This needs to be done independently of any foreign key definition. It's a new column, so it needs to be in the column list. There's nothing more to it than that.</p>
<p>There's also the foreign key definition itself. The name/hashref-value pair passed to the <b>foreign_keys()</b> method is (roughly) shorthand for this.</p>

<pre>    Rose::DB::Object::Metadata::ForeignKey-&gt;new(
      name        =&gt; 'vendor',
      class       =&gt; 'Vendor',
      key_columns =&gt; { vendor_id =&gt; 'id' });
</pre>
<p>In other words, &quot;vendor&quot; is the name of the foreign key, and the rest of the information is used to set attributes on the foreign key object. You could, in fact, construct your own foreign key objects and pass them to <b>foreign_keys()</b> (or <b>add_foreign_keys()</b>, etc.) but that would require even more typing.</p>
<p>Going in the other direction, since our class and column names match up with what the convention manager expects, we could actually shorten the foreign key setup code to this.</p>

<pre>    foreign_keys =&gt; [ 'vendor' ],
</pre>
<p>Given only a foreign key name, the convention manager will derive the &quot;Vendor&quot; class name and will find the &quot;vendor_id&quot; column in the &quot;Product&quot; class and match it up to the primary key of the &quot;vendors&quot; table. As with most things in Rose::DB::Object class setup, you can be as explicit or as terse as you feel comfortable with, depending on how closely you conform to the expected conventions.</p>
<p>So, what does this new &quot;vendor&quot; foreign key do for us? Let's add some data and see. Imagine the following two objects.</p>

<pre>    $v = Vendor-&gt;new(name =&gt; 'Acme')-&gt;save;
    $p = Product-&gt;new(name =&gt; 'Kite')-&gt;save;
</pre>
<p>Note the use of the idiomatic way to create and then save an object in &quot;one step.&quot; This is possible because both the new and save methods return the object itself. Anyway, let's link the two objects. One way to do it is to set the column values directly.</p>

<pre>    $p-&gt;vendor_id($v-&gt;id);
    $p-&gt;save;
</pre>
<p>To use this technique, we must know which columns link to which other columns, of course. But it works. We can see this by calling the method named after the foreign key itself: vendor().</p>

<pre>    $v = $p-&gt;vendor; # Vendor object
    print $v-&gt;name;  # &quot;Acme&quot;
</pre>
<p>The vendor() method can be used to link the two objects as well. Let's start over and try it that way:</p>

<pre>    $v = Vendor-&gt;new(name =&gt; 'Smith')-&gt;save;
    $p = Product-&gt;new(name =&gt; 'Knife')-&gt;save;
    $p-&gt;vendor($v);
    $p-&gt;save;    
    print $p-&gt;vendor-&gt;name; # &quot;Smith&quot;
</pre>
<p>Remember that there is no column named &quot;vendor&quot; in the &quot;products&quot; table. There is a &quot;vendor_id&quot; column, which has its own vendor_id() get/set method that accepts and returns an integer value, but that's not what we're doing in the example above. Instead, we're calling the vendor() method, which accepts and returns an entire &quot;Vendor&quot; object.</p>
<p>The vendor() method actually accepts several different kinds of arguments, all of which it inflates into &quot;Vendor&quot; objects. An already-formed &quot;Vendor&quot; object was passed above, but other formats are possible. Imagine a new product also made by Smith.</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Rope')-&gt;save;
    $p-&gt;vendor(name =&gt; 'Smith');
    $p-&gt;save;
</pre>
<p>Here the arguments passed to the vendor() method are name/value pairs which will be used to construct the appropriate &quot;Vendor&quot; object. Since &quot;name&quot; is a unique key in the &quot;vendors&quot; table, the &quot;Vendor&quot; class can look up the existing vendor named &quot;Smith&quot; and assign it to the &quot;Rope&quot; product.</p>
<p>If no vendor named &quot;Smith&quot; existed, one would have been created when the product was saved. In this case, the save process would take place within a transaction (assuming the database supports transactions) to ensure that both the product and vendor are created successfully, or neither is.</p>
<p>The name/value pairs can also be provided in a reference to a hash.</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Rope')-&gt;save;
    $p-&gt;vendor({ name =&gt; 'Smith' });
    $p-&gt;save;
</pre>
<p>Here's yet another argument format. Imagine that the &quot;Acme&quot; vendor id is 1.</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Crate')-&gt;save;
    $p-&gt;vendor(1);
    $p-&gt;save;
    print $p-&gt;vendor-&gt;name; # &quot;Acme&quot;
</pre>
<p>Like the name/value pair argument format, a primary key value will be used to construct the appropriate object. (This only works if the foreign table has a single-column primary key, of course.) And like before, if such an object doesn't exist, it will be created. But in this case, if no existing vendor object had an &quot;id&quot; of 1, the attempt to create one would have failed because the &quot;name&quot; column of the inserted row would have been null.</p>
<p>To summarize, the foreign key method can take arguments in these forms.</p>
<ul> <li>An object of the appropriate class.</li> <li>Name/value pairs used to construct such an object.</li> <li>A reference to a hash containing name/value pairs used to construct such an object.</li> <li>A primary key value (but only if the foreign table has a single-column primary key).</li>
</ul>
<p>In each case, the foreign object will be added to the database it if does not already exist there. This all happens when the &quot;parent&quot; (&quot;Product&quot;) object is saved. Until then, nothing is stored in the database.</p>
<p>There's also another method created in response to the foreign key definition. This one allows the foreign object to be deleted from the database.</p>

<pre>    print $p-&gt;vendor-&gt;name; # &quot;Acme&quot;
    $p-&gt;delete_vendor();
    $p-&gt;save; # The &quot;Acme&quot; vendor is deleted from the vendors table
</pre>
<p>Again, the actual database modification takes place when the parent object is saved. Note that this operation will fail if any other rows in the &quot;products&quot; table still reference the Acme vendor. And again, since this all takes place within a transaction (where supported), the entire operation will fail or succeed as a single unit.</p>
<p>Finally, if we want to simply disassociate a product from its vendor, we can simply set the vendor to undef.</p>

<pre>    $p-&gt;vendor(undef); # This product has no vendor
    $p-&gt;save;
</pre>
<p>Setting the &quot;vendor_id&quot; column directly has the same effect, of course.</p>

<pre>    $p-&gt;vendor_id(undef); # set vendor_id = NULL
    $p-&gt;save;
</pre>
<p>Before moving on to the next section, here's a brief note about auto-initialization and foreign keys. Since foreign keys are a construct of the database itself, the auto-initialization process can actually discover them and create the appropriate foreign key metadata.</p>
<p>Since all of the column and table names are still in sync with the expected conventions, the &quot;Product&quot; class can still be defined like this:</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
</pre>
<p>while retaining all of the abilities demonstrated above.</p>
<p>The <b>perl_class_definition()</b> method will produce the appropriate foreign key definitions, as expected.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;auto_initialize;
    print __PACKAGE__-&gt;meta-&gt;perl_class_definition(indent =&gt; 2,
                                                   braces =&gt; 'bsd');
</pre>
<p>Here's the output.</p>

<pre>  package Product;  
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'products',
    columns =&gt;
    [
      id           =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name         =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      price        =&gt; { type =&gt; 'numeric', default =&gt; '0.00', 
                        not_null =&gt; 1, precision =&gt; 10, scale =&gt; 2 },
      vendor_id    =&gt; { type =&gt; 'integer' },
      status       =&gt; { type =&gt; 'varchar', default =&gt; 'inactive', 
                        length =&gt; 128, not_null =&gt; 1 },
      date_created =&gt; { type =&gt; 'timestamp', default =&gt; 'now()', 
                        not_null =&gt; 1 },
      release_date =&gt; { type =&gt; 'timestamp' },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_keys =&gt; [ 'name' ],
    allow_inline_column_values =&gt; 1,
    foreign_keys =&gt;
    [
      vendor =&gt;
      {
        class       =&gt; 'Vendor',
        key_columns =&gt; { vendor_id =&gt; 'id' },
      },
    ],
  );
  1;
</pre> <h3>Relationships</h3>
<p><i>One-to-one and many-to-one relationships</i></p>
<p>Foreign keys are a database-native representation of a specific kind of inter-table relationship. This concept can be further generalized to encompass other kinds of relationships as well. But before we delve into that, let's consider the kind of relationship that a foreign key represents.</p>
<p>In the product and vendor example in the previous section, each product has one vendor. (Actually it can have zero or one vendor, since the &quot;vendor_id&quot; column allows NULL values. But for now, we'll leave that aside.)</p>
<p>When viewed in terms of the participating tables, things look slightly different. Earlier, we established that several products can have the same vendor. So the inter-table relationship is actually this: many rows from the &quot;products&quot; table may refer to one row from the &quot;vendors&quot; table.</p>
<p>Rose::DB::Object describes inter-table relationships from the perspective of a given table by using the cardinality of the &quot;local&quot; table (&quot;products&quot;) followed by the cardinality of the &quot;remote&quot; table (&quot;vendors&quot;). The foreign key in the &quot;products&quot; table (and &quot;Product&quot; class) therefore represents a &quot;<b>many to one</b>&quot; relationship.</p>
<p>If the relationship were different and each vendor was only allowed to have a single product, then the relationship would be &quot;one to one.&quot; Given only the foreign key definition as it exists in the database, it's not possible to determine whether the relationship is &quot;many to one&quot; or &quot;one to one.&quot; The default is &quot;many to one&quot; because that's the less restrictive choice.</p>
<p>To override the default, a relationship type string can be included in the foreign key description.</p>

<pre>    foreign_keys =&gt;
    [
      vendor =&gt;
      {
        class       =&gt; 'Vendor',
        key_columns =&gt; { vendor_id =&gt; 'id' },
        relationship_type =&gt; 'one to one',
      },
    ],
</pre>
<p>(The &quot;relationship_type&quot; parameter may be shortened to &quot;rel_type&quot;, if desired.)</p>
<p>Rose::DB::Object generalizes all inter-table relationships using a family of aptly named relationship objects. Each inherits from the Rose::DB::Object::Metadata::Relationship base class.</p>
<p>Even foreign keys are included under the umbrella of this concept. When foreign key metadata is added to a Rose::DB::Object-derived class, a corresponding &quot;many to one&quot; or &quot;one to one&quot; relationship is actually added as well. This relationship is simply a proxy for the foreign key. It exists so that the set of relationship objects encompasses all relationships, even those that correspond to foreign keys in the database. This makes iterating over all relationships in a class a simple affair.</p>

<pre>    foreach my $rel (Product-&gt;meta-&gt;relationships)
    {
      print $rel-&gt;name, ': ', $rel-&gt;type, &quot;\n&quot;;
    }
</pre>
<p>For the &quot;Product&quot; class, the output is:</p>

<pre>    vendor: many to one
</pre>
<p>Given the two possible cardinalities, &quot;many&quot; and &quot;one&quot;, it's easy to come up with a list of all possible inter-table relationships. Here they are, listed with their corresponding relationship object classes.</p>

<pre>    one to one   - Rose::DB::Object::Metadata::Relationship::OneToOne
    one to many  - Rose::DB::Object::Metadata::Relationship::OneToMany
    many to one  - Rose::DB::Object::Metadata::Relationship::ManyToOne
    many to many - Rose::DB::Object::Metadata::Relationship::ManyToMany
</pre>
<p>We've already seen that &quot;one to one&quot; and &quot;many to one&quot; relationships can be represented by foreign keys in the database, but that's not a requirement. It's perfectly possible to have either of those two kinds of relationships in a database that has no native support for foreign keys. (MySQL using the MyISAM storage engine is a common example.)</p>
<p>If you find yourself using such a database, there's no reason to lie to your Perl classes by adding foreign key metadata. Instead, simply add a relationship.</p>
<p>Here's an example of our &quot;Product&quot; class as it might exist on a database that does not support foreign keys. (The &quot;Product&quot; class is getting larger now, so previously established portions may be omitted from now on.)</p>

<pre>    package Product;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [... ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
      relationships =&gt;
      [
        vendor =&gt;
        {
          type       =&gt; 'many to one',
          class      =&gt; 'Vendor',
          column_map =&gt; { vendor_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>They syntax and semantics are similar to those described for foreign keys. The only slight differences are the names and types of parameters accepted by relationship objects.</p>
<p>In the example above, a &quot;many to one&quot; relationship named &quot;vendor&quot; is set up. As demonstrated before, this definition can be reduced much further, allowing the convention manager to fill in the details. But unlike the case with the foreign key definition, where only the name was supplied, we must provide the relationship type as well.</p>

<pre>    relationships =&gt; [ vendor =&gt; { type =&gt; 'many to one' } ],
</pre>
<p>There's an even more convenient shorthand for that:</p>

<pre>    relationships =&gt; [ vendor =&gt; 'many to one' ],
</pre>
<p>(Again, this all depends on naming the tables, classes, and columns in accordance with the expectations of the convention manager.) The resulting vendor() and delete_vendor() methods behave exactly the same as the methods created on behalf of the foreign key definition.</p>
<p><i>One-to-many relationships</i></p>
<p>Now let's explore the other two relationship types. We'll start with &quot;one to many&quot; by adding region-specific pricing to our products. First, we'll need a &quot;prices&quot; table.</p>

<pre>    CREATE TABLE prices
    (
      id          SERIAL NOT NULL PRIMARY KEY,
      product_id  INT NOT NULL REFERENCES products (id),
      region      CHAR(2) NOT NULL DEFAULT 'US',
      price       DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      UNIQUE(product_id, region)
    );
</pre>
<p>This table needs a corresponding Rose::DB::Object-derived class, of course.</p>

<pre>    package Price;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'prices',
      columns =&gt;
      [
        id         =&gt; { type =&gt; 'serial', not_null =&gt; 1 },
        product_id =&gt; { type =&gt; 'int', not_null =&gt; 1 },
        region     =&gt; { type =&gt; 'char', length =&gt; 2, not_null =&gt; 1 },
        price =&gt; 
        {
          type      =&gt; 'decimal',
          precision =&gt; 10,
          scale     =&gt; 2,
          not_null  =&gt; 1,
          default   =&gt; 0.00 
        },
      ],
      primary_key_columns =&gt; [ 'id' ],
      unique_key =&gt; [ 'product_id', 'region' ],
      foreign_keys =&gt;
      [
        product =&gt;
        {
          class       =&gt; 'Product',
          key_columns =&gt; { product_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>The &quot;price&quot; column can be removed from the &quot;products&quot; table.</p>

<pre>    ALTER TABLE products DROP COLUMN price;
</pre>
<p>Finally, the &quot;Product&quot; class needs to be modified to reference the &quot;prices&quot; table.</p>

<pre>    package Product;  
    use base 'My::DB::Object';
    use Price;
    use Vendor;
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table      =&gt; 'products',
      columns    =&gt; [ ... ],
      pk_columns =&gt; 'id',
      unique_key =&gt; 'name',
      foreign_keys =&gt;
      [
        vendor =&gt;
        {
          class       =&gt; 'Vendor',
          key_columns =&gt; { vendor_id =&gt; 'id' },
        },
      ],
      relationships =&gt;
      [
        prices =&gt;
        {
          type       =&gt; 'one to many',
          class      =&gt; 'Price',
          column_map =&gt; { id =&gt; 'product_id' },
        },
      ],
    );
</pre>
<p>Note that both the column map for the &quot;one to many&quot; relationship and the key columns for the foreign key connect &quot;local&quot; columns to &quot;foreign&quot; columns.</p>
<p>The &quot;vendor_id&quot; column in the local table (&quot;products&quot;) is connected to the &quot;id&quot; column in the foreign table (&quot;vendors&quot;):</p>

<pre>    vendor =&gt;
    {
      key_columns =&gt; { vendor_id =&gt; 'id' },
      ...
    }
</pre>
<p>The &quot;id&quot; column in the local table (&quot;products&quot;) is connected to the &quot;product_id&quot; column in the foreign table (&quot;prices&quot;):</p>

<pre>    prices =&gt;
    {
      column_map =&gt; { id =&gt; 'product_id' },
      ...
    }
</pre>
<p>This is all from the perspective of the class in which the definitions appear. Note that things are reversed in the &quot;Price&quot; class.</p>

<pre>    package Price;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      ...
      foreign_keys =&gt;
      [
        product =&gt;
        {
          class       =&gt; 'Product',
          key_columns =&gt; { product_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>Here, the &quot;product_id&quot; column in the local table (&quot;prices&quot;) is connected to the &quot;id&quot; column in the foreign table (&quot;products&quot;).</p>
<p>The methods created by &quot;... to many&quot; relationships behave much like their &quot;... to one&quot; and foreign key counterparts. The main difference is that lists or references to arrays of the previously described argument formats are also acceptable, while name/value pairs outside of a hashref are not.</p>
<p>Here's a list of argument types accepted by &quot;many to one&quot; methods like &quot;prices&quot;.</p>
<ul> <li>A list or reference to an array of objects of the appropriate class.</li> <li>A list or reference to an array of hash references containing name/value pairs used to construct such objects.</li> <li>A list or reference to an array of primary key values (but only if the foreign table has a single-column primary key).</li>
</ul>
<p>Setting a new list of prices will delete all the old prices. As with foreign keys, any actual database modification happens when the parent object is saved. Here are some examples.</p>

<pre>    $p = Product-&gt;new(name =&gt; 'Kite');
    $p-&gt;prices({ price =&gt; 1.23, region =&gt; 'US' },
               { price =&gt; 4.56, region =&gt; 'UK' });
    $p-&gt;save; # database is modified here
    # US: 1.23, UK: 4.56
    print join(', ', map { $_-&gt;region . ': ' . $_-&gt;price } $p-&gt;prices);
</pre>
<p>New prices can be added without deleting and resetting the entire list:</p>

<pre>    # Add two prices to the existing list
    $p-&gt;add_prices({ price =&gt; 7.89, region =&gt; 'DE' },
                   { price =&gt; 1.11, region =&gt; 'JP' });
    $p-&gt;save; # database is modified here
</pre>
<p>Passing a reference to an empty array will cause all the prices to be deleted:</p>

<pre>    $p-&gt;prices([]); # delete all prices associated with this product
    $p-&gt;save;       # database is modified here
</pre>
<p><i>Cascading delete</i></p>
<p>Deleting a product now becomes slightly more interesting. The naive approach fails.</p>

<pre>    $p-&gt;delete; # Fatal error!
    # DBD::Pg::st execute failed: ERROR:  update or delete on &quot;products&quot;
    # violates foreign key constraint &quot;prices_product_id_fkey&quot; on
    # &quot;prices&quot;
    # DETAIL:  Key (id)=(12345) is still referenced from table &quot;prices&quot;.
</pre>
<p>Since rows in the &quot;prices&quot; table now link to rows in the &quot;products&quot; table, a product cannot be deleted until all of the prices that refer to it are also deleted. There are a few ways to deal with this.</p>
<p>The best solution is to add a trigger to the &quot;products&quot; table itself in the database that makes sure to delete any associated prices before deleting a product. This change will allow the naive approach shown above to work correctly.</p>
<p>A less robust solution is necessary if your database does not support triggers. One such solution is to manually delete the prices before deleting the product. This can be done in several ways. The prices can be deleted directly, like this.</p>

<pre>    foreach my $price ($p-&gt;prices)
    {
      $price-&gt;delete; # Delete all associated prices
    }
    $p-&gt;delete; # Now it's safe to delete the product
</pre>
<p>The list of prices for the product can also be set to an empty list, which will have the effect of deleting all associated prices when the product is saved.</p>

<pre>    $p-&gt;prices([]);
    $p-&gt;save;   # All associated prices deleted here
    $p-&gt;delete; # Now it's safe to delete the product
</pre>
<p>Finally, the <b>delete()</b> method can actually automate this process, and do it all inside a transaction as well.</p>

<pre>    $p-&gt;delete(cascade =&gt; 1); # Delete all associated rows too
</pre>
<p>Again, the recommended approach is to use triggers inside the database itself. But if necessary, these other approaches will work too.</p>
<p><i>Many-to-many relationships</i></p>
<p>The final relationship type is the most complex. In a &quot;many to many&quot; relationship, a single row in table A may be related to multiple rows in table B, while a single row in table B may also be related to multiple rows in table A. (Confused? A concrete example will follow shortly.)</p>
<p>This kind of relationship involves three tables instead of just two. The &quot;local&quot; and &quot;foreign&quot; tables, familiar from the other relationship types described above, still exist, but now there's a third table that connects rows from those two tables. This third table is called the &quot;mapping table,&quot; and the Rose::DB::Object-derived class that fronts it is called the &quot;map class.&quot;</p>
<p>Let's add such a relationship to our growing family of classes. Imagine that each product may come in several colors. Right away, both the &quot;one to one&quot; and &quot;many to one&quot; relationship types are eliminated since they can only provide a single color for any given product.</p>
<p>But wait, isn't a &quot;one to many&quot; relationship suitable? After all, one product may have many colors. Unfortunately, such a relationship is wasteful in this case. Let's see why. Imagine a &quot;colors&quot; table like this.</p>

<pre>    CREATE TABLE colors
    (
      id            SERIAL NOT NULL PRIMARY KEY,
      name          VARCHAR(255) NOT NULL,
      product_id    INT NOT NULL REFERENCES products (id)
    );
</pre>
<p>Here's a simple &quot;Color&quot; class to front it.</p>

<pre>    package Color;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table =&gt; 'colors',
      columns =&gt;
      [
        id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
        product_id =&gt; { type =&gt; 'int', not_null =&gt; 1 },
      ],
      foreign_keys =&gt;
      [
        product =&gt;
        {
          class       =&gt; 'Product',
          key_columns =&gt; { product_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>Finally, let's add the &quot;one to many&quot; relationship to the &quot;Product&quot; class.</p>

<pre>    package Product;
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      ...
      relationships =&gt;
      [
        colors =&gt;
        {
          type       =&gt; 'one to many',
          class      =&gt; 'Color',
          column_map =&gt; { id =&gt; 'product_id' },
        },
        ...
      ],
    );
</pre>
<p>It works as expected.</p>

<pre>    $p1 = Product-&gt;new(id     =&gt; 10, 
                       name   =&gt; 'Sled', 
                       colors =&gt; 
                       [ 
                         { name =&gt; 'red'   }, 
                         { name =&gt; 'green' },
                       ]);
    $p1-&gt;save;
    $p2 = Product-&gt;new(id     =&gt; 20, 
                       name   =&gt; 'Kite', 
                       colors =&gt; 
                       [ 
                         { name =&gt; 'blue'  }, 
                         { name =&gt; 'green' }, 
                         { name =&gt; 'red'   }, 
                       ]);
    $p2-&gt;save;
</pre>
<p>But now look at the contents of the &quot;colors&quot; table in the database.</p>

<pre>    mydb=# select * from colors;
     id | name  | product_id 
    ----+-------+------------
      1 | red   |         10
      2 | green |         10
      3 | blue  |         20
      4 | green |         20
      5 | red   |         20
</pre>
<p>Notice that the colors &quot;green&quot; and &quot;red&quot; appear twice. Now imagine that there are 50,000 products. What are the odds that there will be more than a few colors in common among them?</p>
<p>This is a poor database design. To fix it, we must recognize that colors will be shared among products, since the set of possible colors is relatively small compared to the set of possible products. One product may have many colors, but one color may also belong to many products. And there you have it: a textbook &quot;many to many&quot; relationship.</p>
<p>Let's redesign this relationship in &quot;many to many&quot; form, starting with a new version of the &quot;colors&quot; table.</p>

<pre>    CREATE TABLE colors
    (
      id    SERIAL NOT NULL PRIMARY KEY,
      name  VARCHAR(255) NOT NULL,
      UNIQUE(name)
    );
</pre>
<p>Since each color will now appear only once in this table, we can make the &quot;name&quot; column a unique key.</p>
<p>Here's the new &quot;Color&quot; class.</p>

<pre>    package Color;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table   =&gt; 'colors',
      columns =&gt;
      [
        id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
        name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      ],
      unique_key =&gt; 'name',
    );
</pre>
<p>Since the &quot;colors&quot; table no longer has a foreign key that points to the &quot;products&quot; table, we need some way to connect the two tables: a mapping table.</p>

<pre>    CREATE TABLE product_color_map
    (
      product_id  INT NOT NULL REFERENCES products (id),
      color_id    INT NOT NULL REFERENCES colors (id),
      PRIMARY KEY(product_id, color_id)
    );
</pre>
<p>Note that there's no reason for a separate primary key column in this table. We'll use a two-column primary key instead.</p>
<p>Here's the map class.</p>

<pre>    package ProductColorMap;  
    use base 'My::DB::Object';
    __PACKAGE__-&gt;meta-&gt;setup
    (
      table   =&gt; 'product_color_map',
      columns =&gt;
      [
        product_id =&gt; { type =&gt; 'int', not_null =&gt; 1 },
        color_id   =&gt; { type =&gt; 'int', not_null =&gt; 1 },
      ],
      primary_key_columns =&gt; [ 'product_id', 'color_id' ],
      foreign_keys =&gt;
      [
        product =&gt;
        {
          class       =&gt; 'Product',
          key_columns =&gt; { product_id =&gt; 'id' },
        },
        color =&gt;
        {
          class       =&gt; 'Color',
          key_columns =&gt; { color_id =&gt; 'id' },
        },
      ],
    );
</pre>
<p>It's important that the map class have either a foreign key or a &quot;many to one&quot; relationship pointing to each of the tables that it maps between. In this case, there are two foreign keys.</p>
<p>Finally, here's the &quot;many to many&quot; relationship definition in the &quot;Product&quot; class.</p>

<pre>    package Product;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      ...
      relationships =&gt;
      [
        colors =&gt;
        {
          type      =&gt; 'many to many',
          map_class =&gt; 'ProductColorMap'
          map_from  =&gt; 'product',
          map_to    =&gt; 'color',
        },
        ...
      ],
    );
</pre>
<p>Note that only the map class needs to be &quot;use&quot;d in the &quot;Product&quot; class. The relationship definition specifies the name of the map class, and (optionally) the names of the foreign keys or &quot;many to one&quot; relationships in the map class that connect the two tables.</p>
<p>In most cases, these two parameters (&quot;map_from&quot; and &quot;map_to&quot;) are unnecessary. Rose::DB::Object will figure out what to do given only the map class, so long as there's no ambiguity in the mapping table.</p>
<p>In this case, there is no ambiguity, so the relationship definition can be shortened to this.</p>

<pre>    use Product;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      relationships =&gt;
      [
        colors =&gt;
        {
          type      =&gt; 'many to many',
          map_class =&gt; 'ProductColorMap'
        },
      ],
      ...
    );
</pre>
<p>In fact, since the map table is named according to the default conventions, it can be shortened even further.</p>

<pre>    use Product;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      relationships =&gt;
      [
        colors =&gt; { type =&gt; 'many to many' },
        ...
      ],
      ...
    );
</pre>
<p>And further still:</p>

<pre>    use Product;
    ...
    __PACKAGE__-&gt;meta-&gt;setup
    (
      relationships =&gt;
      [
        colors =&gt; 'many to many',
        ...
      ],
      ...
    );
</pre>
<p>(Classes can be shortened even more absurdly when auto-initialization is combined with the convention manager. See the convention manager documentation for an example.)</p>
<p>Now let's revisit the example code.</p>

<pre>    $p1 = Product-&gt;new(id     =&gt; 10, 
                       name   =&gt; 'Sled', 
                       colors =&gt; 
                       [ 
                         { name =&gt; 'red'   }, 
                         { name =&gt; 'green' } 
                       ]);
    $p1-&gt;save;
    $p2 = Product-&gt;new(id     =&gt; 20, 
                       name   =&gt; 'Kite', 
                       colors =&gt; 
                       [ 
                         { name =&gt; 'blue'  }, 
                         { name =&gt; 'green' }, 
                         { name =&gt; 'red'   }, 
                       ]);
    $p2-&gt;save;
</pre>
<p>The code works as expected, but the database now looks much nicer.</p>

<pre>    mydb=# select * from colors;
     id | name  
    ----+-------
      1 | red
      2 | green
      3 | blue
    mydb=# select * from product_color_map; 
     product_id | color_id 
    ------------+----------
             10 |        1
             10 |        2
             20 |        3
             20 |        2
             20 |        1
</pre>
<p>Each color appears only once, and the mapping table handles all the connections between the &quot;colors&quot; and &quot;products&quot; tables.</p>
<p>The &quot;many to many&quot; &quot;colors&quot; method works much like the &quot;one to many&quot; &quot;prices&quot; method described earlier. The valid argument formats are the same.</p>
<ul> <li>A list or reference to an array of objects of the appropriate class.</li> <li>A list or reference to an array of hash references containing name/value pairs used to construct such objects.</li> <li>A list or reference to an array of primary key values (but only if the foreign table has a single-column primary key).</li>
</ul>
<p>The database modification behavior is also the same, with changes happening when the &quot;parent&quot; object is saved.</p>

<pre>    $p = Product-&gt;new(id =&gt; 123)-&gt;load;
    $p-&gt;colors({ name =&gt; 'green' },
               { name =&gt; 'blue'  });
    $p-&gt;save; # database is modified here
</pre>
<p>Setting the list of colors replaces the old list, but in the case of a &quot;many to many&quot; relationship, only the map records are deleted.</p>

<pre>    $p = Product-&gt;new(id =&gt; 123)-&gt;load;
    $p-&gt;colors({ name =&gt; 'pink'   },
               { name =&gt; 'orange' });
    # Delete old rows in the mapping table and create new ones
    $p-&gt;save;
</pre>
<p>New colors can be added without deleting and resetting the entire list:</p>

<pre>    # Add two colors to the existing list
    $p-&gt;add_colors({ name =&gt; 'gray' },
                   { name =&gt; 'red'  });
    $p-&gt;save; # database is modified here
</pre>
<p>Passing a reference to an empty array will remove all colors associated with a particular product by deleting all the mapping table entries.</p>

<pre>    $p-&gt;colors([]);
    $p-&gt;save; # all mapping table entries for this product deleted here
</pre>
<p>Finally, the same caveats described earlier about deleting products that have associated prices apply to colors as well. Again, I recommend using a trigger in the database to handle this, but Rose::DB::Object's cascading delete feature will work in a pinch.</p>

<pre>    # Delete all associated rows in the prices table, plus any
    # rows in the product_color_map table, before deleting the
    # row in the products table.
    $p-&gt;delete(cascade =&gt; 1);
</pre>
<p><i>Relationship code summary</i></p>
<p>To summarize this exploration of inter-table relationships, here's a terse summary of the current state of our Perl classes, and the associated database tables.</p>
<p>For the sake of brevity, I've chosen to use the shorter versions of the foreign key and relationship definitions in the Perl classes shown below. Just remember that this only works when your tables, columns, and classes are named according to the expected conventions.</p>
<p>First, the database schema.</p>

<pre>    CREATE TABLE vendors
    (
      id    SERIAL NOT NULL PRIMARY KEY,
      name  VARCHAR(255) NOT NULL,
      UNIQUE(name)
    );
    CREATE TABLE products
    (
      id      SERIAL NOT NULL PRIMARY KEY,
      name    VARCHAR(255) NOT NULL,
      vendor_id  INT REFERENCES vendors (id),
      status  VARCHAR(128) NOT NULL DEFAULT 'inactive' 
                CHECK(status IN ('inactive', 'active', 'defunct')),
      date_created  TIMESTAMP NOT NULL DEFAULT NOW(),
      release_date  TIMESTAMP,
      UNIQUE(name)
    );
    CREATE TABLE prices
    (
      id          SERIAL NOT NULL PRIMARY KEY,
      product_id  INT NOT NULL REFERENCES products (id),
      region      CHAR(2) NOT NULL DEFAULT 'US',
      price       DECIMAL(10,2) NOT NULL DEFAULT 0.00,
      UNIQUE(product_id, region)
    );
    CREATE TABLE colors
    (
      id    SERIAL NOT NULL PRIMARY KEY,
      name  VARCHAR(255) NOT NULL,
      UNIQUE(name)
    );
    CREATE TABLE product_color_map
    (
      product_id  INT NOT NULL REFERENCES products (id),
      color_id    INT NOT NULL REFERENCES colors (id),
      PRIMARY KEY(product_id, color_id)
    );
</pre>
<p>Now the Perl classes. Remember that these must each be in their own &quot;.pm&quot; files, despite appearing in one contiguous code snippet below.</p>

<pre>  package Vendor;
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'vendors',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
    ],
    unique_key =&gt; 'name',
  );
  1;
  package Product;
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'products',
    columns =&gt;
    [
      id           =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name         =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      vendor_id    =&gt; { type =&gt; 'int' },
      status       =&gt; { type =&gt; 'varchar', default =&gt; 'inactive', 
                        length =&gt; 128, not_null =&gt; 1 },
      date_created =&gt; { type =&gt; 'timestamp', not_null =&gt; 1, 
                        default =&gt; 'now()' },
      release_date =&gt; { type =&gt; 'timestamp' },
    ]
    primary_key_columns =&gt; 'id',
    unique_key =&gt; 'name',
    allow_inline_column_values =&gt; 1,
    relationships =&gt;
    [
      prices =&gt; 'one to many',
      colors =&gt; 'many to many',
    ]
  );
  1;
  package Price;
  use Product;
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'prices',
    columns =&gt;
    [
      id         =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
      product_id =&gt; { type =&gt; 'int', not_null =&gt; 1 },
      region     =&gt; { type =&gt; 'char', length =&gt; 2, not_null =&gt; 1 },
      price =&gt; 
      {
        type      =&gt; 'decimal',
        precision =&gt; 10,
        scale     =&gt; 2,
        not_null  =&gt; 1,
        default   =&gt; 0.00 
      },
    ],
    unique_key  =&gt; [ 'product_id', 'region' ],
    foreign_key =&gt; [ 'product' ],
  );
  1;
  package Color;  
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'colors',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'serial', primary_key =&gt; 1, not_null =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
    ],
    unique_key =&gt; 'name',
  );
  1;
  package ProductColorMap;  
  use base 'My::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'product_color_map',
    columns =&gt;
    [
      product_id =&gt; { type =&gt; 'int', not_null =&gt; 1 },
      color_id   =&gt; { type =&gt; 'int', not_null =&gt; 1 },
    ],
    pk_columns   =&gt; [ 'product_id', 'color_id' ],
    foreign_keys =&gt; [ 'product', 'color' ],
  );
   1;
</pre> <h3>The loader</h3>
<p>If the code above still looks like too much work to you, try letting Rose::DB::Object::Loader do it all for you. Given the database schema shown above, the suite of associated Perl classes could have been created automatically with a single method call.</p>

<pre>    $loader = 
      Rose::DB::Object::Loader-&gt;new(db =&gt; Rose::DB-&gt;new,
                                    class_prefix =&gt; 'My::');
    $loader-&gt;make_classes;
</pre>
<p>If you want to see what the loader did for you, catch the return value of the make_classes method (which will be a list of class names) and then ask each class to print its perl equivalent.</p>

<pre>    @classes = $loader-&gt;make_classes;
    foreach my $class (@classes)
    {
      if($class-&gt;isa('Rose::DB::Object'))
      {
        print $class-&gt;meta-&gt;perl_class_definition(braces =&gt; 'bsd',
                                                  indent =&gt; 2), &quot;\n&quot;;
      }
      else # Rose::DB::Object::Manager subclasses
      {
        print $class-&gt;perl_class_definition, &quot;\n&quot;;
      }
    }
</pre>
<p>You can also ask the loader to make actual Perl modules (that is, a set of actual *.pm files in the file system) by calling the aptly named make_modules method.</p>
<p>The code created by the loader is shown below. Compare it to the manually created Perl code shown above and you'll see that it's nearly identical. Again, careful table name choices really help here. Do what the convention manager expects (or write your own convention manager subclass that does what <i>you</i> expect) and automation like this can work very well.</p>

<pre>  package My::Color;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'colors',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_keys =&gt; [ 'name' ],
    relationships =&gt;
    [
      products =&gt; 
      {
        column_map    =&gt; { color_id =&gt; 'id' },
        foreign_class =&gt; 'My::Product',
        map_class     =&gt; 'My::ProductColorMap',
        map_from      =&gt; 'color',
        map_to        =&gt; 'product',
        type          =&gt; 'many to many',
      },
    ],
  );
  1;
  package My::Color::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::Color;
  sub object_class { 'My::Color' }
  __PACKAGE__-&gt;make_manager_methods('colors');
  1;
  package My::Price;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'prices',
    columns =&gt;
    [
      id         =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      product_id =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      region     =&gt; { type =&gt; 'character', default =&gt; 'US', length =&gt; 2, 
                       not_null =&gt; 1 },
      price      =&gt; { type =&gt; 'numeric', default =&gt; '0.00', not_null =&gt; 1,
                      precision =&gt; 10, scale =&gt; 2 },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_key =&gt; [ 'product_id', 'region' ],
    foreign_keys =&gt;
    [
      product =&gt; 
      {
        class =&gt; 'My::Product',
        key_columns =&gt; 
        {
          product_id =&gt; 'id',
        },
      },
    ],
  );
  1;
  package My::Price::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::Price;
  sub object_class { 'My::Price' }
  __PACKAGE__-&gt;make_manager_methods('prices');
  1;
  package My::ProductColorMap;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'product_color_map',
    columns =&gt;
    [
      product_id =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      color_id   =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
    ],
    primary_key_columns =&gt; [ 'product_id', 'color_id' ],
    foreign_keys =&gt;
    [
      color =&gt; 
      {
        class =&gt; 'My::Color',
        key_columns =&gt; 
        {
          color_id =&gt; 'id',
        },
      },
      product =&gt; 
      {
        class =&gt; 'My::Product',
        key_columns =&gt; 
        {
          product_id =&gt; 'id',
        },
      },
    ],
  );
  1;
  package My::ProductColorMap::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::ProductColorMap;
  sub object_class { 'My::ProductColorMap' }
  __PACKAGE__-&gt;make_manager_methods('product_color_map');
  1;
  package My::ProductColor;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'product_colors',
    columns =&gt;
    [
      id         =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      product_id =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      color_code =&gt; { type =&gt; 'character', length =&gt; 3, not_null =&gt; 1 },
    ],
    primary_key_columns =&gt; [ 'id' ],
  );
  1;
  package My::ProductColor::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::ProductColor;
  sub object_class { 'My::ProductColor' }
  __PACKAGE__-&gt;make_manager_methods('product_colors');
  1;
  package My::Product;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'products',
    columns =&gt;
    [
      id           =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name         =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
      price        =&gt; { type =&gt; 'numeric', default =&gt; '0.00', not_null =&gt; 1, 
                        precision =&gt; 10, scale =&gt; 2 },
      vendor_id    =&gt; { type =&gt; 'integer' },
      status       =&gt; { type =&gt; 'varchar', default =&gt; 'inactive', 
                        length =&gt; 128, not_null =&gt; 1 },
      date_created =&gt; { type =&gt; 'timestamp', default =&gt; 'now()', 
                        not_null =&gt; 1 },
      release_date =&gt; { type =&gt; 'timestamp' },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_keys =&gt; [ 'name' ],
    allow_inline_column_values =&gt; 1,
    foreign_keys =&gt;
    [
      vendor =&gt; 
      {
        class =&gt; 'My::Vendor',
        key_columns =&gt; 
        {
          vendor_id =&gt; 'id',
        },
      },
    ],
    relationships =&gt;
    [
      colors =&gt; 
      {
        column_map    =&gt; { product_id =&gt; 'id' },
        foreign_class =&gt; 'My::Color',
        map_class     =&gt; 'My::ProductColorMap',
        map_from      =&gt; 'product',
        map_to        =&gt; 'color',
        type          =&gt; 'many to many',
      },
      prices =&gt; 
      {
        class       =&gt; 'My::Price',
        key_columns =&gt; { id =&gt; 'product_id' },
        type        =&gt; 'one to many',
      },
    ],
  );
  1;
  package My::Product::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::Product;
  sub object_class { 'My::Product' }
  __PACKAGE__-&gt;make_manager_methods('products');
  1;
  package My::Vendor;
  use strict;
  use base qw(My::DB::Object::Base1);
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'vendors',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'integer', not_null =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255, not_null =&gt; 1 },
    ],
    primary_key_columns =&gt; [ 'id' ],
    unique_keys =&gt; [ 'name' ],
    relationships =&gt;
    [
      products =&gt; 
      {
        class       =&gt; 'My::Product',
        key_columns =&gt; { id =&gt; 'vendor_id' },
        type        =&gt; 'one to many',
      },
    ],
  );
  1;
  package My::Vendor::Manager;
  use base qw(Rose::DB::Object::Manager);
  use My::Vendor;
  sub object_class { 'My::Vendor' }
  __PACKAGE__-&gt;make_manager_methods('vendors');
  1;
</pre> <h3>Auto-joins and other Manager features</h3>
<p>The &quot;Product::Manager&quot; class we created earlier is deceptively simple. Setting it up can actually be reduced to a one-liner, but it provides a rich set of features.</p>
<p>The basics demonstrated earlier cover most kinds of single-table SELECT statements. But as the &quot;Product&quot; class has become more complex, linking to other objects via foreign keys and other relationships, selecting rows from just the &quot;products&quot; table has become a lot less appealing. What good is it to retrieve hundreds of products in a single query when you then have to execute hundreds of individual queries to get the prices of those products?</p>
<p>This is what SQL JOINs were made for: selecting related rows from multiple tables simultaneously. Rose::DB::Object::Manager supports a two kinds of joins. The interface to this functionality is presented in terms of objects via the &quot;require_objects&quot; and &quot;with_objects&quot; parameters to the <b>get_objects()</b> method.</p>
<p>Both parameters expect a list of foreign key or relationship names. The &quot;require_objects&quot; parameters will use an &quot;inner join&quot; to fetch related objects, while the &quot;with_objects&quot; parameter will perform an &quot;outer join.&quot;</p>
<p>If you're unfamiliar with these terms, it's probably a good idea to learn about them from a good SQL book or web tutorial. But even if you've never written an SQL JOIN by hand, there's not much you need to understand in order to use your manager class effectively.</p>
<p>The rule of thumb is simple. When you want each and every object returned by your query to have a particular related object, then use the &quot;require_objects&quot; parameter. But if you do not want to exclude objects even if they do not have a particular related object attached to them yet, then use the &quot;with_objects&quot; parameter.</p>
<p>Sometimes, this decision is already made for you by the table structure. For example, let's modify the &quot;products&quot; table in order to require that every single product has a vendor. To do so, we'll change the &quot;vendor_id&quot; column definition from this:</p>

<pre>    vendor_id  INT REFERENCES vendors (id)
</pre>
<p>to this:</p>

<pre>    vendor_id  INT NOT NULL REFERENCES vendors (id)
</pre>
<p>Now it's impossible for a product to have a NULL &quot;vendor_id&quot;. And since our database enforces referential integrity, it's also impossible for the &quot;vendor_id&quot; column to have a value that does not refer to the &quot;id&quot; of an existing row in the &quot;vendors&quot; table.</p>
<p>While the &quot;with_objects&quot; parameter could technically be used to fetch &quot;Product&quot;s with their associated &quot;Vendor&quot; objects, it would be wasteful. (Outer joins are often less efficient than inner joins.) The table structure basically dictates that the &quot;require_objects&quot; parameter be used when fetching &quot;Product&quot;s with their &quot;Vendor&quot;s.</p>
<p>Here's how such a query could actually look.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ]
        require_objects =&gt; [ 'vendor' ],
        sort_by =&gt; 'name');
</pre>
<p>Recall that the name of the foreign key that connects a product to its vendor is &quot;vendor&quot;. Thus, the value of the &quot;require_objects&quot; parameter is a reference to an array containing this name.</p>
<p>Getting information about each product's vendor now no longer requires additional database queries.</p>

<pre>    foreach my $product (@$products)
    {
      # This does not hit the database at all
      print $product-&gt;vendor-&gt;name, &quot;\n&quot;;
    }
</pre>
<p>For the SQL-inclined, the actual query run looks something like this.</p>

<pre>    SELECT 
      t1.date_created,
      t1.id,
      t1.name,
      t1.release_date,
      t1.status,
      t1.vendor_id,
      t2.id,
      t2.name
    FROM
      products t1,
      vendors t2
    WHERE
      t1.id &gt;= 16 AND
      t1.name LIKE 'Kite%' AND
      t1.vendor_id = t2.id
    ORDER BY t1.name
</pre>
<p>As you can see, the query includes &quot;tN&quot; aliases for each table. This is important because columns in separate tables often have identical names. For example, both the &quot;products&quot; and the &quot;vendors&quot; tables have columns named &quot;id&quot; and &quot;name&quot;.</p>
<p>In the query, you'll notice that the &quot;name =&gt; { like =&gt; 'Kite%' }&quot; argument ended up filtering on the product name rather than the vendor name. This is intentional. Any unqualified column name that is ambiguous is considered to belong to the &quot;primary&quot; table (&quot;products&quot;, in this case).</p>
<p>The &quot;tN&quot; numbering is deterministic. The primary table is always &quot;t1&quot;, and secondary tables are assigned ascending numbers starting from there. You can find a full explanation of the numbering rules in the Rose::DB::Object::Manager documentation.</p>
<p>In the example above, if we wanted to filter and sort on the vendor name instead, we could do this.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          't2.name' =&gt; { like =&gt; 'Acm%' },
          id        =&gt; { gt =&gt; 15 },
        ]
        require_objects =&gt; [ 'vendor' ],
        sort_by =&gt; 't2.name');
</pre>
<p>But that's not the only option. There are several ways to disambiguate a query clause. The column name can also be qualified by prefixing it with a relationship name.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          'vendor.name' =&gt; { like =&gt; 'Acm%' },
          id            =&gt; { gt =&gt; 15 },
        ]
        require_objects =&gt; [ 'vendor' ],
        sort_by =&gt; 'vendor.name');
</pre>
<p>The actual table name itself can also be used (although I do not recommend this practice since you will have to change all such usage instances if you ever rename the table).</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          'vendors.name' =&gt; { like =&gt; 'Acm%' },
          id             =&gt; { gt =&gt; 15 },
        ]
        require_objects =&gt; [ 'vendor' ],
        sort_by =&gt; 'vendors.name');
</pre>
<p>Now let's see an example of the &quot;with_objects&quot; parameter in action. Each &quot;Product&quot; has zero or more &quot;Price&quot;s. Let's fetch products with all their associated prices. And remember that some of these products may have no prices at all.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ],
        with_objects =&gt; [ 'prices' ],
        sort_by =&gt; 'name');
</pre>
<p>Again, since the name of the &quot;one to many&quot; relationship that connects a product to its prices is &quot;prices&quot;, this is the value use in the &quot;with_objects&quot; parameter. The SQL looks something like this:</p>

<pre>    SELECT 
      t1.date_created,
      t1.id,
      t1.name,
      t1.release_date,
      t1.status,
      t1.vendor_id,
      t2.id,
      t2.price,
      t2.product_id,
      t2.region
    FROM
      products t1
      LEFT OUTER JOIN prices t2 ON(t1.id = t2.product_id)
    WHERE
      t1.id &gt; 15 AND
      t1.name LIKE 'Kite%'
    ORDER BY t1.name
</pre>
<p>Fetching products with both their vendors and prices (if any) is straightforward. Just use the &quot;require_objects&quot; parameter for the vendors and the &quot;with_objects&quot; parameter for the prices.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ],
        require_objects =&gt; [ 'vendor' ],
        with_objects    =&gt; [ 'prices' ],
        sort_by =&gt; 'name');
</pre>
<p>The resulting SQL is what you'd expect.</p>

<pre>     SELECT 
       t1.date_created,
       t1.id,
       t1.name,
       t1.release_date,
       t1.status,
       t1.vendor_id,
       t2.id,
       t2.price,
       t2.product_id,
       t2.region,
       t3.id,
       t3.name
     FROM
       products t1
       JOIN vendors t3 ON (t1.vendor_id = t3.id)
       LEFT OUTER JOIN prices t2 ON(t1.id = t2.product_id)
     WHERE
       t1.id &gt; 15 AND
       t1.name LIKE 'Kite%'      
     ORDER BY t1.name
</pre>
<p>Each &quot;Product&quot; also has zero or more &quot;Color&quot;s which are related to it through a mapping table (fronted by the &quot;ProductColorMap&quot; class, but we don't need to know that). The &quot;with_objects&quot; parameter can handle that as well.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ],
        with_objects =&gt; [ 'colors' ],
        sort_by =&gt; 'name');
</pre>
<p>The resulting SQL is a bit more complex.</p>

<pre>    SELECT 
      t1.date_created,
      t1.id,
      t1.name,
      t1.release_date,
      t1.status,
      t1.vendor_id,
      t3.id,
      t3.name
    FROM
      products t1
      LEFT OUTER JOIN product_color_map t2 ON(t2.product_id = t1.id)
      LEFT OUTER JOIN colors t3 ON(t2.color_id = t3.id)
    WHERE
      t1.id &gt; 15 AND
      t1.name LIKE 'Kite%'
</pre>
<p>Again, combinations are straightforward. Let's fetch products with their vendors and colors.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ],
        require_objects =&gt; [ 'vendor' ],
        with_objects    =&gt; [ 'colors' ],
        sort_by =&gt; 'name');
</pre>
<p>Now the SQL is starting to get a bit hairy.</p>

<pre>    SELECT 
      t1.id,
      t1.name,
      t1.vendor_id,
      t3.code,
      t3.name,
      t4.id,
      t4.name,
      t4.region_id
    FROM
      products t1
      JOIN vendors t4 ON (t1.vendor_id = t4.id)
      LEFT OUTER JOIN product_colors t2 ON (t2.product_id = t1.id)
      LEFT OUTER JOIN colors t3 ON (t2.color_code = t3.code)
    WHERE
      t1.id &gt; 15 AND
      t1.name LIKE 'Kite%'
</pre>
<p>Anyone who knows SQL well will recognize that there is a danger lurking when combining JOINs. Multiple joins that each fetch multiple rows can result in a geometric explosion of rows returned by the database. For example, the number of rows returned when fetching products with their associated prices and colors would be:</p>

<pre>    &lt;number of matching products&gt; x 
    &lt;number of prices for each product&gt; x 
    &lt;number of colors for each product&gt;
</pre>
<p>That number can get very large, very fast if products have many prices, colors, or both. (The last two terms in the multiplication maybe switched, depending on the order of the actual JOIN clauses, but the results are similar.) And the problem only gets worse as the number of objects related by &quot;... to many&quot; relationships increases.</p>
<p>That said, Rose::DB::Object::Manager does allow multiple objects related by &quot;... to many&quot; relationships to be fetched simultaneously. But it requires the developer to supply the &quot;multi_many_ok&quot; parameter with a true value as a form of confirmation. &quot;Yes, I know the risks, but I want to do it anyway.&quot;</p>
<p>As an example, let's try fetching products with their associated prices, colors, and vendors. To do so, we'll have to include the &quot;multi_many_ok&quot; parameter.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          name =&gt; { like =&gt; 'Kite%' },
          id   =&gt; { gt =&gt; 15 },
        ],
        require_objects =&gt; [ 'vendor' ],
        with_objects    =&gt; [ 'colors', 'prices' ],
        multi_many_ok   =&gt; 1,
        sort_by =&gt; 'name');
</pre>
<p>Here's the SQL.</p>

<pre>    SELECT 
      t1.id,
      t1.name,
      t1.vendor_id,
      t3.code,
      t3.name,
      t4.price_id,
      t4.product_id,
      t4.region,
      t4.price,
      t5.id,
      t5.name,
      t5.region_id
    FROM
      products t1
      JOIN vendors t5 ON (t1.vendor_id = t5.id)
      LEFT OUTER JOIN product_colors t2 ON (t2.product_id = t1.id)
      LEFT OUTER JOIN colors t3 ON (t2.color_code = t3.code)
      LEFT OUTER JOIN prices t4 ON (t1.id = t4.product_id)
    WHERE
      t1.id &gt; 15 AND
      t1.name LIKE 'Kite%'
    ORDER BY t1.name
</pre>
<p>It's questionable whether this five-way join will be faster than doing a four- or three-way join and then fetching the other information after the fact, with separate queries. It all depends on the number of rows expected to match. Only you know your data. You must choose the most efficient query that suits your needs.</p>
<p>Moving beyond even the example above, it's possible to chain foreign key or relationship names to an arbitrary depth. For example, imagine that each &quot;Vendor&quot; has a &quot;Region&quot; related to it by a foreign key named &quot;region&quot;. The following call will get region information for each product's vendor, filtering on the region name.</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        query =&gt;
        [
          'vendor.region.name' =&gt; 'UK',
          'name' =&gt; { like =&gt; 'Kite%' },
          'id'   =&gt; { gt =&gt; 15 },
        ],
        require_objects =&gt; [ 'vendor.region' ],
        with_objects    =&gt; [ 'colors', 'prices' ],
        multi_many_ok   =&gt; 1,
        sort_by =&gt; 'name');
</pre>
<p>The SQL would now look something like this.</p>

<pre>    SELECT 
      t1.id,
      t1.name,
      t1.vendor_id,
      t3.code,
      t3.name,
      t4.price_id,
      t4.product_id,
      t4.region,
      t4.price,
      t5.id,
      t5.name,
      t5.region_id,
      t6.id,
      t6.name
    FROM
      products t1
      JOIN (vendors t5 JOIN regions t6 ON (t5.region_id = t6.id))
        ON (t1.vendor_id = t5.id)
      LEFT OUTER JOIN product_colors t2 ON (t2.product_id = t1.id)
      LEFT OUTER JOIN colors t3 ON (t2.color_code = t3.code)
      LEFT OUTER JOIN prices t4 ON (t1.id = t4.product_id)
    WHERE
      t1.id &gt; 15 AND
      t1.name LIKE 'Kite%' AND
      t6.name = 'UK'
    ORDER BY t1.name
</pre>
<p>The same caveat about performance and the potential explosion of redundant data when JOINing across multiple &quot;... to many&quot; relationships also applies to the &quot;chained&quot; selectors demonstrated above--even more so, in fact, as the depth of the chain increases. That said, it's usually safe to go a few levels deep into &quot;... to one&quot; relationships when using the &quot;require_objects&quot; parameter.</p>
<p>Finally, it's also possible to load a single product with all of its associated foreign objects. The <b>load()</b> method accepts a &quot;with&quot; parameter that takes a list of foreign key and relationship names.</p>

<pre>    $product = Product-&gt;new(id =&gt; 1234);
    $product-&gt;load(with =&gt; [ 'vendor', 'colors', 'prices' ]);
</pre>
<p>The same &quot;multi many&quot; caveats apply, but the &quot;multi_many_ok&quot; parameter is not required in this case. The assumption is that a single object won't have too many related objects. But again, only you know your data, so be careful.</p> <h3>Wrap-up</h3>
<p>I hope you've learned something from this tutorial. Although it is by no means a complete tour of all of the features of Rose::DB::Object, it does hit most of the highlights. This tutorial will likely expand in the future, and a separate document describing the various ways that Rose::DB::Object can be extended is also planned. For now, there is a brief overview that was pulled from the Rose::DB::Object mailing list in the wiki.</p>
<p>https://github.com/siracusa/rose/wiki/Extending-Rose%3A%3ADB%3A%3AObject</p>
<p>See the support section below for more information on the mailing list.</p> <h2>DEVELOPMENT POLICY</h2>
<p>The Rose development policy applies to this, and all &quot;Rose::*&quot; modules. Please install Rose from CPAN and then run &quot;&quot;perldoc Rose&quot;&quot; for more information.</p> <h2>SUPPORT</h2>
<p>Any Rose::DB::Object questions or problems can be posted to the Rose::DB::Object mailing list. To subscribe to the list or view the archives, go here:</p>
<p>&lt;http://groups.google.com/group/rose-db-object&gt;</p>
<p>Although the mailing list is the preferred support mechanism, you can also email the author (see below) or file bugs using the CPAN bug tracking system:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Rose-DB-Object&gt;</p>
<p>There's also a wiki and other resources linked from the Rose project home page:</p>
<p>&lt;http://rosecode.org&gt;</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2007 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
