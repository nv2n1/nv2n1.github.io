---
title: "Rose::DB::Object::Manager(3)"
name: "rose-db-object-manager"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-manager/"
description: "Rose::DB::Object::Manager – Fetch multiple Rose::DB::Object-derived objects from the database using complex queries."
---

<p>Rose::DB::Object::Manager – Fetch multiple Rose::DB::Object-derived objects from the database using complex queries.</p> <h2>SYNOPSIS</h2>
<pre><code>  ##
  ## Given the following Rose::DB::Object-derived classes...
  ##
  package Category;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'categories',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
    ],
    unique_key =&gt; 'name',
  );
  ...
  package CodeName;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'code_names',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      product_id  =&gt; { type =&gt; 'int' },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      applied     =&gt; { type =&gt; 'date', not_null =&gt; 1 },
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
  ...
  package Product;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table   =&gt; 'products',
    columns =&gt;
    [
      id          =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name        =&gt; { type =&gt; 'varchar', length =&gt; 255 },
      description =&gt; { type =&gt; 'text' },
      category_id =&gt; { type =&gt; 'int' },
      region_num  =&gt; { type =&gt; 'int' },
      status =&gt; 
      {
        type      =&gt; 'varchar', 
        check_in  =&gt; [ 'active', 'inactive' ],
        default   =&gt; 'inactive',
      },
      start_date  =&gt; { type =&gt; 'datetime' },
      end_date    =&gt; { type =&gt; 'datetime' },
      date_created  =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },  
      last_modified =&gt; { type =&gt; 'timestamp', default =&gt; 'now' },
    ],
    unique_key =&gt; 'name',
    foreign_keys =&gt;
    [
      category =&gt;
      {
        class       =&gt; 'Category',
        key_columns =&gt;
        {
          category_id =&gt; 'id',
        }
      },
    ],
    relationships =&gt;
    [
      code_names =&gt;
      {
        type  =&gt; 'one to many',
        class =&gt; 'CodeName',
        column_map   =&gt; { id =&gt; 'product_id' },
        manager_args =&gt; 
        {
          sort_by =&gt; CodeName-&gt;meta-&gt;table . '.applied DESC',
        },
      },
    ],
  );
  ...
  ##
  ## Create a manager class
  ##
  package Product::Manager;
  use base 'Rose::DB::Object::Manager';
  sub object_class { 'Product' }
  __PACKAGE__-&gt;make_manager_methods('products');
  # The call above creates the methods shown below.  (The actual 
  # method bodies vary slightly, but this is the gist of it...)
  #
  # sub get_products
  # {
  #   shift-&gt;get_objects(@_, object_class =&gt; 'Product');
  # }
  #
  # sub get_products_iterator
  # {
  #   shift-&gt;get_objects_iterator(@_, object_class =&gt; 'Product');
  # }
  #
  # sub get_products_count
  # {
  #   shift-&gt;get_objects_count(@_, object_class =&gt; 'Product');
  # }
  #
  # sub update_products
  # {
  #   shift-&gt;update_objects(@_, object_class =&gt; 'Product');
  # }
  #
  # sub delete_products
  # {
  #   shift-&gt;delete_objects(@_, object_class =&gt; 'Product');
  # }
  ...
  ##
  ## Use the manager class
  ##
  #
  # Get a reference to an array of objects
  #
  $products = 
    Product::Manager-&gt;get_products
    (
      query =&gt;
      [
        category_id =&gt; [ 5, 7, 22 ],
        status      =&gt; 'active',
        start_date  =&gt; { lt =&gt; '15/12/2005 6:30 p.m.' },
        name        =&gt; { like =&gt; [ '%foo%', '%bar%' ] },
      ],
      sort_by =&gt; 'category_id, start_date DESC',
      limit   =&gt; 100,
      offset  =&gt; 80,
    );
  foreach my $product (@$products)
  {
    print $product-&gt;id, ' ', $product-&gt;name, "\n";
  }
  #
  # Get objects iterator
  #
  $iterator = 
    Product::Manager-&gt;get_products_iterator
    (
      query =&gt;
      [
        category_id =&gt; [ 5, 7, 22 ],
        status      =&gt; 'active',
        start_date  =&gt; { lt =&gt; '15/12/2005 6:30 p.m.' },
        name        =&gt; { like =&gt; [ '%foo%', '%bar%' ] },
      ],
      sort_by =&gt; 'category_id, start_date DESC',
      limit   =&gt; 100,
      offset  =&gt; 80,
    );
  while($product = $iterator-&gt;next)
  {
    print $product-&gt;id, ' ', $product-&gt;name, "\n";
  }
  print $iterator-&gt;total;
  #
  # Get objects count
  #
  $count =
    Product::Manager-&gt;get_products_count
    (
      query =&gt;
      [
        category_id =&gt; [ 5, 7, 22 ],
        status      =&gt; 'active',
        start_date  =&gt; { lt =&gt; '15/12/2005 6:30 p.m.' },
        name        =&gt; { like =&gt; [ '%foo%', '%bar%' ] },
      ],
    ); 
   die Product::Manager-&gt;error  unless(defined $count);
  print $count; # or Product::Manager-&gt;total()
  #
  # Get objects and sub-objects in a single query
  #
  $products = 
    Product::Manager-&gt;get_products
    (
      with_objects =&gt; [ 'category', 'code_names' ],
      query =&gt;
      [
        category_id =&gt; [ 5, 7, 22 ],
        status      =&gt; 'active',
        start_date  =&gt; { lt =&gt; '15/12/2005 6:30 p.m.' },
        # We need to disambiguate the "name" column below since it
        # appears in more than one table referenced by this query. 
        # When more than one table is queried, the tables have numbered
        # aliases starting from the "main" table ("products").  The
        # "products" table is t1, "categories" is t2, and "code_names"
        # is t3.  You can read more about automatic table aliasing in
        # the documentation for the get_objects() method below.
        #
        # "category.name" and "categories.name" would work too, since
        # table and relationship names are also valid prefixes.
        't2.name'   =&gt; { like =&gt; [ '%foo%', '%bar%' ] },
      ],
      sort_by =&gt; 'category_id, start_date DESC',
      limit   =&gt; 100,
      offset  =&gt; 80,
    );
  foreach my $product (@$products)
  {
    # The call to $product-&gt;category does not hit the database
    print $product-&gt;name, ': ', $product-&gt;category-&gt;name, "\n";
    # The call to $product-&gt;code_names does not hit the database
    foreach my $code_name ($product-&gt;code_names)
    {
      # This call doesn't hit the database either
      print $code_name-&gt;name, "\n";
    }
  }
  #
  # Update objects
  #
  $num_rows_updated =
    Product::Manager-&gt;update_products(
      set =&gt;
      {
        end_date   =&gt; DateTime-&gt;now,
        region_num =&gt; { sql =&gt; 'region_num * -1' }
        status     =&gt; 'defunct',
      },
      where =&gt;
      [
        start_date =&gt; { lt =&gt; '1/1/1980' },
        status     =&gt; [ 'active', 'pending' ],
      ]);
  #
  # Delete objects
  #
  $num_rows_deleted =
    Product::Manager-&gt;delete_products(
      where =&gt;
      [
        status  =&gt; [ 'stale', 'old' ],
        name    =&gt; { like =&gt; 'Wax%' },
        or =&gt;
        [
          start_date =&gt; { gt =&gt; '2008-12-30' },
          end_date   =&gt; { gt =&gt; 'now' },
        ],
      ]);</code></pre><h2>DESCRIPTION</h2>
<p>Rose::DB::Object::Manager is a base class for classes that select rows from tables fronted by Rose::DB::Object-derived classes. Each row in the table(s) queried is converted into the equivalent Rose::DB::Object-derived object.</p>
<p>Class methods are provided for fetching objects all at once, one at a time through the use of an iterator, or just getting the object count. Subclasses are expected to create syntactically pleasing wrappers for Rose::DB::Object::Manager class methods, either manually or with the make_manager_methods method. A very minimal example is shown in the synopsis above.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>dbi_prepare_cached [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not this class will use DBI's prepare_cached method by default (instead of the prepare method) when preparing SQL queries. The default value is false.</dd> 
<dt><b>default_limit_with_subselect [BOOL]</b></dt> 
<dd>Get or set a boolean value that determines whether or not this class will consider using a sub-query to express &quot;limit&quot;/&quot;offset&quot; constraints when fetching sub-objects related through one of the &quot;...-to-many&quot; relationship types. Not all databases support this syntax, and not all queries can use it even in supported databases. If this parameter is true, the feature will be used when possible, by default. The default value is true.</dd> 
<dt><b>default_manager_method_types [ LIST | ARRAYREF ]</b></dt> 
<dd>Get or set the default list of method types used by the make_manager_methods method. The default list is &quot;objects&quot;, &quot;iterator&quot;, &quot;count&quot;, &quot;delete&quot;, and &quot;update&quot;.</dd> 
<dt><b>default_nested_joins [BOOL]</b></dt> 
<dd>Get or set a boolean value that determines whether or not this class will consider using nested JOIN syntax when fetching related objects. Not all databases support this syntax, and not all queries can use it even in supported databases. If this parameter is true, the feature will be used when possible, by default. The default value is true.</dd> 
<dt><b>default_objects_per_page [NUM]</b></dt> 
<dd>Get or set the default number of items per page, as returned by the get_objects method when used with the &quot;page&quot; and/or &quot;per_page&quot; parameters. The default value is 20.</dd> 
<dt><b>delete_objects [ PARAMS | ARRAYREF | HASHREF ]</b></dt> 
<dd>Delete rows from a table fronted by a Rose::DB::Object-derived class based on PARAMS, where PARAMS are name/value pairs. Returns the number of rows deleted, or undef if there was an error. <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;where&quot; parameter.</p> <p>Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>all BOOL</b></dt> 
<dd>If set to a true value, this parameter indicates an explicit request to delete all rows from the table. If both the &quot;all&quot; and the &quot;where&quot; parameters are passed, a fatal error will occur.</dd> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to access the database. If omitted, one will be created by calling the init_db method of the object_class.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will delete the objects. If omitted, the default value is determined by the dbi_prepare_cached class method.</dd> 
<dt><b>object_class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object-derived class that fronts the table from which rows are to be deleted. This parameter is required; a fatal error will occur if it is omitted. Defaults to the value returned by the object_class class method.</dd> 
<dt><b>where ARRAYREF</b></dt> 
<dd>The query parameters, passed as a reference to an array of name/value pairs. These pairs are used to formulate the &quot;where&quot; clause of the SQL query that is used to delete the rows from the table. Arbitrarily nested boolean logic is supported. <p>For the complete list of valid parameter names and values, see the documentation for the &quot;query&quot; parameter of the build_select function in the Rose::DB::Object::QueryBuilder module.</p> <p>If this parameter is omitted, this method will refuse to delete all rows from the table and a fatal error will occur. To delete all rows from a table, you must pass the &quot;all&quot; parameter with a true value. If both the &quot;all&quot; and the &quot;where&quot; parameters are passed, a fatal error will occur.</p> </dd>
</dl> 
<dl> 
<dt><b>error</b></dt> 
<dd>Returns the text message associated with the last error, or false if there was no error.</dd> 
<dt><b>error_mode [MODE]</b></dt> 
<dd>Get or set the error mode for this class. The error mode determines what happens when a method of this class encounters an error. The default setting is &quot;fatal&quot;, which means that methods will croak if they encounter an error. <p><b>PLEASE NOTE:</b> The error return values described in the method documentation in the rest of this document are only relevant when the error mode is set to something &quot;non-fatal.&quot; In other words, if an error occurs, you'll never see any of those return values if the selected error mode dies or croaks or otherwise throws an exception when an error occurs.</p> <p>Valid values of MODE are:</p> </dd>
</dl> <dl> 
<dt>carp</dt> 
<dd>Call Carp::carp with the value of the object error as an argument.</dd> 
<dt>cluck</dt> 
<dd>Call Carp::cluck with the value of the object error as an argument.</dd> 
<dt>confess</dt> 
<dd>Call Carp::confess with the value of the object error as an argument.</dd> 
<dt>croak</dt> 
<dd>Call Carp::croak with the value of the object error as an argument.</dd> 
<dt>fatal</dt> 
<dd>An alias for the &quot;croak&quot; mode.</dd> 
<dt>return</dt> 
<dd>Return a value that indicates that an error has occurred, as described in the documentation for each method.</dd>
</dl> <p>In all cases, the class's &quot;error&quot; attribute will also contain the error message.</p> <dl> 
<dt><b>get_objects [ PARAMS | HASHREF | ARRAYREF ]</b></dt> 
<dd>Get Rose::DB::Object-derived objects based on PARAMS, where PARAMS are name/value pairs. Returns a reference to a (possibly empty) array, or undef if there was an error. <p>If the first argument is a reference to a hash or array, it is converted to a reference to an array (if necessary) and taken as the value of the &quot;query&quot; parameter.</p> <p>Each table that participates in the query will be aliased. Each alias is in the form &quot;tN&quot; where &quot;N&quot; is an ascending number starting with 1. The tables are numbered as follows.</p> </dd>
</dl> <ul> <li>The primary table is always &quot;t1&quot;</li> <li>The table(s) that correspond to each relationship or foreign key named in the &quot;with_objects&quot; parameter are numbered in order, starting with &quot;t2&quot;</li> <li>The table(s) that correspond to each relationship or foreign key named in the &quot;require_objects&quot; parameter are numbered in order, starting where the &quot;with_objects&quot; table aliases left off.</li>
</ul> <p>&quot;Many to many&quot; relationships have two corresponding tables, and therefore will use two &quot;tN&quot; numbers. All other supported of relationship types only have just one table and will therefore use a single &quot;tN&quot; number.</p>
<p>For example, imagine that the &quot;Product&quot; class shown in the synopsis also has a &quot;many to many&quot; relationship named &quot;colors.&quot; Now consider this call:</p>

<pre>    $products = 
      Product::Manager-&gt;get_products(
        require_objects =&gt; [ 'category' ],
        with_objects    =&gt; [ 'code_names', 'colors' ],
        multi_many_ok   =&gt; 1,
        query           =&gt; [ status =&gt; 'defunct' ],
        sort_by         =&gt; 't1.name');
</pre>
<p>The &quot;products&quot; table is &quot;t1&quot; since it's the primary table--the table behind the &quot;Product&quot; class that &quot;Product::Manager&quot; manages. Next, the &quot;with_objects&quot; tables are aliased. The &quot;code_names&quot; table is &quot;t2&quot;. Since &quot;colors&quot; is a &quot;many to many&quot; relationship, it gets two numbers: &quot;t3&quot; and &quot;t4&quot;. Finally, the &quot;require_objects&quot; tables are numbered: the table behind the foreign key &quot;category&quot; is &quot;t5&quot;. Here's an annotated version of the example above:</p>

<pre>    # Table aliases in the comments
    $products = 
      Product::Manager-&gt;get_products(
                           # t5
        require_objects =&gt; [ 'category' ],
                           # t2            t3, t4
        with_objects    =&gt; [ 'code_names', 'colors' ],
        multi_many_ok   =&gt; 1,
        query           =&gt; [ status =&gt; 'defunct' ],
        sort_by         =&gt; 't1.name'); # &quot;products&quot; is &quot;t1&quot;
</pre>
<p>Also note that the &quot;multi_many_ok&quot; parameter was used in order to suppress the warning that occurs when more than one &quot;... to many&quot; relationship is included in the combination of &quot;require_objects&quot; and &quot;with_objects&quot; (&quot;code_names&quot; (one to many) and &quot;colors&quot; (many to many) in this case). See the documentation for &quot;multi_many_ok&quot; below.</p>
<p>The &quot;tN&quot; table aliases are for convenience, and to isolate end-user code from the actual table names. Ideally, the actual table names should only exist in one place in the entire code base: in the class definitions for each Rose::DB::OBject-derived class.</p>
<p>That said, when using Rose::DB::Object::Manager, the actual table names can be used as well. But be aware that some databases don't like a mix of table aliases and real table names in some kinds of queries.</p>
<p>Valid parameters to get_objects are:</p>
<dl> 
<dt><b>allow_empty_lists BOOL</b></dt> 
<dd>If set to true, &quot;query&quot; parameters with empty lists as values are allowed. For example:  <pre>    @ids = (); # empty list
    Product::Manager-&gt;get_products(
      query =&gt;
      [
        id =&gt; \@ids,
        ...
      ]);
    </pre> <p>By default, passing an empty list as a value will cause a fatal error.</p> </dd> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to access the database. If omitted, one will be created by calling the init_db method of the &quot;object_class&quot;.</dd> 
<dt><b>debug BOOL</b></dt> 
<dd>If true, print the generated SQL to STDERR.</dd> 
<dt><b>distinct [ BOOL | ARRAYREF ]</b></dt> 
<dd>If set to any kind of true value, then the &quot;DISTINCT&quot; SQL keyword will be added to the &quot;SELECT&quot; statement. Specific values trigger the behaviors described below. <p>If set to a simple scalar value that is true, then only the columns in the primary table (&quot;t1&quot;) are fetched from the database.</p> <p>If set to a reference to an array of table names, &quot;tN&quot; table aliases, or relationship or foreign key names, then only the columns from the corresponding tables will be fetched. In the case of relationships that involve more than one table, only the &quot;most distant&quot; table is considered. (e.g., The map table is ignored in a &quot;many to many&quot; relationship.) Columns from the primary table (&quot;t1&quot;) are always selected, regardless of whether or not it appears in the list.</p> <p>This parameter conflicts with the &quot;fetch_only&quot; parameter in the case where both provide a list of table names or aliases. In this case, if the value of the &quot;distinct&quot; parameter is also reference to an array table names or aliases, then a fatal error will occur.</p> </dd> 
<dt><b>fetch_only ARRAYREF</b></dt> 
<dd>ARRAYREF should be a reference to an array of table names or &quot;tN&quot; table aliases. Only the columns from the corresponding tables will be fetched. In the case of relationships that involve more than one table, only the &quot;most distant&quot; table is considered. (e.g., The map table is ignored in a &quot;many to many&quot; relationship.) Columns from the primary table (&quot;t1&quot;) are always selected, regardless of whether or not it appears in the list. <p>This parameter conflicts with the &quot;distinct&quot; parameter in the case where both provide a list of table names or aliases. In this case, then a fatal error will occur.</p> </dd> 
<dt><b>for_update BOOL</b></dt> 
<dd>If true, this parameter is translated to be the equivalent of passing the lock parameter and setting the &quot;type&quot; to &quot;for update&quot;. For example, this:  <pre>    for_update =&gt; 1
    </pre> <p>is equivalent to this:</p>  <pre>    lock =&gt; { type =&gt; 'for update' }
    </pre> <p>See the lock parameter below for more information.</p> </dd> 
<dt><b>hints HASHREF</b></dt> 
<dd>A reference to a hash of hints that influence the SQL generated to fetch the objects. Hints are just &quot;suggestions&quot; and may be ignored, depending on the actual features of the database being queried. Use the debug parameter to see the generated SQL. Most of the current hints apply to MySQL only. See the relevant documentation for more details: <p>&lt;http://dev.mysql.com/doc/refman/5.0/en/select.html&gt;</p> <p>The hints hash is keyed by tN table aliases or relationship names. The value of each key is a reference to a hash of hint directives. In the absence of any key for &quot;t1&quot; or the name of the primary table, the entire hints hash is considered applicable to the primary table.</p> <p>Valid hint directives are:</p> </dd>
</dl> <dl> 
<dt><b>all_rows BOOL</b></dt> 
<dd>If true, direct the database to choose the query plan that returns all the records as quickly as possible.</dd> 
<dt><b>big_result BOOL</b></dt> 
<dd>If true, indicate to the database that the result set is expected to be big.</dd> 
<dt><b>buffer_result BOOL</b></dt> 
<dd>If true, force the result to be put into a temporary table.</dd> 
<dt><b>cache BOOL</b></dt> 
<dd>If true, ask the database to store the result in its query cache.</dd> 
<dt><b>calc_found_rows BOOL</b></dt> 
<dd>If true, ask the database to internally calculate the number of rows found, ignoring any limit or offset arguments.</dd> 
<dt><b>comment TEXT</b></dt> 
<dd>Add a comment after the &quot;SELECT&quot; keyword in the query. TEXT should <b>not</b> be surrounded by any comment delimiters. The appropriate delimiters will be added automatically.</dd> 
<dt><b>first_rows BOOL</b></dt> 
<dd>If true, direct the database to choose the query plan that returns the first result record as soon as possible.</dd> 
<dt><b>force_index [ INDEX | ARRAYREF ]</b></dt> 
<dd>Force the use of the named indexes, specified by an index name or a reference to an array of index names.</dd> 
<dt><b>high_priority BOOL</b></dt> 
<dd>If true, give this query higher priority.</dd> 
<dt><b>ignore_index [ INDEX | ARRAYREF ]</b></dt> 
<dd>Ignore the named indexes, specified by an index name or a reference to an array of index names.</dd> 
<dt><b>no_cache BOOL</b></dt> 
<dd>If true, ask the database not to store the result in its query cache.</dd> 
<dt><b>small_result BOOL</b></dt> 
<dd>If true, indicate to the database that the result set is expected to be small.</dd> 
<dt><b>straight_join BOOL</b></dt> 
<dd>If true, ask the database to join the tables in the order that they are listed in the &quot;FROM&quot; clause of the SQL statement.</dd> 
<dt><b>strict_ops BOOL</b></dt> 
<dd>If true, any comparison operator used in the &quot;query&quot; that is not listed in the Rose::DB::Object::QueryBuilder documentation will cause a fatal error. The default value is determined by the strict_ops class method.</dd> 
<dt><b>use_index [ INDEX | ARRAYREF ]</b></dt> 
<dd>Prefer to use the named indexes, specified by an index name or a reference to an array of index names.</dd>
</dl> 
<dl> 
<dt><b>inject_results BOOL</b></dt> 
<dd>If true, then the data returned from the database will be directly &quot;injected&quot; into the objects returned by this method, bypassing the constructor and column mutator methods for each object class. The default is false. This parameter is ignored (i.e., treated as if it were false) if the &quot;select&quot; parameter is passed. <p>This parameter is useful for situations where the performance of get_objects is limited by the speed at which Rose::DB::Object-derived objects can be created. It's safe to set this parameter to true only if the constructor and column mutator methods for all of the classes involved do not have any side-effects (or if it's is okay to bypass any side-effects).</p> <p>The default Rose::DB::Object constructor and the column mutator methods created by the column classes included in the Rose::DB::Object module distribution do not have any side-effects and should therefore be safe to use with this parameter.</p> </dd> 
<dt><b>limit NUM</b></dt> 
<dd>Return a maximum of NUM objects.</dd> 
<dt><b>limit_with_subselect BOOL</b></dt> 
<dd>This parameter controls whether or not this method will consider using a sub-query to express &quot;limit&quot;/&quot;offset&quot; constraints when fetching sub-objects related through one of the &quot;...-to-many&quot; relationship types. Not all databases support this syntax, and not all queries can use it even in supported databases. If this parameter is true, the feature will be used when possible. <p>The default value is determined by the default_limit_with_subselect class method.</p> </dd> 
<dt><b>lock [ TYPE | HASHREF ]</b></dt> 
<dd>Select the objects using some form of locking. These lock directives have database-specific behavior and not all directives are supported by all databases. Consult your database's documentation to find out more. Use the debug parameter to see the generated SQL. <p>The value should be a reference to a hash or a TYPE string, which is equivalent to setting the value of the &quot;type&quot; key in the hash reference form. For example, these are both equivalent:</p>  <pre>    lock =&gt; 'for update'
    lock =&gt; { type =&gt; 'for update' }
    </pre> <p>Valid hash keys are:</p> </dd>
</dl> <dl> 
<dt><b>columns ARRAYREF</b></dt> 
<dd>A reference to an array of column names to lock. The columns may be prefixed with their table name or their &quot;tN&quot; alias (e.g., &quot;mytable.mycol&quot; or &quot;t2.mycol&quot;) or left unadorned if they are not ambiguous. References to scalars will be de-referenced and used as-is, included literally in the SQL locking clause.</dd> 
<dt><b>nowait BOOL</b></dt> 
<dd>If true, do not wait to acquire the lock. If supported, this is usually by adding a &quot;NOWAIT&quot; directive to the SQL.</dd> 
<dt><b>on ARRAYREF</b></dt> 
<dd>A reference to an array of items to lock. Depending on the database, these may be column or tables. Both column and table names should be specified using dot-separated relationship paths. <p>For example, &quot;vendor.region.name&quot; would lock the &quot;name&quot; column in the table arrived at by traversing the &quot;vendor&quot; and then the &quot;region&quot; relationships, starting from the primary table (&quot;t1&quot;). Lone column names may also be used, provided they're not ambiguous.</p> <p>For locking whole tables, &quot;vendor.region&quot; would lock the table arrived at by traversing the &quot;vendor&quot; and then the &quot;region&quot; relationships. (See the require_objects parameter for more information on relationship traversal.)</p> <p>Finally, references to scalars will be de-referenced and used as-is, included literally in the SQL locking clause.</p> </dd> 
<dt><b>skip_locked BOOL</b></dt> 
<dd>If true, skip any locked rows. If supported, this is usually by adding a &quot;SKIP LOCKED&quot; clause to the SQL.</dd> 
<dt><b>tables ARRAYREF</b></dt> 
<dd>A reference to an array of tables to lock. Table named or &quot;tN&quot; aliases may be used. References to scalars will be de-referenced and used as-is, included literally in the SQL locking clause.</dd> 
<dt><b>type TYPE</b></dt> 
<dd>The type of lock to acquire. Valid values for TYPE are &quot;for update&quot; and &quot;shared&quot;. This hash key is required unless the for_update parameter was passed with a true value.</dd> 
<dt><b>wait TIME</b></dt> 
<dd>Wait for the specified TIME (generally seconds) before giving up acquiring the lock. If supported, this is usually by adding a &quot;WAIT ...&quot; clause to the SQL.</dd>
</dl> <p>You may pass only one of the parameters that specifies &quot;what to lock&quot; (i.e., &quot;columns&quot;, &quot;on&quot;, or &quot;tables&quot;).</p> <dl> 
<dt><b>nested_joins BOOL</b></dt> 
<dd>This parameter controls whether or not this method will consider using nested JOIN syntax when fetching related objects. Not all databases support this syntax, and not all queries will use it even in supported databases. If this parameter is true, the feature will be used when possible. <p>The default value is determined by the default_nested_joins class method.</p> </dd> 
<dt><b>multi_many_ok BOOL</b></dt> 
<dd>If true, do not print a warning when attempting to do multiple LEFT OUTER JOINs against tables related by &quot;... to many&quot; relationships. See the documentation for the &quot;with_objects&quot; parameter for more information.</dd> 
<dt><b>nonlazy [ BOOL | ARRAYREF ]</b></dt> 
<dd>By default, get_objects will honor all load-on-demand columns when fetching objects. Use this parameter to override that behavior and select all columns instead. <p>If the value is a true boolean value (typically &quot;1&quot;), then all columns will be fetched for all participating classes (i.e., the main object class as well as any sub-object classes).</p> <p>The value can also be a reference to an array of relationship names. The sub-objects corresponding to each relationship name will have all their columns selected. To refer to the main class (the &quot;t1&quot; table), use the special name &quot;self&quot;.</p> </dd> 
<dt><b>object_args HASHREF</b></dt> 
<dd>A reference to a hash of name/value pairs to be passed to the constructor of each &quot;object_class&quot; object fetched, in addition to the values from the database.</dd> 
<dt><b>object_class CLASS</b></dt> 
<dd>The name of the Rose::DB::Object-derived objects to be fetched. This parameter is required; a fatal error will occur if it is omitted. Defaults to the value returned by the object_class class method.</dd> 
<dt><b>offset NUM</b></dt> 
<dd>Skip the first NUM rows. If the database supports some sort of &quot;limit with offset&quot; syntax (e.g., &quot;LIMIT 10 OFFSET 20&quot;) then it will be used. Otherwise, the first NUM rows will be fetched and then discarded. <p>This parameter can only be used along with the &quot;limit&quot; parameter, otherwise a fatal error will occur.</p> </dd> 
<dt><b>page NUM</b></dt> 
<dd>Show page number NUM of objects. Pages are numbered starting from 1. A page number less than or equal to zero causes the page number to default to 1. <p>The number of objects per page can be set by the &quot;per_page&quot; parameter. If the &quot;per_page&quot; parameter is supplied and this parameter is omitted, it defaults to 1 (the first page).</p> <p>If this parameter is included along with either of the &quot;limit&quot; or &lt;offset&gt; parameters, a fatal error will occur.</p> </dd> 
<dt><b>per_page NUM</b></dt> 
<dd>The number of objects per &quot;page&quot;. Defaults to the value returned by the default_objects_per_page class method (20, by default). <p>If this parameter is included along with either of the &quot;limit&quot; or &lt;offset&gt; parameters, a fatal error will occur.</p> </dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will fetch the objects. If omitted, the default value is determined by the dbi_prepare_cached class method.</dd> 
<dt><b>query ARRAYREF</b></dt> 
<dd>The query parameters, passed as a reference to an array of name/value pairs. These pairs are used to formulate the &quot;where&quot; clause of the SQL query that, in turn, is used to fetch the objects from the database. Arbitrarily nested boolean logic is supported. <p>For the complete list of valid parameter names and values, see the documentation for the &quot;query&quot; parameter of the build_select function in the Rose::DB::Object::QueryBuilder module.</p> <p>This class also supports an extension to the query syntax supported by Rose::DB::Object::QueryBuilder. In addition to table names and aliases, column (or column method) names may be prefixed with foreign key or relationship names. These names may be chained, with dots (&quot;.&quot;) separating the components.</p> <p>For example, imagine three tables, &quot;products&quot;, &quot;vendors&quot;, and &quot;regions&quot;, fronted by three Rose::DB::Object-derived classes, &quot;Product&quot;, &quot;Vendor&quot;, and &quot;Region&quot;, respectively. Each &quot;Product&quot; has a &quot;Vendor&quot;, and each &quot;Vendor&quot; has a &quot;Region&quot;.</p> <p>To select only products whose vendors are in the United States, use a query argument like this:</p>  <pre>    query =&gt; [ 'vendor.region.name' =&gt; 'US' ],
    </pre> <p>This assumes that the &quot;Product&quot; class has a relationship or foreign key named &quot;vendor&quot; that points to the product's &quot;Vendor&quot;, and that the &quot;Vendor&quot; class has a foreign key or relationship named &quot;region&quot; that points to the vendor's &quot;Region&quot;, and that 'vendor.region' (or any foreign key or relationship name chain that begins with 'vendor.region.') is an argument to the &quot;with_objects&quot; or &quot;require_objects&quot; parameters.</p> <p>Please note that the &quot;tN&quot; table aliases are not allowed in front of these kinds of chained relationship parameters. (The chain of relationship names specifies the target table, so any &quot;tN&quot; alias would be redundant at best, or present a conflict at worst.)</p> </dd> 
<dt><b>require_objects ARRAYREF</b></dt> 
<dd>Only fetch rows from the primary table that have all of the associated sub-objects listed in ARRAYREF, a reference to an array of foreign key or relationship names defined for &quot;object_class&quot;. The supported relationship types are &quot;one to one,&quot; &quot;one to many,&quot; and &quot;many to many&quot;. <p>For each foreign key or relationship name listed in ARRAYREF, another table will be added to the query via an implicit inner join. The join conditions will be constructed automatically based on the foreign key or relationship definitions. Note that each related table must have a Rose::DB::Object-derived class fronting it.</p> <p>Foreign key and relationship names may be chained, with dots (&quot;.&quot;) separating each name. For example, imagine three tables, &quot;products&quot;, &quot;vendors&quot;, and &quot;regions&quot;, fronted by three Rose::DB::Object-derived classes, &quot;Product&quot;, &quot;Vendor&quot;, and &quot;Region&quot;, respectively. Each &quot;Product&quot; has a &quot;Vendor&quot;, and each &quot;Vendor&quot; has a &quot;Region&quot;.</p> <p>To fetch &quot;Product&quot;s along with their &quot;Vendor&quot;s, and their vendors' &quot;Region&quot;s, provide a &quot;with_objects&quot; argument like this:</p>  <pre>    require_objects =&gt; [ 'vendor.region' ],
    </pre> <p>This assumes that the &quot;Product&quot; class has a relationship or foreign key named &quot;vendor&quot; that points to the product's &quot;Vendor&quot;, and that the &quot;Vendor&quot; class has a foreign key or relationship named &quot;region&quot; that points to the vendor's &quot;Region&quot;.</p> <p>This chaining syntax can be used to traverse relationships of any kind, including &quot;one to many&quot; and &quot;many to many&quot; relationships, to an arbitrary depth.</p> <p>The following optional suffixes may be added after any name in the chain in order to override the join type used:</p>  <pre>    Suffix    Join Type
    ------    ----------
    !         Inner join
    ?         Left outer join
    </pre> <p>Each link in a &quot;require_objects&quot; chain uses an inner join by default. In other words, the following &quot;require_objects&quot; parameters are all equivalent:</p>  <pre>    # These all mean the same thing
    require_objects =&gt; [ 'vendor.region'   ]
    require_objects =&gt; [ 'vendor!.region!' ]
    require_objects =&gt; [ 'vendor.region!'  ]
    require_objects =&gt; [ 'vendor!.region'  ]
    </pre> <p>Thus, it is only really useful to use the &quot;?&quot; suffix in &quot;require_objects&quot; parameters (though the &quot;!&quot; suffixes don't do any harm). Here's a useful example of a call with hybrid join chain:</p>  <pre>    $products =
      Product::Manager-&gt;get_products(
        require_objects =&gt; [ 'vendor.region?' ]);
    </pre> <p>All product objects returned would have associated vendor objects, but those vendor objects may or may not have associated region objects.</p> <p>Note that inner joins may be implicit and nested_joins may or may not be used. When in doubt, use the debug parameter to see the generated SQL.</p> <p><b>Warning:</b> there may be a geometric explosion of redundant data returned by the database if you include more than one &quot;... to many&quot; relationship in ARRAYREF. Sometimes this may still be more efficient than making additional queries to fetch these sub-objects, but that all depends on the actual data. A warning will be emitted (via Carp::cluck) if you include more than one &quot;... to many&quot; relationship in ARRAYREF. If you're sure you know what you're doing, you can silence this warning by passing the &quot;multi_many_ok&quot; parameter with a true value.</p> <p><b>Note:</b> the &quot;require_objects&quot; list currently cannot be used to simultaneously fetch two objects that both front the same database table, <i>but are of different classes</i>. One workaround is to make one class use a synonym or alias for one of the tables. Another option is to make one table a trivial view of the other. The objective is to get the table names to be different for each different class (even if it's just a matter of letter case, if your database is not case-sensitive when it comes to table names).</p> </dd> 
<dt><b>select [ CLAUSE | ARRAYREF ]</b></dt> 
<dd>Select only the columns specified in either a comma-separated string of column names or a reference to an array of column names. Strings are naively split between each comma. If you need more complex parsing, please use the array-reference argument format instead. <p>Column names should be prefixed by the appropriate &quot;tN&quot; table alias, the table name, or the foreign key or relationship name. The prefix should be joined to the column name with a dot (&quot;.&quot;). Examples: &quot;t2.name&quot;, &quot;vendors.age&quot;.</p> <p>Unprefixed columns are assumed to belong to the primary table (&quot;t1&quot;) and are explicitly prefixed as such when selecting from more than one table. If a column name matches &quot;/ AS \w+$/&quot; then no prefix is applied.</p> <p>If the column name is &quot;*&quot; (e.g., &quot;t1.*&quot;) then all columns from that table are selected.</p> <p>If an item in the referenced array is itself a reference to a scalar, then that item will be dereferenced and passed through unmodified.</p> <p>If selecting sub-objects via the &quot;with_objects&quot; or &quot;require_objects&quot; parameters, you must select the primary key columns from each sub-object table. Failure to do so will cause those sub-objects <i>not</i> to be created.</p> <p>Be warned that you should provide some way to determine which column or method and which class an item belongs to: a tN prefix, a column name, or at the very least an &quot;... AS ...&quot; alias clause.</p> <p>If any &quot;with_objects&quot; or &quot;require_objects&quot; arguments are included in this call, the &quot;select&quot; list must include at least the primary key column(s) from each table that contributes to the named relationships.</p> <p>This parameter conflicts with the &quot;fetch_only&quot; parameter. A fatal error will occur if both are used in the same call.</p> <p>If this parameter is omitted, then all columns from all participating tables are selected (optionally modified by the &quot;nonlazy&quot; parameter).</p> </dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, &quot;db&quot; will be passed to each Rose::DB::Object-derived object when it is constructed. Defaults to true.</dd> 
<dt><b>sort_by [ CLAUSE | ARRAYREF ]</b></dt> 
<dd>A fully formed SQL &quot;ORDER BY ...&quot; clause, sans the words &quot;ORDER BY&quot;, or a reference to an array of strings or scalar references to be de-referenced as needed, joined with a comma, and appended to the &quot;ORDER BY&quot; clause. <p>If an argument is a reference to a scalar, then it is passed through to the ORDER BY clause unmodified.</p> <p>Otherwise, within each string, any instance of &quot;NAME.&quot; will be replaced with the appropriate &quot;tN.&quot; table alias, where NAME is a table, foreign key, or relationship name. All unprefixed simple column names are assumed to belong to the primary table (&quot;t1&quot;).</p> <p>If selecting sub-objects (via &quot;require_objects&quot; or &quot;with_objects&quot;) that are related through &quot;one to many&quot; or &quot;many to many&quot; relationships, the first condition in the sort order clause must be a column in the primary table (t1). If this condition is not met, the list of primary key columns will be added to the beginning of the sort order clause automatically.</p> </dd> 
<dt><b>table_aliases BOOL</b></dt> 
<dd>When only a single table is used in q auery, this parameter controls whether or not the &quot;tN&quot; aliases are used. If the parameter is not passed, then tables are aliased. If it is passed with a false value, then tables are not aliased. When more than one table participates in a query, the &quot;tN&quot; table aliases are always used and this option is ignored.</dd> 
<dt><b>unique_aliases BOOL</b></dt> 
<dd>If true, and if there is no explicit value for the &quot;select&quot; parameter and more than one table is participating in the query, then each selected column will be given a unique alias by prefixing it with its table alias and an underscore. The default value is false. Example:  <pre>    SELECT
      t1.id    AS t1_id,
      t1.name  AS t1_name,
      t2.id    AS t2_id,
      t2.name  AS t2_name
    FROM
      foo AS t1,
      bar AS t2
    WHERE
      ...
    </pre> <p>These unique aliases provide a technique of last resort for unambiguously addressing a column in a query clause.</p> </dd> 
<dt><b>where ARRAYREF</b></dt> 
<dd>This is an alias for the &quot;query&quot; parameter (see above).</dd> 
<dt><b>with_map_records [ BOOL | METHOD | HASHREF ]</b></dt> 
<dd>When fetching related objects through a &quot;many to many&quot; relationship, objects of the map class are not retrieved by default. Use this parameter to override the default behavior. <p>If the value is &quot;1&quot;, then each object fetched through a mapping table will have its associated map record available through a map_record() attribute.</p> <p>If a method name is provided instead, then each object fetched through a mapping table will have its associated map record available through a method of that name.</p> <p>If the value is a reference to a hash, then the keys of the hash should be &quot;many to many&quot; relationship names, and the values should be the method names through which the maps records will be available for each relationship.</p> </dd> 
<dt><b>with_objects ARRAYREF</b></dt> 
<dd>Also fetch sub-objects (if any) associated with rows in the primary table based on a reference to an array of foreign key or relationship names defined for &quot;object_class&quot;. The supported relationship types are &quot;one to one,&quot; &quot;one to many,&quot; and &quot;many to many&quot;. <p>For each foreign key or relationship name listed in ARRAYREF, another table will be added to the query via an explicit LEFT OUTER JOIN. (Foreign keys whose columns are all NOT NULL are the exception, however. They are always fetched via inner joins.) The join conditions will be constructed automatically based on the foreign key or relationship definitions. Note that each related table must have a Rose::DB::Object-derived class fronting it. See the synopsis for an example.</p> <p>&quot;Many to many&quot; relationships are a special case. They will add two tables to the query (the &quot;map&quot; table plus the table with the actual data), which will offset the &quot;tN&quot; table numbering by one extra table.</p> <p>Foreign key and relationship names may be chained, with dots (&quot;.&quot;) separating each name. For example, imagine three tables, &quot;products&quot;, &quot;vendors&quot;, and &quot;regions&quot;, fronted by three Rose::DB::Object-derived classes, &quot;Product&quot;, &quot;Vendor&quot;, and &quot;Region&quot;, respectively. Each &quot;Product&quot; has a &quot;Vendor&quot;, and each &quot;Vendor&quot; has a &quot;Region&quot;.</p> <p>To fetch &quot;Product&quot;s along with their &quot;Vendor&quot;s, and their vendors' &quot;Region&quot;s, provide a &quot;with_objects&quot; argument like this:</p>  <pre>    with_objects =&gt; [ 'vendor.region' ],
    </pre> <p>This assumes that the &quot;Product&quot; class has a relationship or foreign key named &quot;vendor&quot; that points to the product's &quot;Vendor&quot;, and that the &quot;Vendor&quot; class has a foreign key or relationship named &quot;region&quot; that points to the vendor's &quot;Region&quot;.</p> <p>This chaining syntax can be used to traverse relationships of any kind, including &quot;one to many&quot; and &quot;many to many&quot; relationships, to an arbitrary depth.</p> <p>The following optional suffixes may be added after any name in the chain in order to override the join type used:</p>  <pre>    Suffix    Join Type
    ------    ----------
    !         Inner join
    ?         Left outer join
    </pre> <p>Each link in a &quot;with_objects&quot; chain uses a left outer join by default. In other words, the following &quot;with_objects&quot; parameters are all equivalent:</p>  <pre>    # These all mean the same thing
    with_objects =&gt; [ 'vendor.region'   ]
    with_objects =&gt; [ 'vendor?.region?' ]
    with_objects =&gt; [ 'vendor.region?'  ]
    with_objects =&gt; [ 'vendor?.region'  ]
    </pre> <p>Thus, it is only really useful to use the &quot;!&quot; suffix in &quot;with_objects&quot; parameters (though the &quot;?&quot; suffixes don't do any harm). Here's a useful example of a call with hybrid join chain:</p>  <pre>    $products =
      Product::Manager-&gt;get_products(
        with_objects =&gt; [ 'vendor!.region' ]);
    </pre> <p>All product objects returned would have associated vendor objects, but those vendor object may or may not have associated region objects.</p> <p>Note that inner joins may be implicit and nested_joins may or may not be used. When in doubt, use the debug parameter to see the generated SQL.</p> <p><b>Warning:</b> there may be a geometric explosion of redundant data returned by the database if you include more than one &quot;... to many&quot; relationship in ARRAYREF. Sometimes this may still be more efficient than making additional queries to fetch these sub-objects, but that all depends on the actual data. A warning will be emitted (via Carp::cluck) if you include more than one &quot;... to many&quot; relationship in ARRAYREF. If you're sure you know what you're doing, you can silence this warning by passing the &quot;multi_many_ok&quot; parameter with a true value.</p> <p><b>Note:</b> the &quot;with_objects&quot; list currently cannot be used to simultaneously fetch two objects that both front the same database table, <i>but are of different classes</i>. One workaround is to make one class use a synonym or alias for one of the tables. Another option is to make one table a trivial view of the other. The objective is to get the table names to be different for each different class (even if it's just a matter of letter case, if your database is not case-sensitive when it comes to table names).</p> </dd>
</dl> 
<dl> 
<dt><b>get_objects_count [PARAMS]</b></dt> 
<dd>Accepts the same arguments as get_objects, but just returns the number of objects that would have been fetched, or undef if there was an error.</dd> 
<dt><b>get_objects_from_sql [ SQL | PARAMS ]</b></dt> 
<dd>Fetch objects using a custom SQL query. Pass either a single SQL query string or name/value parameters as arguments. Valid parameters are:</dd>
</dl> <dl> 
<dt><b>args ARRAYREF</b></dt> 
<dd>A reference to an array of arguments to be passed to DBI's execute method when the query is run. The number of items in this array must exactly match the number of placeholders in the SQL query.</dd> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to access the database. If omitted, one will be created by calling the init_db method of the &quot;object_class&quot;.</dd> 
<dt><b>object_class CLASS</b></dt> 
<dd>The class name of the Rose::DB::Object-derived objects to be fetched. Defaults to the value returned by the object_class class method.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will fetch the objects. If omitted, the default value is determined by the dbi_prepare_cached class method.</dd> 
<dt><b>prepare_options HASHREF</b></dt> 
<dd>A reference to a hash of attributes to be passed to DBI's prepare or prepare_cached method when preparing the SQL statement.</dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, &quot;db&quot; will be passed to each Rose::DB::Object-derived object when it is constructed. Defaults to true.</dd> 
<dt><b>sql SQL</b></dt> 
<dd>The SQL query string. This parameter is required.</dd>
</dl> <p>Each column returned by the SQL query must be either a column or method name in &quot;object_class&quot;. Column names take precedence in the case of a conflict.</p>
<p>Returns a reference to an array of &quot;object_class&quot; objects.</p>
<p>Examples:</p>

<pre>    package Product::Manager;    
    use Product;
    use base 'Rose::DB::Object::Manager';
    sub object_class { 'Product' }
    ...
    $products = Product::Manager-&gt;get_objects_from_sql(&lt;&lt;&quot;EOF&quot;);
    SELECT * FROM products WHERE sku % 2 != 0 ORDER BY status, type
    EOF
    $products = 
      Product::Manager-&gt;get_objects_from_sql(
        args =&gt; [ '2005-01-01' ],
        sql  =&gt; 'SELECT * FROM products WHERE release_date &gt; ?');
</pre> <dl> 
<dt><b>get_objects_iterator [PARAMS]</b></dt> 
<dd>Accepts any valid get_objects arguments, but return a Rose::DB::Object::Iterator object, or undef if there was an error.</dd> 
<dt><b>get_objects_iterator_from_sql [PARAMS]</b></dt> 
<dd>Accepts any valid get_objects_from_sql arguments, but return a Rose::DB::Object::Iterator object, or undef if there was an error.</dd> 
<dt><b>get_objects_sql [PARAMS]</b></dt> 
<dd>Accepts the same arguments as get_objects, but return the SQL query string that would have been used to fetch the objects (in scalar context), or the SQL query string and a reference to an array of bind values (in list context).</dd> 
<dt><b>make_manager_methods PARAMS</b></dt> 
<dd>Create convenience wrappers for Rose::DB::Object::Manager's get_objects, get_objects_iterator, and get_objects_count class methods in the target class. These wrapper methods will not overwrite any existing methods in the target class. If there is an existing method with the same name, a fatal error will occur. <p>PARAMS can take several forms, depending on the calling context. For a call to make_manager_methods to succeed, the following information must be determined:</p> </dd>
</dl> <ul> <li><b>object class</b> <p>The class of the Rose::DB::Object-derived objects to be fetched or counted.</p> </li> <li><b>base name</b> or <b>method name</b> <p>The base name is a string used as the basis of the method names. For example, the base name &quot;products&quot; might be used to create methods named &quot;get_<b>products</b>&quot;, &quot;get_<b>products</b>_count&quot;, &quot;get_<b>products</b>_iterator&quot;, &quot;delete_<b>products</b>&quot;, and &quot;update_<b>products</b>&quot;.</p> <p>In the absence of a base name, an explicit method name may be provided instead. The method name will be used as is.</p> </li> <li><b>method types</b> <p>The types of methods that should be generated. Each method type is a wrapper for a Rose::DB::Object::Manager class method. The mapping of method type names to actual Rose::DB::Object::Manager class methods defaults to the following:</p>  <pre>    Type        Method
    --------    ----------------------
    objects     get_objects()
    iterator    get_objects_iterator()
    count       get_objects_count()
    delete      delete_objects()
    update      update_objects()
    </pre> <p>You may override the auto_manager_method_name method in the object_class's convention manager class to customize one or more of these names.</p> </li> <li><b>target class</b> <p>The class that the methods should be installed in.</p> </li>
</ul> <p>Here are all of the different ways that each of those pieces of information can be provided, either implicitly or explicitly as part of PARAMS.</p>
<ul> <li><b>object class</b> <p>If an &quot;object_class&quot; parameter is passed in PARAMS, then its value is used as the object class. Example:</p>  <pre>    $class-&gt;make_manager_methods(object_class =&gt; 'Product', ...);
    </pre> <p>If the &quot;object_class&quot; parameter is not passed, and if the <b>target class</b> inherits from Rose::DB::Object::Manager and has also defined an &quot;object_class&quot; method, then the return value of that method is used as the object class. Example:</p>  <pre>  package Product::Manager;
  use Rose::DB::Object::Manager;
  our @ISA = qw(Rose::DB::Object::Manager);
  sub object_class { 'Product' }
  # Assume object_class parameter is not part of the ... below
  __PACKAGE__-&gt;make_manager_methods(...);
    </pre> <p>In this case, the object class would be &quot;Product&quot;.</p> <p>Finally, if none of the above conditions are met, one final option is considered. If the <b>target class</b> inherits from Rose::DB::Object, then the object class is set to the <b>target class</b>.</p> <p>If the object class cannot be determined in one of the ways described above, then a fatal error will occur.</p> </li> <li><b>base name</b> or <b>method name</b> <p>If a &quot;base_name&quot; parameter is passed in PARAMS, then its value is used as the base name for the generated methods. Example:</p>  <pre>    $class-&gt;make_manager_methods(base_name =&gt; 'products', ...);
    </pre> <p>If the &quot;base_name&quot; parameter is not passed, and if there is only one argument passed to the method, then the lone argument is used as the base name. Example:</p>  <pre>    $class-&gt;make_manager_methods('products');
    </pre> <p>(Note that, since the <b>object class</b> must be derived somehow, this will only work in one of the situations (described above) where the <b>object class</b> can be derived from the calling context or class.)</p> <p>If a &quot;methods&quot; parameter is passed with a hash ref value, then each key of the hash is used as the base name for the method types listed in the corresponding value. (See <b>method types</b> below for more information.)</p> <p>If a key of the &quot;methods&quot; hash ends in &quot;()&quot;, then it is taken as the method name and is used as is. For example, the key &quot;foo&quot; will be used as a base name, but the key &quot;<b>foo()</b>&quot; will be used as a method name.</p> <p>If the base name cannot be determined in one of the ways described above, then the auto_manager_base_name method in the object_class's convention manager is called on to supply a base name.</p> </li> <li><b>method types</b> <p>If an explicit list of method types is not passed to the method, then all of the default_manager_method_types are created. Example:</p>  <pre>    # Base name is determined by convention manager auto_manager_base_name()
    # method, all default method types created
    $class-&gt;make_manager_methods();
    # Base name is &quot;products&quot;, all default method types created
    $class-&gt;make_manager_methods('products');
    # Base name is &quot;products&quot;, all default method types created
    $class-&gt;make_manager_methods(base_name =&gt; products', ...);
    </pre> <p>(Again, note that the <b>object class</b> must be derived somehow.)</p> <p>If a &quot;methods&quot; parameter is passed, then its value must be a reference to a hash whose keys are base names or method names, and whose values are method types or references to arrays of method types.</p> <p>If a key ends in &quot;()&quot;, then it is taken as a method name and is used as is. Otherwise, it is used as a base name. For example, the key &quot;foo&quot; will be used as a base name, but the key &quot;<b>foo()</b>&quot; will be used as a method name.</p> <p>If a key is a method name and its value specifies more than one method type, then a fatal error will occur. (It's impossible to have more than one method with the same name.)</p> <p>Example:</p>  <pre>    # Make the following methods:
    #
    # * Base name: products; method types: objects, iterators
    #
    #     get_products()
    #     get_products_iterator()
    #
    # * Method name: product_count; method type: count
    #
    #     product_count()
    #
    $class-&gt;make_manager_methods(...,
      methods =&gt;
      {
        'products'        =&gt; [ qw(objects iterator) ],
        'product_count()' =&gt; 'count'
      });
    </pre> <p>If the value of the &quot;methods&quot; parameter is not a reference to a hash, or if both the &quot;methods&quot; and &quot;base_name&quot; parameters are passed, then a fatal error will occur.</p> </li> <li><b>target class</b> <p>If a &quot;target_class&quot; parameter is passed in PARAMS, then its value is used as the target class. Example:</p>  <pre>    $class-&gt;make_manager_methods(target_class =&gt; 'Product', ...);
    </pre> <p>If a &quot;target_class&quot; parameter is not passed, and if the calling class is not Rose::DB::Object::Manager, then the calling class is used as the target class. Otherwise, the class from which the method was called is used as the target class. Examples:</p>  <pre>    # Target class is Product, regardless of the calling
    # context or the value of $class
    $class-&gt;make_manager_methods(target_class =&gt; 'Product', ...);
    package Foo;
    # Target class is Foo: no target_class parameter is passed
    # and the calling class is Rose::DB::Object::Manager, so 
    # the class from which the method was called (Foo) is used.
    Rose::DB::Object::Manager-&gt;make_manager_methods(
      object_class =&gt; 'Bar',
      base_name    =&gt; 'Baz');
    package Bar;
    # Target class is Foo: no target_class parameter is passed 
    # and the calling class is not Rose::DB::Object::Manager,
    # so the calling class (Foo) is used.
    Foo-&gt;make_manager_methods(object_class =&gt; 'Bar',
                              base_name    =&gt; 'Baz');
    </pre> </li>
</ul> <p>There's a lot of flexibility in this method's arguments (although some might use the word &quot;confusion&quot; instead), but the examples can be pared down to a few common usage scenarios.</p>
<p>The first is the recommended technique, as seen in the synopsis. Create a separate manager class that inherits from Rose::DB::Object::Manager, override the &quot;object_class&quot; method to specify the class of the objects being fetched, and then pass a lone base name argument to the call to make_manager_methods.</p>

<pre>  package Product::Manager;
  use Rose::DB::Object::Manager;
  our @ISA = qw(Rose::DB::Object::Manager);
  sub object_class { 'Product' }
  __PACKAGE__-&gt;make_manager_methods('products');
</pre>
<p>The second example is used to install object manager methods directly into a Rose::DB::Object-derived class. I do not recommend this practice; I consider it &quot;semantically impure&quot; for the class that represents a single object to also be the class that's used to fetch multiple objects. Inevitably, classes grow, and I'd like the &quot;object manager&quot; class to be separate from the object class itself so they can grow happily in isolation, with no potential clashes.</p>
<p>Also, keep in mind that Rose::DB::Object and Rose::DB::Object::Manager have separate error_mode settings which must be synchronized or otherwise dealt with. Another advantage of using a separate Rose::DB::Object::Manager subclass (as described earlier) is that you can override the error_mode in your Rose::DB::Object::Manager subclass only, rather than overriding the base class Rose::DB::Object::Manager error_mode, which may affect other classes.</p>
<p>If none of that dissuades you, here's how to do it:</p>

<pre>  package Product;
  use Rose::DB::Object:;
  our @ISA = qw(Rose::DB::Object);
  __PACKAGE__-&gt;make_manager_methods('products');
</pre>
<p>Finally, sometimes you don't want or need to use make_manager_methods at all. In fact, this method did not exist in earlier versions of this module. The formerly recommended way to use this class is still perfectly valid: subclass it and then call through to the base class methods.</p>

<pre>  package Product::Manager;
  use Rose::DB::Object::Manager;
  our @ISA = qw(Rose::DB::Object::Manager);
  sub get_products
  {
    shift-&gt;get_objects(object_class =&gt; 'Product', @_);
  }
  sub get_products_iterator
  {
    shift-&gt;get_objects_iterator(object_class =&gt; 'Product', @_);
  }
  sub get_products_count
  {
    shift-&gt;get_objects_count(object_class =&gt; 'Product', @_);
  }
  sub delete_products
  {
    shift-&gt;delete_objects(object_class =&gt; 'Product', @_);
  }
  sub update_products
  {
    shift-&gt;update_objects(object_class =&gt; 'Product', @_);
  }
</pre>
<p>Of course, these methods will all look very similar in each Rose::DB::Object::Manager-derived class. Creating these identically structured methods is exactly what make_manager_methods automates for you.</p>
<p>But sometimes you want to customize these methods, in which case the &quot;longhand&quot; technique above becomes essential. For example, imagine that we want to extend the code in the synopsis, adding support for a &quot;with_categories&quot; parameter to the get_products() method.</p>

<pre>  Product::Manager-&gt;get_products(date_created    =&gt; '10/21/2001', 
                                 with_categories =&gt; 1);
  ...
  sub get_products
  {
    my($class, %args) @_;
    if(delete $args{'with_categories'}) # boolean flag
    {
      push(@{$args{'with_objects'}}, 'category');
    }
    Rose::DB::Object::Manager-&gt;get_objects(
      %args, object_class =&gt; 'Product')
  }
</pre>
<p>Here we've coerced the caller-friendly &quot;with_categories&quot; boolean flag parameter into the &quot;with_objects =&gt; [ 'category' ]&quot; pair that Rose::DB::Object::Manager's get_objects method can understand.</p>
<p>This is the typical evolution of an object manager method. It starts out as being auto-generated by make_manager_methods, then becomes customized as new arguments are added.</p> <dl> 
<dt><b>make_manager_method_from_sql [ NAME =&gt; SQL | PARAMS ]</b></dt> 
<dd>Create a class method in the calling class that will fetch objects using a custom SQL query. The method created will return a reference to an array of objects or a Rose::DB::Object::Iterator object, depending on whether the &quot;iterator&quot; parameter is set (see below). <p>Pass either a method name and an SQL query string or name/value parameters as arguments. Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>iterator BOOL</b></dt> 
<dd>If true, the method created will return a Rose::DB::Object::Iterator object.</dd> 
<dt><b>object_class CLASS</b></dt> 
<dd>The class name of the Rose::DB::Object-derived objects to be fetched. Defaults to the value returned by the object_class class method.</dd> 
<dt><b>params ARRAYREF</b></dt> 
<dd>To allow the method that will be created to accept named parameters (name/value pairs) instead of positional parameters, provide a reference to an array of parameter names in the order that they should be passed to the call to DBI's execute method.</dd> 
<dt><b>method NAME</b></dt> 
<dd>The name of the method to be created. This parameter is required.</dd> 
<dt><b>prepare_cached BOOL</b></dt> 
<dd>If true, then DBI's prepare_cached method will be used (instead of the prepare method) when preparing the SQL statement that will fetch the objects. If omitted, the default value is determined by the dbi_prepare_cached class method.</dd> 
<dt><b>share_db BOOL</b></dt> 
<dd>If true, &quot;db&quot; will be passed to each Rose::DB::Object-derived object when it is constructed. Defaults to true.</dd> 
<dt><b>sql SQL</b></dt> 
<dd>The SQL query string. This parameter is required.</dd>
</dl> <p>Each column returned by the SQL query must be either a column or method name in &quot;object_class&quot;. Column names take precedence in the case of a conflict.</p>
<p>Arguments passed to the created method will be passed to DBI's execute method when the query is run. The number of arguments must exactly match the number of placeholders in the SQL query. Positional parameters are required unless the &quot;params&quot; parameter is used. (See description above.)</p>
<p>Returns a code reference to the method created.</p>
<p>Examples:</p>

<pre>    package Product::Manager;
    use base 'Rose::DB::Object::Manager';
    ...
    # Make method that takes no arguments
    __PACKAGE__-&gt;make_manager_method_from_sql(get_odd_products =&gt;&lt;&lt;&quot;EOF&quot;);
    SELECT * FROM products WHERE sku % 2 != 0 
    EOF
    # Make method that takes one positional parameter
    __PACKAGE__-&gt;make_manager_method_from_sql(get_new_products =&gt;&lt;&lt;&quot;EOF&quot;);
    SELECT * FROM products WHERE release_date &gt; ?
    EOF
    # Make method that takes named parameters
    __PACKAGE__-&gt;make_manager_method_from_sql(
      method =&gt; 'get_named_products',
      params =&gt; [ qw(type name) ],
      sql    =&gt; &lt;&lt;&quot;EOF&quot;);
    SELECT * FROM products WHERE type = ? AND name LIKE ?
    EOF
    ...
    $products = Product::Manager-&gt;get_odd_products();
    $products = Product::Manager-&gt;get_new_products('2005-01-01');
    $products = 
      Product::Manager-&gt;get_named_products(
        name =&gt; 'Kite%', 
        type =&gt; 'toy');
    # Make method that takes named parameters and returns an iterator
    __PACKAGE__-&gt;make_manager_method_from_sql(
      method   =&gt; 'get_named_products_iterator',
      iterator =&gt; 1,
      params   =&gt; [ qw(type name) ],
      sql      =&gt; &lt;&lt;&quot;EOF&quot;);
    SELECT * FROM products WHERE type = ? AND name LIKE ?
    EOF
    $iterator = 
      Product::Manager-&gt;get_named_products_iterator(
        name =&gt; 'Kite%', 
        type =&gt; 'toy');
    while(my $product = $iterator-&gt;next)
    {
      ... # do something with $product
      $iterator-&gt;finish  if(...); # finish early?
    }
</pre> <dl> 
<dt><b>normalize_get_objects_args [ARGS]</b></dt> 
<dd>This method takes ARGS in the forms accepted by get_objects (and other similar methods) and normalizes them into name/value pairs. Since get_objects can take arguments in many forms, this method is useful when overriding get_objects in a custom Rose::DB::Object::Manager subclass. Example:  <pre>    package Product::Manager;
    use base 'Rose::DB::Object::Manager'; 
    use Product;
    sub object_class { 'Product' }
    ...
    sub get_products
    {
      my($class, %args) = shift-&gt;normalize_get_objects_args(@_);
      # Detect, extract, and handle custom argument
      if(delete $args{'active_only'})
      {
        push(@{$args{'query'}}, status =&gt; 'active');
      }
      return $class-&gt;get_objects(%args); # call through to normal method
    }
    </pre> <p>Now all of the following calls will work:</p>  <pre>    $products =
      Product::Manager-&gt;get_products([ type =&gt; 'boat' ], sort_by =&gt; 'name');
    $products =
      Product::Manager-&gt;get_products({ name =&gt; { like =&gt; '%Dog%' } });
    $products =
      Product::Manager-&gt;get_products([ id =&gt; { gt =&gt; 123 } ], active_only =&gt; 1);
    </pre> </dd> 
<dt><b>object_class</b></dt> 
<dd>Returns the class name of the Rose::DB::Object-derived objects to be managed by this class. Override this method in your subclass. The default implementation returns undef.</dd> 
<dt><b>perl_class_definition</b></dt> 
<dd>Attempts to create the Perl source code that is equivalent to the current class. This works best for classes created via Rose::DB::Object::Metadata's make_manager_class method, but it will also work most of the time for classes whose methods were created using make_manager_methods. <p>The Perl code is returned as a string. Here's an example:</p>  <pre>  package My::Product::Manager;
  use My::Product;
  use Rose::DB::Object::Manager;
  our @ISA = qw(Rose::DB::Object::Manager);
  sub object_class { 'My::Product' }
  __PACKAGE__-&gt;make_manager_methods('products');
  1;
    </pre> </dd> 
<dt><b>update_objects [PARAMS]</b></dt> 
<dd>Update rows in a table fronted by a Rose::DB::Object-derived class based on PARAMS, where PARAMS are name/value pairs. Returns the number of rows updated, or undef if there was an error. <p>Valid parameters are:</p> </dd>
</dl> <dl> 
<dt><b>all BOOL</b></dt> 
<dd>If set to a true value, this parameter indicates an explicit request to update all rows in the table. If both the &quot;all&quot; and the &quot;where&quot; parameters are passed, a fatal error will occur.</dd> 
<dt><b>db DB</b></dt> 
<dd>A Rose::DB-derived object used to access the database. If omitted, one will be created by calling the init_db method of the &quot;object_class&quot;.</dd> 
<dt><b>object_class CLASS</b></dt> 
<dd>The class name of the Rose::DB::Object-derived class that fronts the table whose rows will to be updated. This parameter is required; a fatal error will occur if it is omitted. Defaults to the value returned by the object_class class method.</dd> 
<dt><b>set PARAMS</b></dt> 
<dd>The names and values of the columns to be updated. PARAMS should be a reference to a hash. Each key of the hash should be a column name or column get/set method name. If a value is a simple scalar, then it is passed through the get/set method that services the column before being incorporated into the SQL query. <p>If a value is a reference to a scalar, then it is dereferenced and incorporated into the SQL query as-is.</p> <p>If a value is a reference to a hash, then it must contain a single key named &quot;sql&quot; and a corresponding value that will be incorporated into the SQL query as-is.</p> <p>Example:</p>  <pre>  $num_rows_updated =
    Product::Manager-&gt;update_products(
      set =&gt;
      {
        end_date   =&gt; DateTime-&gt;now,
        region_num =&gt; { sql =&gt; 'region_num * -1' }
        count      =&gt; \q(count + 1),
        status     =&gt; 'defunct',
      },
      where =&gt;
      [
        status  =&gt; [ 'stale', 'old' ],
        name    =&gt; { like =&gt; 'Wax%' }
        or =&gt;
        [
          start_date =&gt; { gt =&gt; '2008-12-30' },
          end_date   =&gt; { gt =&gt; 'now' },
        ],
      ]);
    </pre> <p>The call above would execute an SQL statement something like the one shown below (depending on the database vendor, and assuming the current date was September 20th, 2005):</p>  <pre>    UPDATE products SET
      end_date   = '2005-09-20',
      region_num = region_num * -1,
      count      = count + 1, 
      status     = 'defunct'
    WHERE
      status IN ('stale', 'old') AND
      name LIKE 'Wax%' AND
      (
        start_date &gt; '2008-12-30' OR
        end_date   &gt; '2005-09-20'
      )
    </pre> </dd> 
<dt><b>where PARAMS</b></dt> 
<dd>The query parameters, passed as a reference to an array of name/value pairs. These PARAMS are used to formulate the &quot;where&quot; clause of the SQL query that is used to update the rows in the table. Arbitrarily nested boolean logic is supported. <p>For the complete list of valid parameter names and values, see the documentation for the &quot;query&quot; parameter of the build_select function in the Rose::DB::Object::QueryBuilder module.</p> <p>If this parameter is omitted, this method will refuse to update all rows in the table and a fatal error will occur. To update all rows in a table, you must pass the &quot;all&quot; parameter with a true value. If both the &quot;all&quot; and the &quot;where&quot; parameters are passed, a fatal error will occur.</p> </dd>
</dl> 
<dl> 
<dt><b>strict_ops [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether using a comparison operator in the &quot;query&quot; that is not listed in the Rose::DB::Object::QueryBuilder documentation will cause a fatal error. The default value is false.</dd>
</dl> <h2>SUPPORT</h2>
<p>For an informal overview of Rose::DB::Object, including Rose::DB::Object::Manager, consult the Rose::DB::Object::Tutorial.</p>

<pre>    perldoc Rose::DB::Object::Tutorial
</pre>
<p>Any Rose::DB::Object::Manager questions or problems can be posted to the Rose::DB::Object mailing list. To subscribe to the list or view the archives, go here:</p>
<p>&lt;http://groups.google.com/group/rose-db-object&gt;</p>
<p>Although the mailing list is the preferred support mechanism, you can also email the author (see below) or file bugs using the CPAN bug tracking system:</p>
<p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Rose-DB-Object&gt;</p>
<p>There's also a wiki and other resources linked from the Rose project home page:</p>
<p>&lt;http://rosecode.org&gt;</p> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
