---
title: "UR::Object(3)"
name: "ur-object"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object/"
description: "UR::Object – transactional, queryable, process-independent entities"
---

<p>UR::Object – transactional, queryable, process-independent entities</p> <h2>SYNOPSIS</h2>
<p>Create a new object in the current context, and return it:</p><pre><code>  $elmo = Acme::Puppet-&gt;create(
    name =&gt; 'Elmo',
    father =&gt; $ernie,
    mother =&gt; $bigbird,
    jobs =&gt; [$dance, $sing],
    favorite_color =&gt; 'red',
  );</code></pre><p>Plain accessors work in the typial fashion:</p><pre><code>  $color = $elmo-&gt;favorite_color();</code></pre><p>Changes occur in a transaction in the current context:</p><pre><code>  $elmo-&gt;favorite_color('blue');</code></pre><p>Non-scalar (has_many) properties have a variety of accessors:</p><pre><code>  @jobs = $elmo-&gt;jobs();
  $jobs = $elmo-&gt;job_arrayref();
  $set  = $elmo-&gt;job_set();
  $iter = $elmo-&gt;job_iterator();
  $job  = $elmo-&gt;add_job($snore);
  $success = $elmo-&gt;remove_job($sing);</code></pre><p>Query the current context to find objects:</p><pre><code>  $existing_obj  = Acme::Puppet-&gt;get(name =&gt; 'Elmo');
  # same reference as $existing_obj
  @existing_objs = Acme::Puppet-&gt;get(
    favorite_color =&gt; ['red','yellow'],
  );
  # this will not get elmo because his favorite color is now blue
  @existing_objs = Acme::Puppet-&gt;get(job =&gt; $snore);
  # this will return $elmo along with other puppets that snore,
  # though we haven't saved the change yet..</code></pre><p>Save our changes:</p><pre><code>  UR::Context-&gt;current-&gt;commit;</code></pre><p>Too many puppets...:</p><pre><code>  $elmo-&gt;delete;
  $elmo-&gt;play; # this will throw an exception now
  $elmo = Acme::Puppet-&gt;get(name =&gt; 'Elmo'); # this returns nothing now</code></pre><p>Just kidding:</p><pre><code>  UR::Context-&gt;current-&gt;rollback; # not a database rollback, an in-memory undo</code></pre><p>All is well:</p><pre><code>  $elmo = Acme::Puppet-&gt;get(name =&gt; 'Elmo'); # back again!</code></pre><h2>DESCRIPTION</h2>
<p>UR::Objects are transactional, queryable, representations of entities, built to maintain separation between the physical reference in a program, and the logical entity the reference represents, using a well-defined interface.</p>
<p>UR uses that separation to automatically handle I/O. It provides a query API, and manages the difference between the state of entities in the application, and their state in external persistence systems. It aims to do so transparently, keeping I/O logic orthogonally to &quot;business logic&quot;, and hopefully making code around I/O unnecessary to write at all for most programs.</p>
<p>Rather than explicitly constructing and serializing/deserializing objects, the application layer just requests objects from the current &quot;context&quot;, according to their characteristics. The context manages database connections, object state changes, references, relationships, in-memory transactions, queries and caching in tunable ways.</p>
<p>Accessors dynamically fabricate references lazily, as needed through the same query API, so objects work as the developer would traditionally expect in most cases. The goal of UR::Object is that your application doesn't have to do data management. Just ask for what you want, use it, and let it go.</p>
<p>UR::Objects support full reflection and meta-programming. Its meta-object layer is fully self-bootstrapping (most classes of which UR is composed are themselves UR::Objects), so the class data can introspect itself, such that even classes can be created within transactions and discarded.</p> <h2>INHERITANCE</h2>
<pre>  UR::ModuleBase    Basic error, warning, and status messages for modules in UR.
    UR::Object      This class - general OO transactional OO features
</pre> <h2>WRITING CLASSES</h2>
<p>See UR::Manual::Tutorial for a narrative explanation of how to write clases.</p>
<p>For a complete reference see UR::Manual::WritingClasses.</p>
<p>For the meta-object API see UR::Object::Type.</p>
<p>A simple example, declaring the class used above:</p>

<pre>  class Acme::Puppet {
      id_by =&gt; 'name',
      has_optional =&gt; [
          father =&gt; { is =&gt; 'Acme::Puppet' },
          mother =&gt; { is =&gt; 'Acme::Puppet' },
          jobs   =&gt; { is =&gt; 'Acme::Job', is_many =&gt; 1 },
      ]
  };
</pre>
<p>You can also declare the same API, but specifying additional internal details to make database mapping occur the way you'd like:</p>

<pre>  class Acme::Puppet {
      id_by =&gt; 'name',
      has_optional =&gt; [
          father =&gt; { is =&gt; 'Acme::Puppet', id_by =&gt; 'father_id' },
          mother =&gt; { is =&gt; 'Acme::Puppet', id_by =&gt; 'mother_id' },
      },
      has_many_optional =&gt; [
          job_assignments =&gt; { is =&gt; 'Acme::PuppetJob', im_its =&gt; 'puppet' },
          jobs            =&gt; { is =&gt; 'Acme::Job', via =&gt; 'job_assignments', to =&gt; 'job'  },
      ]
  };
</pre> <h2>CONSTRUCTING OBJECTS</h2>
<p>New objects are returned by <b>create()</b> and <b>get()</b>, which delegate to the current context for all object construction.</p>
<p>The <b>create()</b> method will always create something new or will return undef if the identity is already known to be in use.</p>
<p>The <b>get()</b> method lets the context internally decide whether to return a cached reference for the specified logical entities or to construct new objects by loading data from the outside.</p> <h2>METHODS</h2>
<p>The examples below use $obj where an actual object reference is required, and SomeClass where the class name can be used. In some cases the example in the synopsisis is continued for deeper illustration.</p> <h3>Base API</h3>
<dl> 
<dt>get</dt> 
<dd> <pre>  $obj = SomeClass-&gt;get($id);
  $obj = SomeClass-&gt;get(property1 =&gt; value1, ...);
  @obj = SomeClass-&gt;get(property1 =&gt; value1, ...);
  @obj = SomeClass-&gt;get('property1 operator1' =&gt; value1, ...);
    </pre> <p>Query the current context for objects.</p> <p>It turns the passed-in parameters into a UR::BoolExpr and returns all objects of the given class which match. The current context determines whether the request can be fulfilled without external queries. Data is loaded from underlying database(s) lazliy as needed to fulfuill the request.</p> <p>In the simplest case of requesting an object by id which is cached, the call to <b>get()</b> is an immediate hash lookup, and is very fast.</p> <p>See UR::Manual::Queries, or look at UR::Object::Set, UR::BoolExpr, and UR::Context for details.</p> <p>If called in scalar context and more than one object matches the given parameters, <b>get()</b> will raise an exception through &quot;die&quot;.</p> </dd> 
<dt>create</dt> 
<dd> <pre>  $obj = SomeClass-&gt;create(
    property1 =&gt; $value1,
    properties2 =&gt; \@values2,
  );
    </pre> <p>Create a new entity in the current context, and return a reference to it.</p> <p>The only required property to create an object is the &quot;id&quot;, and that is only required for objects which do not autogenerate their own ids. This requirement may be overridden in subclasses to be more restrictive.</p> <p>If entities of this type persist in an underlying context, the entity will not appear there until commit. (i.e. no insert is done until just before a real database commit) The object in question does not need to pass its own constraints when initially created, but must be fully valid before the transaction which created it commits.</p> </dd> 
<dt>delete</dt> 
<dd> <pre>  $obj-&gt;delete
    </pre> <p>Deletes an object in the current context.</p> <p>The $obj reference will be garbage collected at the discretion of the Perl interpreter as soon as possible. Any attempt to use the reference after <b>delete()</b> is called will result in an exception.</p> <p>If the represented entity was loaded from the parent context (i.e. persistent database objects), it will not be deleted from that context (the database) until commit is called. The commit call will do both the delete and the commit, presuming the complete save works across all involved data sources.</p> <p>Should the transaction roll-back, the deleted object will be re-created in the current context, and a fresh reference will later be returnable by <b>get()</b>. See the documentation on UR::Context for details on how deleted objects are rememberd and removed later from the database, and how deleted objects are re-constructed on STM rollback.</p> </dd> 
<dt>copy</dt> 
<dd> <pre>  $obj-&gt;copy(%overrides)
    </pre> <p>Copies the existing $obj by copying the values of all direct properties, except for ID properties, to a newly created object of the same type. A list of params and values may be provided as overrides to the existing values or to specify an ID.</p> </dd> 
<dt>class</dt> 
<dd> <pre> $class_name = $obj-&gt;class;
 $class_name = SomeClass-&gt;class;
    </pre> <p>Returns the name of the class of the object in question. See __meta__ below for the class meta-object.</p> </dd> 
<dt>id</dt> 
<dd> <pre> $id = $obj-&gt;id;
    </pre> <p>The unique identifier of the object within its class.</p> <p>For database-tracked entities this is the primary key value, or a composite blob containing the primary key values for multi-column primary keys.</p> <p>For regular objects private to the process, the default id embeds the hostname, process ID, and a timestamp to uniquely identify the UR::Context::Process object which is its final home.</p> <p>When inheritance is involved beneath UR::Object, the 'id' may identify the object within the super-class as well. It is also possible for an object to have a different id upon sub-classification.</p> </dd>
</dl> <h3>Accessors</h3>
<p>Every relationship declared in the class definition results in at least one accesor being generated for the class in question.</p>
<p>Identity properties are read-only, while non-identity properties are read-write unless is_mutable is explicitly set to false.</p>
<p>Assigning an invalid value is allowed temporarily, but the current transaction will be in an invalid state until corrected, and will not be commitable.</p>
<p>The return value of an the accessor when it mutates the object is the value of the property after the mutation has occurred.</p>
<p><i>Single-value property accessors:</i></p>
<p>By default, properties are expected to return a single value.</p>
<dl> 
<dt>NAME</dt> 
<dd>Regular accessors have the same name as the property, as declared, and also work as mutators as is commonly expected:  <pre>  $value = $obj-&gt;property_name;
  $obj-&gt;property_name($new_value);
    </pre> <p>When the property is declared with id_by instead of recording the refereince, it records the id of the object automatically, such that both will return different values after either changes.</p> </dd>
</dl>
<p><i>Muli-value property accessors:</i></p>
<p>When a property is declared with the &quot;is_many&quot; flag, a variety of accessors are made available on the object. See &quot;UR::Manual::WritingClasses&quot; for more details on the ways to declare relationships between objects when writing classes.</p>
<p>Using the example from the synopsis:</p>
<dl> 
<dt>NAMEs (the property name pluralized)</dt> 
<dd>A &quot;has_many&quot; relationship is declared using the plural form of the relationship name. An accessor returning the list of property values is generated for the class. It is usable with or without additional filters:  <pre>  @jobs = $elmo-&gt;jobs();
  @fun_jobs = $elmo-&gt;jobs(is_fun =&gt; 1);
    </pre> <p>The singular name is used for the remainder of the accessors...</p> </dd> 
<dt>NAME (the property name in singular form)</dt> 
<dd>Returns one item from the group, which must be specified in parameters. If more than one item is matched, an exception is thrown via <b>die()</b>:  <pre> $job = $elmo-&gt;job(name =&gt; 'Sing');
 $job = $elmo-&gt;job(is_fun =&gt; 1);
 # die: too many things are fun for Elmo
    </pre> </dd> 
<dt>NAME_list</dt> 
<dd>The default accessor is available as *_list. Usable with or without additional filters:  <pre>  @jobs = $elmo-&gt;job_list();
  @fun_jobs = $elmo_&gt;job_list(is_fun =&gt; 1);
    </pre> </dd> 
<dt>NAME_set</dt> 
<dd>Return a UR::Object::Set value representing the values with *_set:  <pre>  $set  = $elmo-&gt;job_set();
  $set  = $elmo-&gt;job_set(is_hard =&gt; 1);
    </pre> </dd> 
<dt>NAME_iterator</dt> 
<dd>Create a new iterator for the set of property values with *_iterator:  <pre>  $iter = $elmo-&gt;job_iterator();
  $iter = $elmo-&gt;job_iterator(is_fun =&gt; 1, -order_by =&gt; ['name]);
  while($obj = $iter-&gt;next()) { ... }
    </pre> </dd> 
<dt>add_NAME</dt> 
<dd>Add an item to the set of values with add_*:  <pre>  $added  = $elmo-&gt;add_job($snore);
    </pre> <p>A variation of the above will construt the item and add it at once. This second form of add_* automatically would identify that the line items also reference the order, and establish the correct converse relationship automatically.</p>  <pre>  @lines = $order-&gt;lines;
  # 2 lines, for instance
  $line = $order-&gt;add_line(
     product =&gt; $p,
     quantity =&gt; $q,
  );
  print $line-&gt;num;
  # 3, if the line item has a multi-column primary key with auto_increment on the 2nd column called num
    </pre> </dd> 
<dt>remove_NAME</dt> 
<dd>Items can be removed from the assigned group in a way symetrical with how they are added:  <pre>  $removed = $elmo-&gt;remove_job($sing);
    </pre> </dd>
</dl> <h3>Extended API</h3>
<p>These methods are available on any class defined by UR. They are convenience methods around UR::Context, UR::Object::Set, UR::BoolExpr, UR::Object::View, UR::Observer and Mock::Object.</p>
<dl> 
<dt>create_iterator</dt> 
<dd> <pre>  $iter = SomeClass-&gt;create_iterator(
    property1 =&gt; $explicit_value,
    property2 =&gt; \@my_in_clause,
    'property3 like' =&gt; 'some_pattern_with_%_as_wildcard',
    'property4 between' =&gt; [$low,$high],
  );
  while (my $obj = $iter-&gt;next) {
    ...
  }
    </pre> <p>Takes the same sort of parameters as <b>get()</b>, but returns a UR::Object::Iterator for the matching objects.</p> <p>The <b>next()</b> method will return one object from the resulting set each time it is called, and undef when the results have been exhausted.</p> <p>&quot;UR::Object::Iterator&quot; instances are normal object references in the current process, not context-oriented UR::Objects. They vanish upon dereference, and cannot be retrieved by querying the context.</p> <p>When using an iterator, the system attempts to return objects matching the params at the time the iterator is created, even if those objects do not match the params at the time they are returned from <b>next()</b>. Consider this case:</p>  <pre>  # many objects in the DB match this
  my $iter = SomeClass-&gt;create_iterator(job =&gt; 'cleaner');
  my $an_obj = SomeClass-&gt;get(job =&gt; 'cleaner', id =&gt; 1);
  $an_obj-&gt;job('messer-upper');    # This no longer matches the iterator's params
  my @iter_objs;
  while (my $o = $iter-&gt;next) {
      push @iter_objs, $o;
  }
    </pre> <p>At the end, @iter_objs will contain several objects, including the object with id 1, even though its job is no longer 'cleaner'. However, if an object matching the iterator's params is deleted between the time the iterator is created and the time <b>next()</b> would return that object, then <b>next()</b> will throw an exception.</p> </dd> 
<dt>define_set</dt> 
<dd> <pre> $set = SomeClass-&gt;define_set(
    property1 =&gt; $explicit_value,
    property2 =&gt; \@my_in_clause,
    'property3 like' =&gt; 'some_pattern_with_%_as_wildcard',
    'property4 between' =&gt; [$low,$high],
 );
 @subsets = $set-&gt;group_by('property3','property4');
 @some_members = $subsets[0]-&gt;members;
    </pre> <p>Takes the same sort of parameters as <b>get()</b>, but returns a set object.</p> <p>Sets are lazy, and only query underlying databases as much as necessary. At any point in time the <b>members()</b> method returns all matches to the specified parameters.</p> <p>See UR::Object::Set for details.</p> </dd> 
<dt>define_boolexpr</dt> 
<dd> <pre> $bx = SomeClass-&gt;define_boolexpr(
    property1 =&gt; $explicit_value,
    property2 =&gt; \@my_in_clause,
    'property3 like' =&gt; 'some_pattern_with_%_as_wildcard',
    'property4 between' =&gt; [$low,$high],
 );
 $bx-&gt;evaluate($obj1); # true or false?
    </pre> <p>Takes the same sort of parameters as <b>get()</b>, but returns a UR::BoolExpr object.</p> <p>The boolean expression can be used to evaluate other objects to see if they match the given condition. The &quot;id&quot; of the object embeds the complete &quot;where clause&quot;, and as a semi-human-readable blob, such is reconstitutable from it.</p> <p>See UR::BoolExpr for details on how to use this to do advanced work on defining sets, comparing objects, creating query templates, adding object constraints, etc.</p> </dd> 
<dt>add_observer</dt> 
<dd> <pre> $o = $obj1-&gt;add_observer(
    aspect =&gt; 'someproperty'
    callback =&gt; sub { print &quot;change!\n&quot; },
 );
 $obj1-&gt;property1('new value');
 # observer callback fires....
 $o-&gt;delete;
    </pre> <p>Adds an observer to an object, monitoring one or more of its properties for changes.</p> <p>The specified callback is fired upon property changes which match the observation request.</p> <p>See UR::Observer for details.</p> </dd> 
<dt>create_mock</dt> 
<dd> <pre> $mock = SomeClass-&gt;create_mock(
    property1 =&gt; $value,
    method1 =&gt; $return_value,
 );
    </pre> <p>Creates a mock object using using the class meta-data for &quot;SomeClass&quot; via Mock::Object.</p> <p>Useful for test cases.</p> </dd>
</dl> <h3>Meta API</h3>
<p>The following methods allow the application to interrogate UR for information about the object in question.</p>
<dl> 
<dt>__meta__</dt> 
<dd> <pre>  $class_obj = $obj-&gt;__meta__();
    </pre> <p>Returns the class metadata object for the given object's class. Class objects are from the class UR::Object::Type, and hold information about the class' properties, data source, relationships to other classes, etc.</p> </dd> 
<dt>__extend_namespace__</dt> 
<dd> <pre>  package Foo::Bar;
  class Foo::Bar { has =&gt; ['stuff','things'] };
  sub __extend_namespace__ {
     my $class = shift;
     my $ext = shift;
     return class {$class . '::' . $ext} { has =&gt; ['more'] };
  }
    </pre> <p>Dynamically generate new classes under a given namespace. This is called automatically by UR::ModuleLoader when an unidentified class name is used.</p> <p>If Foo::Bar::Baz is not a UR class, and this occurs:</p>  <pre>  Foo::Bar::Baz-&gt;some_method()
    </pre> <p>This is called:</p>  <pre>  Foo::Bar-&gt;__extend_namespace__(&quot;Baz&quot;)
    </pre> <p>If it returns a new class meta, the code will proceed on as though the class had always existed.</p> <p>If Foo::Bar does not exist, the above will be called recursively:</p>  <pre>  Foo-&gt;__extend_namespace__(&quot;Bar&quot;)
    </pre> <p>If Foo::Bar, whether loaded or generated, cannot extend itself for &quot;Baz&quot;, the loader will go up the tree before giving up. This means a top-level module could dynamically define classes for any given class name used under it:</p>  <pre>  Foo-&gt;__extend_namespace__(&quot;Bar::Baz&quot;)
    </pre> </dd> 
<dt>__errors__</dt> 
<dd> <pre>  @tags = $obj-&gt;__errors__()
    </pre> <p>Return a list of UR::Object::Tag values describing the issues which would prevent a commit in the current transaction.</p> <p>The base implementation check the validity of an object by applying any constraints layed out in the class such as making sure any non-optional properties contain values, numeric properties contain numeric data, and properties with enumerated values only contain valid values.</p> <p>Sub-classes can override this method to add additional validity checking.</p> </dd> 
<dt>__display_name__</dt> 
<dd> <pre> $text = $obj-&gt;__display_name__;
 # the class and id of $obj, by default
 $text = $line_item-&gt;__display_name__($order);
    </pre> <p>Stringifies an object. Some classes may choose to actually overload the stringification operator with this method. Even if they do not, this method will still attempt to identify this object in text form. The default returns the class name and id value of the object within a string.</p> <p>It can be overridden to do a more nuanced job. The class might also choose to overload the stringification operator itself with this method, but even if it doesn not the system will presume this method can be called directly on an object for reasonable stringificaiton.</p> </dd> 
<dt>__context__</dt> 
<dd> <pre> $c = $self-&gt;__context__;
    </pre> <p>Return the UR::Context for the object reference in question.</p> <p>In UR, a &quot;context&quot; handles connextions between objects, instead of relying on having objects directly reference each other. This allows an object to have a relationship with a large number of other logical entities, without having a &quot;physical&quot; reference present within the process in question.</p> <p>All attempts to resolve non-primitive attribute access go through the context.</p> </dd>
</dl> <h3>Extension API</h3>
<p>These methods are primarily of interest for debugging, for test cases, and internal UR development.</p>
<p>They are likely to change before the 1.0 release.</p>
<dl> 
<dt>__signal_change__</dt> 
<dd>Called by all mutators to tell the current context about a state change.</dd> 
<dt>__changes__</dt> 
<dd> <pre>  @tags = $obj-&gt;__changes__()
  @tags = $obj-&gt;__changes__('prop1', 'prop2', ...)
    </pre> <p>Return a list of changes present on the object _directly_. This is really only useful internally because the boundary of the object is internal/subjective. Callers may also request only changes to particular properties.</p> <p>Changes to objects' properties are tracked by the system. If an object has been changed since it was defined or loaded from its external data source, then <b>changed()</b> will return a list of UR::Object::Tag objects describing which properties have been changed.</p> <p>Work is in-progress on an API to request the portion of the changes in effect in the current transaction which would impact the return value of a given list of properties. This would be directly usable by a view/observer.</p> </dd> 
<dt>__define__</dt> 
<dd>This is used internally to &quot;virtually load&quot; things. Simply assert they already existed externally, and act as though they were just loaded... It is used for classes defined in the source code (which is the default) by the &quot;class {}&quot; magic instead of in some database, as we'd do for regular objects.</dd> 
<dt>__strengthen__</dt> 
<dd> <pre>  $obj-&gt;__strengthen__();
    </pre> <p>Mark this object as unloadable by the object cache pruner.</p> <p>UR objects are normally tracked by the current Context for the life of the application, but the programmer can specify a limit to cache size, in which case old, unchanged objects are periodically pruned from the cache. If <b>strengthen()</b> is called on an object, it will effectively be locked in the cache, and will not be considered for pruning.</p> <p>See UR::Context for more information about the pruning mechanism.</p> </dd> 
<dt>is_strengthened</dt> 
<dd>Check if an object has been stengthened, &quot;__stengthen__&quot;.</dd> 
<dt>__weaken__</dt> 
<dd> <pre>  $obj-&gt;__weaken__();
    </pre> <p>Give a hint to the object cache pruner that this instance is not going to be used in the application in the future, and should be removed with preference when pruning the cache.</p> </dd> 
<dt>is_weakened</dt> 
<dd>Check if an object has been weakened, &quot;__weaken__&quot;.</dd> 
<dt>DESTROY</dt> 
<dd>Perl calls this method on any object before garbage collecting it. It should never by called by your application explicitly. <p>The DESTROY handler is overridden in UR::Object. If you override it in a subclass, be sure to call $self-&gt;<b>SUPER::DESTROY()</b> before exiting your override, or errors will occur.</p> </dd>
</dl> <h2>ERRORS, WARNINGS and STATUS MESSAGES</h2>
<p>When an error occurs which is &quot;exceptional&quot; the API will throw an exception via <b>die()</b>.</p>
<p>In some cases, when the possibility of failure is &quot;not-exceptional&quot;, the method will simply return false. In scalar context this will be undef. In list context an empty list.</p>
<p>When there is ambiguity as to whether this is an error or not (<b>get()</b> for instance, might simply match zero items, ...or fail to understand your parameters), an exception is used.</p>
<dl> 
<dt>error_message</dt> 
<dd>The standard way to convey the error which has occurred is to set -&gt;<b>error_message()</b> on the object. This will propagate to the class, and through its inheritance. This is much like DBI's errstr method, which affects the handle on which it was called, its source handle, and the DBI package itself.</dd> 
<dt>warning_message</dt> 
<dd>Calls to warning_message also record themselves on the object in question, and its class(es). <p>They also emit a standard Perl <b>warn()</b>, which will invoke $SIG{__WARN__};</p> </dd> 
<dt>status_message</dt> 
<dd>Calls to status_message are also recorded on the object in question. They can be monitored through hooks, as can the other messages.</dd>
</dl>
<p>See UR::ModuleBase for more information.</p> <h2>SEE ALSO</h2>
<p>UR, UR::Object::Type, UR::Context</p>
<p>UR::Maual::Tutorial, UR::Manual::WritingClasses, UR::Manual::Queries, UR::Manual::Transactions</p>
<p>UR::ObjectDeprecated contains additional methods which are deprecated in the API.</p>
