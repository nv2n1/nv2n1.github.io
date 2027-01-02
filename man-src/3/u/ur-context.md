---
title: "UR::Context(3)"
name: "ur-context"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-context/"
description: "UR::Context – Manage the current state of the application"
---

<p>UR::Context – Manage the current state of the application</p> <h2>SYNOPSIS</h2>
<pre><code>  use AppNamespace;
  my $obj = AppNamespace::SomeClass-&gt;get(id =&gt; 1234);
  $obj-&gt;some_property('I am changed');
  UR::Context-&gt;get_current-&gt;rollback; # some_property reverts to its original value
  $obj-&gt;other_property('Now, I am changed');
  UR::Context-&gt;commit; # other_property now permanently has that value</code></pre><h2>DESCRIPTION</h2>
<p>The main application code will rarely interact with UR::Context objects directly, except for the &quot;commit&quot; and &quot;rollback&quot; methods. It manages the mappings between an application's classes, object cache, and external data sources.</p> <h2>SUBCLASSES</h2>
<p>UR::Context is an abstract class. When an application starts up, the system creates a handful of Contexts that logically exist within one another:</p>
<dl> 
<dt>1. UR::Context::Root - A context to represent all the data reachable in the application's namespace. It connects the application to external data sources.</dt> 
 
<dt>2. UR::Context::Process - A context to represent the state of data within the currently running application. It handles the transfer of data to and from the Root context, through the object cache, on behalf of the application code.</dt> 
 
<dt>3. UR::Context::Transaction - A context to represent an in-memory transaction as a diff of the object cache. The Transaction keeps a list of changes to objects and is able to revert those changes with rollback(), or apply them to the underlying context with commit().</dt> 

</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt>begin</dt> 
<dd> <pre>  my $trans = UR::Context::Transaction-&gt;begin();
    </pre> <p>UR::Context::Transaction instances are created through begin().</p> </dd>
</dl>
<p>A UR::Context::Root and UR::Context::Process context will be created for you when the application initializes. Additional instances of these classes are not usually instantiated.</p> <h2>METHODS</h2>
<p>Most of the methods below can be called as either a class or object method of UR::Context. If called as a class method, they will operate on the current context.</p>
<dl> 
<dt>get_current</dt> 
<dd> <pre>  my $context = UR::Context::get_current();
    </pre> <p>Returns the UR::Context instance of whatever is the most currently created Context. Can be called as a class or object method.</p> </dd> 
<dt>query_underlying_context</dt> 
<dd> <pre>  my $should_load = $context-&gt;query_underlying_context();
  $context-&gt;query_underlying_context(1);
    </pre> <p>A property of the Context that sets the default value of the $should_load flag inside &quot;get_objects_for_class_and_rule&quot; as described below. Initially, its value is undef, meaning that during a <b>get()</b>, the Context will query the underlying data sources only if this query has not been done before. Setting this property to 0 will make the Context never query data sources, meaning that the only objects retrievable are those already in memory. Setting the property to 1 means that every query will hit the data sources, even if the query has been done before.</p> </dd> 
<dt>get_objects_for_class_and_rule</dt> 
<dd> <pre>  @objs = $context-&gt;get_objects_for_class_and_rule(
                        $class_name,
                        $boolexpr,
                        $should_load,
                        $should_return_iterator
                    );
    </pre> <p>This is the method that serves as the main entry point to the Context behind the get(), and is_loaded() methods of UR::Object, and reload() method of UR::Context.</p> <p>$class_name and $boolexpr are required arguments, and specify the target class by name and the rule used to filter the objects the caller is interested in.</p> <p>$should_load is a flag indicating whether the Context should load objects satisfying the rule from external data sources. A true value means it should always ask the relevant data sources, even if the Context believes the requested data is in the object cache, A false but defined value means the Context should not ask the data sources for new data, but only return what is currently in the cache matching the rule. The value &quot;undef&quot; means the Context should use the value of its query_underlying_context property. If that is also undef, then it will use its own judgement about asking the data sources for new data, and will merge cached and external data as necessary to fulfill the request.</p> <p>$should_return_iterator is a flag indicating whether this method should return the objects directly as a list, or iterator function instead. If true, it returns a subref that returns one object each time it is called, and undef after the last matching object:</p>  <pre>  my $iter = $context-&gt;get_objects_for_class_and_rule(
                           'MyClass',
                           $rule,
                           undef,
                           1
                       );
  my @objs;
  while (my $obj = $iter-&gt;());
      push @objs, $obj;
  }
    </pre> </dd> 
<dt>has_changes</dt> 
<dd> <pre>  my $bool = $context-&gt;has_changes();
    </pre> <p>Returns true if any objects in the given Context's object cache (or the current Context if called as a class method) have any changes that haven't been saved to the underlying context.</p> </dd> 
<dt>commit</dt> 
<dd> <pre>  UR::Context-&gt;commit();
    </pre> <p>Causes all objects with changes to save their changes back to the underlying context. If the current context is a UR::Context::Transaction, then the changes will be applied to whatever Context the transaction is a part of. if the current context is a UR::Context::Process context, then commit() pushes the changes to the underlying UR::Context::Root context, meaning that those changes will be applied to the relevant data sources.</p> <p>In the usual case, where no transactions are in play and all data sources are RDBMS databases, calling commit() will cause the program to begin issuing SQL against the databases to update changed objects, insert rows for newly created objects, and delete rows from deleted objects as part of an SQL transaction. If all the changes apply cleanly, it will do and SQL &quot;commit&quot;, or &quot;rollback&quot; if not.</p> <p><b>commit()</b> returns true if all the changes have been safely transferred to the underlying context, false if there were problems.</p> </dd> 
<dt>rollback</dt> 
<dd> <pre>  UR::Context-&gt;rollback();
    </pre> <p>Causes all objects' changes for the current transaction to be reversed. If the current context is a UR::Context::Transaction, then the transactional properties of those objects will be reverted to the values they had when the transaction started. Outside of a transaction, object properties will be reverted to their values when they were loaded from the underlying data source. <b>rollback()</b> will also ask all the underlying databases to rollback.</p> </dd> 
<dt>clear_cache</dt> 
<dd> <pre>  UR::Context-&gt;clear_cache();
    </pre> <p>Asks the current context to remove all non-infrastructional data from its object cache. This method will fail and return false if any object has changes.</p> </dd> 
<dt>resolve_data_source_for_object</dt> 
<dd> <pre>  my $ds = $obj-&gt;resolve_data_source_for_object();
    </pre> <p>For the given $obj object, return the UR::DataSource instance that object was loaded from or would be saved to. If objects of that class do not have a data source, then it will return &quot;undef&quot;.</p> </dd> 
<dt>resolve_data_sources_for_class_meta_and_rule</dt> 
<dd> <pre>  my @ds = $context-&gt;resolve_data_sources_for_class_meta_and_rule($class_obj, $boolexpr);
    </pre> <p>For the given class metaobject and boolean expression (rule), return the list of data sources that will need to be queried in order to return the objects matching the rule. In most cases, only one data source will be returned.</p> </dd> 
<dt>infer_property_value_from_rule</dt> 
<dd> <pre>  my $value = $context-&gt;infer_property_value_from_rule($property_name, $boolexpr);
    </pre> <p>For the given boolean expression (rule), and a property name not mentioned in the rule, but is a property of the class the rule is against, return the value that property must logically have.</p> <p>For example, if this object is the only TestClass object where &quot;foo&quot; is the value 'bar', it can infer that the TestClass property &quot;baz&quot; must have the value 'blah' in the current context.</p>  <pre>  my $obj = TestClass-&gt;create(id =&gt; 1, foo =&gt; 'bar', baz=&gt; 'blah');
  my $rule = UR::BoolExpr-&gt;resolve('TestClass', foo =&gt; 'bar);
  my $val = $context-&gt;infer_property_value_from_rule('baz', $rule);
  # val now is 'blah'
    </pre> </dd> 
<dt>object_cache_size_highwater</dt> 
<dd> <pre>  UR::Context-&gt;object_cache_size_highwater(5000);
  my $highwater = UR::Context-&gt;object_cache_size_highwater();
    </pre> <p>Set or get the value for the Context's object cache pruning high water mark. The object cache pruner will be run during the next get() if the cache contains more than this number of prunable objects. See the &quot;Object Cache Pruner&quot; section below for more information.</p> </dd> 
<dt>object_cache_size_lowwater</dt> 
<dd> <pre>  UR::Context-&gt;object_cache_size_lowwater(5000);
  my $lowwater = UR::Context-&gt;object_cache_size_lowwater();
    </pre> <p>Set or get the value for the Context's object cache pruning high water mark. The object cache pruner will stop when the number of prunable objects falls below this number.</p> </dd> 
<dt>prune_object_cache</dt> 
<dd> <pre>  UR::Context-&gt;prune_object_cache();
    </pre> <p>Manually run the object cache pruner.</p> </dd> 
<dt>reload</dt> 
<dd> <pre>  UR::Context-&gt;reload($object);
  UR::Context-&gt;reload('Some::Class', 'property_name', value);
    </pre> <p>Ask the context to load an object's data from an underlying Context, even if the object is already cached. With a single parameter, it will use that object's ID parameters as the basis for querying the data source. &quot;reload&quot; will also accept a class name and list of key/value parameters the same as &quot;get&quot;.</p> </dd> 
<dt>_light_cache</dt> 
<dd> <pre>  UR::Context-&gt;_light_cache(1);
    </pre> <p>Turn on or off the light caching flag. Light caching alters the behavior of the object cache in that all object references in the cache are made weak by <b>Scalar::Util::weaken()</b>. This means that the application code must keep hold of any object references it wants to keep alive. Light caching defaults to being off, and must be explicitly turned on with this method.</p> </dd>
</dl> <h2>Custom observer aspects</h2>
<p>UR::Context sends signals for observers watching for some non-standard aspects.</p>
<dl> 
<dt>precommit</dt> 
<dd>After commit() has been called, but before any changes are saved to the data sources. The only parameters to the Observer's callback are the Context object and the aspect (&quot;precommit&quot;).</dd> 
<dt>commit</dt> 
<dd>After commit() has been called, and after an attempt has been made to save the changes to the data sources. The parameters to the callback are the Context object, the aspect (&quot;commit&quot;), and a boolean value indicating whether the commit succeeded or not.</dd> 
<dt>prerollback</dt> 
<dd>After rollback() has been called, but before and object state is reverted.</dd> 
<dt>rollback</dt> 
<dd>After rollback() has been called, and after an attempt has been made to revert the state of all the loaded objects. The parameters to the callback are the Context object, the aspect (&quot;rollback&quot;), and a boolean value indicating whether the rollback succeeded or not.</dd>
</dl> <h2>Data Concurrency</h2>
<p>Currently, the Context is optimistic about data concurrency, meaning that it does very little to prevent clobbering data in underlying Contexts during a <b>commit()</b> if other processes have changed an object's data after the Context has cached and object. For example, a database has an object with ID 1 and a property with value 'bob'. A program loads this object and changes the property to 'fred', but does not yet <b>commit()</b>. Meanwhile, another program loads the same object, changes the value to 'joe' and does <b>commit()</b>. Finally the first program calls <b>commit()</b>. The final value in the database will be 'fred', and no exceptions will be raised.</p>
<p>As part of the caching behavior, the Context keeps a record of what the object's state is as it's loaded from the underlying Context. This is how the Context knows what object have been changed during commit().</p>
<p>If an already cached object's data is reloaded as part of some other query, data consistency of each property will be checked. If there are no conflicting changes, then any differences between the object's initial state and the current state in the underlying Context will be applied to the object's notion of what it thinks its initial state is.</p>
<p>In some future release, UR may support additional data concurrency methods such as pessimistic concurrency: check that the current state of all changed (or even all cached) objects in the underlying Context matches the initial state before committing changes downstream. Or allowing the object cache to operate in write-through mode for some or all classes.</p> <h2>Internal Methods</h2>
<p>There are many methods in UR::Context meant to be used internally, but are worth documenting for anyone interested in the inner workings of the Context code.</p>
<dl> 
<dt>_create_import_iterator_for_underlying_context</dt> 
<dd> <pre>  $subref = $context-&gt;_create_import_iterator_for_underlying_context(
                          $boolexpr, $data_source, $serial_number
                      );
  $next_obj = $subref-&gt;();
    </pre> <p>This method is part of the object loading process, and is called by &quot;get_objects_for_class_and_rule&quot; when it is determined that the requested data does not exist in the object cache, and data should be brought in from another, underlying Context. Usually this means the data will be loaded from an external data source.</p> <p>$boolexpr is the UR::BoolExpr rule, usually from the application code.</p> <p>$data_source is the UR::DataSource that will be used to load data from.</p> <p>$serial_number is used by the object cache pruner. Each object loaded through this iterator will have $serial_number in its &quot;__get_serial&quot; hashref key.</p> <p>It works by first getting an iterator for the data source (the $db_iterator). It calls &quot;_resolve_query_plan_for_ds_and_bxt&quot; to find out how data is to be loaded and whether this request spans multiple data sources. It calls &quot;__create_object_fabricator_for_loading_template&quot; to get a list of closures to transform the primary data source's data into UR objects, and &quot;_create_secondary_loading_closures&quot; (if necessary) to get more closures that can load and join data from the primary to the secondary data source(s).</p> <p>It returns a subref that works as an iterator, loading and returning objects one at a time from the underlying context into the current context. It returns undef when there are no more objects to return.</p> <p>The returned iterator works by first asking the $db_iterator for the next row of data as a listref. Asks the secondary data source joiners whether there is any matching data. Calls the object fabricator closures to convert the data source data into UR objects. If any of the object requires subclassing, then additional importing iterators are created to handle that. Finally, the objects matching the rule are returned to the caller one at a time.</p> </dd> 
<dt>_resolve_query_plan_for_ds_and_bxt</dt> 
<dd> <pre>  my $query_plan = $context-&gt;_resolve_query_plan_for_ds_and_bxt(
                                    $data_source,
                                    $boolexpr_tmpl
                                );
  my($query_plan, @addl_info) = $context-&gt;_resolve_query_plan_for_ds_and_bxt(
                                                 $data_source,
                                                 $boolexpr_tmpl
                                             );
    </pre> <p>When a request is made that will hit one or more data sources, &quot;_resolve_query_plan_for_ds_and_bxt&quot; is used to call a method of the same name on the data source. It returns a hashref used by many other parts of the object loading system, and describes what data source to use, how to query that data source to get the objects, how to use the raw data returned by the data source to construct objects and how to resolve any delegated properties that are a part of the rule.</p> <p>$data_source is a UR::DataSource object ID. $coolexpr_tmpl is a UR::BoolExpr::Template object.</p> <p>In the common case, the query will only use one data source, and this method returns that data directly. But if the primary data source sets the &quot;joins_across_data_sources&quot; key on the data structure as may be the case when a rule involves a delegated property to a class that uses a different data source, then this methods returns an additional list of data. For each additional data source needed to resolve the query, this list will have three items:</p> </dd>
</dl> <dl> 
<dt>1.</dt> 
<dd>The secondary data source ID</dd> 
<dt>2.</dt> 
<dd>A listref of delegated UR::Object::Property objects joining the primary data source to this secondary data source.</dd> 
<dt>3.</dt> 
<dd>A UR::BoolExpr::Template rule template applicable against the secondary data source</dd>
</dl> 
<dl> 
<dt>_create_secondary_rule_from_primary</dt> 
<dd> <pre>  my $new_rule = $context-&gt;_create_secondary_rule_from_primary(
                               $primary_rule,
                               $delegated_properties,
                               $secondary_rule_tmpl
                           );
    </pre> <p>When resolving a request that requires multiple data sources, this method is used to construct a rule against applicable against the secondary data source. $primary_rule is the UR::BoolExpr rule used in the original query. $delegated_properties is a listref of UR::Object::Property objects as returned by &quot;<b>_resolve_query_plan_for_ds_and_bxt()</b>&quot; linking the primary to the secondary data source. $secondary_rule_tmpl is the rule template, also as returned by &quot;<b>_resolve_query_plan_for_ds_and_bxt()</b>&quot;.</p> </dd> 
<dt>_create_secondary_loading_closures</dt> 
<dd> <pre>  my($obj_importers, $joiners) = $context-&gt;_create_secondary_loading_closures(
                                               $primary_rule_tmpl,
                                               @addl_info);
    </pre> <p>When reolving a request that spans multiple data sources, this method is used to construct two lists of subrefs to aid in the request. $primary_rule_tmpl is the UR::BoolExpr::Template rule template made from the original rule. @addl_info is the same list returned by &quot;_resolve_query_plan_for_ds_and_bxt&quot;. For each secondary data source, there will be one item in the two listrefs that are returned, and in the same order.</p> <p>$obj_importers is a listref of subrefs used as object importers. They transform the raw data returned by the data sources into UR objects.</p> <p>$joiners is also a listref of subrefs. These closures know how the properties link the primary data source data to the secondary data source. They take the raw data from the primary data source, load the next row of data from the secondary data source, and returns the secondary data that successfully joins to the primary data. You can think of these closures as performing the same work as an SQL &quot;join&quot; between data in different data sources.</p> </dd> 
<dt>_cache_is_complete_for_class_and_normalized_rule</dt> 
<dd> <pre>  ($is_cache_complete, $objects_listref) =
      $context-&gt;_cache_is_complete_for_class_and_normalized_rule(
                    $class_name, $boolexpr
                );
    </pre> <p>This method is part of the object loading process, and is called by &quot;get_objects_for_class_and_rule&quot; to determine if the objects requested by the UR::BoolExpr $boolexpr will be found entirely in the object cache. If the answer is yes then $is_cache_complete will be true. $objects_listef may or may not contain objects matching the rule from the cache. If that list is not returned, then &quot;get_objects_for_class_and_rule&quot; does additional work to locate the matching objects itself via &quot;_get_objects_for_class_and_rule_from_cache&quot;</p> <p>It does its magic by looking at the $boolexpr and loosely matching it against the query cache $UR::Context::all_params_loaded</p> </dd> 
<dt>_get_objects_for_class_and_rule_from_cache</dt> 
<dd> <pre>  @objects = $context-&gt;_get_objects_for_class_and_rule_from_cache(
                           $class_name, $boolexpr
                       );
    </pre> <p>This method is called by &quot;get_objects_for_class_and_rule&quot; when _cache_is_complete_for_class_and_normalized_rule says the requested objects do exist in the cache, but did not return those items directly.</p> <p>The UR::BoolExpr $boolexpr contains hints about how the matching data is likely to be found. Its &quot;_context_query_strategy&quot; key will contain one of three values</p> </dd>
</dl> <dl> 
<dt>1. all</dt> 
<dd>This rule is against a class with no filters, meaning it should return every member of that class. It calls &quot;$class-&gt;all_objects_loaded&quot; to extract all objects of that class in the object cache.</dd> 
<dt>2. id</dt> 
<dd>This rule is against a class and filters by only a single ID, or a list of IDs. The request is fulfilled by plucking the matching objects right out of the object cache.</dd> 
<dt>3. index</dt> 
<dd>This rule is against one more more non-id properties. An index is built mapping the filtered properties and their values, and the cached objects which have those values. The request is fulfilled by using the index to find objects matching the filter.</dd> 
<dt>4. set intersection</dt> 
<dd>This is a group-by rule and will return a ::Set object.</dd>
</dl> 
<dl> 
<dt>_loading_was_done_before_with_a_superset_of_this_params_hashref</dt> 
<dd> <pre>  $bool = $context-&gt;_loading_was_done_before_with_a_superset_of_this_params_hashref(
                        $class_name,
                        $params_hashref
                    );
    </pre> <p>This method is used by &quot;_cache_is_complete_for_class_and_normalized_rule&quot; to determine if the requested data was asked for previously, either from a <b>get()</b> asking for a superset of the current request, or from a request on a parent class of the current request.</p> <p>For example, if a <b>get()</b> is done on a class with one param:</p>  <pre>  @objs = ParentClass-&gt;get(param_1 =&gt; 'foo');
    </pre> <p>And then later, another request is done with an additional param:</p>  <pre>  @objs2 = ParentClass-&gt;get(param_1 =&gt; 'foo', param_2 =&gt; 'bar');
    </pre> <p>Then the first request must have returned all the data that could have possibly satisfied the second request, and so the system will not issue a query against the data source.</p> <p>As another example, given those two previously done queries, if another <b>get()</b> is done on a class that inherits from ParentClass</p>  <pre>  @objs3 = ChildClass-&gt;get(param_1 =&gt; 'foo');
    </pre> <p>again, the first request has already loaded all the relevant data, and therefore won't query the data source.</p> </dd> 
<dt>_sync_databases</dt> 
<dd> <pre>  $bool = $context-&gt;_sync_databases();
    </pre> <p>Starts the process of committing all the Context's changes to the external data sources. <b>_sync_databases()</b> is the workhorse behind &quot;commit&quot;.</p> <p>First, it finds all objects with changes. Checks those changed objects for validity with &quot;$obj-&gt;invalid&quot;. If any objects are found invalid, then <b>_sync_databases()</b> will fail. Finally, it bins all the changed objects by data source, and asks each data source to save those objects' changes. It returns true if all the data sources were able to save the changes, false otherwise.</p> </dd> 
<dt>_reverse_all_changes</dt> 
<dd> <pre>  $bool = $context-&gt;_reverse_all_changes();
    </pre> <p><b>_reverse_all_changes()</b> is the workhorse behind &quot;rollback&quot;.</p> <p>For each class, it goes through each object of that class. If the object is a UR::Object::Ghost, representing a deleted object, it converts the ghost back to the live version of the object. For other classes, it makes a list of properties that have changed since they were loaded (represented by the &quot;db_committed&quot; hash key in the object), and reverts those changes by using each property's accessor method.</p> </dd>
</dl> <h2>The Object Cache</h2>
<p>The object cache is integral to the way the Context works, and also the main difference between UR and other ORMs. Other systems do no caching and require the calling application to hold references to any objects it is interested in. Say one part of the app loads data from the database and gives up its references, then if another part of the app does the same or similar query, it will have to ask the database again.</p>
<p>UR handles caching of classes, objects and queries to avoid asking the data sources for data it has loaded previously. The object cache is essentially a software transaction that sits above whatever database transaction is active. After objects are loaded, any changes, creations or deletions exist only in the object cache, and are not saved to the underlying data sources until the application explicitly requests a commit or rollback.</p>
<p>Objects are returned to the application only after they are inserted into the object cache. This means that if disconnected parts of the application are returned objects with the same class and ID, they will have references to the same exact object reference, and changes made in one part will be visible to all other parts of the app. An unchanged object can be removed from the object cache by calling its unload() method.</p>
<p>Since changes to the underlying data sources are effectively delayed, it is possible that the application's notion of the object's current state does not match the data stored in the data source. You can mitigate this by using the load() class or object method to fetch the latest data if it's a problem. Another issue to be aware of is if multiple programs are likely to commit conflicting changes to the same data, then whichever applies its changes last will win; some kind of external locking needs to be applied. Finally, if two programs attempt to insert data with the same ID columns into an RDBMS table, the second application's commit will fail, since that will likely violate a constraint.</p> <h3>Object Change Tracking</h3>
<p>As objects are loaded from their data sources, their properties are initialized with the data from the query, and a copy of the same data is stored in the object in its &quot;db_committed&quot; hash key. Anyone can ask the object for a list of its changes by calling &quot;$obj-&gt;changed&quot;. Internally, <b>changed()</b> goes through all the object's properties, comparing the current values in the object's hash with the same keys under 'db_committed'.</p>
<p>Objects created through the create() class method have no 'db_committed', and so the object knows it it a newly created object in this context.</p>
<p>Every time an object is retrieved with <b>get()</b> or through an iterator, it is assigned a serial number in its &quot;__get_serial&quot; hash key from the $UR::Context::GET_SERIAL counter. This number is unique and increases with each <b>get()</b>, and is used by the &quot;Object Cache Pruner&quot; to expire the least recently requested data.</p>
<p>Objects also track what parameters have been used to <b>get()</b> them in the hash &quot;$obj-&gt;{__load}&quot;. This is a copy of the data in &quot;$UR::Context::all_params_loaded-&gt;{$template_id}&quot;. For each rule ID, it will have a count of the number of times that rule was used in a <b>get()</b>.</p> <h3>Deleted Objects and Ghosts</h3>
<p>Calling <b>delete()</b> on an object is tracked in a different way. First, a new object is created, called a ghost. Ghost classes exist for every class in the application and are subclasses of UR::Object::Ghost. For example, the ghost class for MyClass is MyClass::Ghost. This ghost object is initialized with the data from the original object. The original object is removed from the object cache, and is reblessed into the UR::DeletedRef class. Any attempt to interact with the object further will raise an exception.</p>
<p>Ghost objects are not included in a <b>get()</b> request on the regular class, though the app can ask for them specifically using &quot;MyClass::Ghost-&gt;get(%params)&quot;.</p>
<p>Ghost classes do not have ghost classes themselves. Calling <b>create()</b> or <b>delete()</b> on a Ghost class or object will raise an exception. Calling other methods on the Ghost object that exist on the original, live class will delegate over to the live class's method.</p> <h3>all_objects_are_loaded</h3>
<p>$UR::Context::all_objects_are_loaded is a hashref keyed by class names. If the value is true, then &quot;_cache_is_complete_for_class_and_normalized_rule&quot; knows that all the instances of that class exist in the object cache, and it can avoid asking the underlying context/datasource for that class' data.</p> <h3>all_params_loaded</h3>
<p>$UR::Context::all_params_loaded is a two-level hashref. The first level is template (UR::BoolExpr::Template) IDs. The second level is rule (UR::BoolExpr) IDs. The values are how many times that class and rule have been involved in a <b>get()</b>. This data is used by &quot;_loading_was_done_before_with_a_superset_of_this_params_hashref&quot; to determine if the requested data will be found in the object cache for non-id queries.</p> <h3>all_objects_loaded</h3>
<p>$UR::Context::all_objects_loaded is a two-level hashref. The first level is class names. The second level is object IDs. Every time an object is created, defined or loaded from an underlying context, it is inserted into the &quot;all_objects_loaded&quot; hash. For queries involving only ID properties, the Context can retrieve them directly out of the cache if they appear there.</p>
<p>The entire cache can be purged of non-infrastructional objects by calling &quot;clear_cache&quot;.</p> <h3>Object Cache Pruner</h3>
<p>The default Context behavior is to cache all objects it knows about for the entire life of the process. For programs that churn through large amounts of data, or live for a long time, this is probably not what you want.</p>
<p>The Context has two settings to loosely control the size of the object cache. &quot;object_cache_size_highwater&quot; and &quot;object_cache_size_lowwater&quot;. As objects are created and loaded, a count of uncachable objects is kept in $UR::Context::all_objects_cache_size. The first part of &quot;get_objects_for_class_and_rule&quot; checks to see of the current size is greater than the highwater setting, and call &quot;prune_object_cache&quot; if so.</p>
<p><b>prune_object_cache()</b> works by looking at what $UR::Context::GET_SERIAL was the last time it ran, and what it is now, and making a guess about what object serial number to use as a guide for removing objects by starting at 10% of the difference between the last serial and the current value, called the target serial.</p>
<p>It then starts executing a loop as long as $UR::Context::all_objects_cache_size is greater than the lowwater setting. For each uncachable object, if its &quot;__get_serial&quot; is less than the target serial, it is weakened from any UR::Object::Indexes it may be a member of, and then weakened from the main object cache, $UR::Context::all_objects_loaded.</p>
<p>The application may lock an object in the cache by calling &quot;__strengthen__&quot; on it, Likewise, the app may hint to the pruner to throw away an object as soon as possible by calling &quot;__weaken__&quot;.</p> <h2>SEE ALSO</h2>
<p>UR::Context::Root, UR::Context::Process, UR::Object, UR::DataSource, UR::Object::Ghost, UR::Observer</p>
