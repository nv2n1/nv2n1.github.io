---
title: "UR::Object::Type(3)"
name: "ur-object-type"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-type/"
description: "UR::Object::Type – a meta-class for any class or primitive type"
---

<p>UR::Object::Type – a meta-class for any class or primitive type</p> <h2>SYNOPSIS</h2>
<pre><code>    use UR;
    class MyClass {
        is =&gt; ['ParentClass1', 'ParentClass2'],
        id_by =&gt; [
            id_prop1    =&gt; { is =&gt; 'Integer' },
            id_prop2    =&gt; { is =&gt; 'String' },
        ],
        has =&gt; [
            property_a  =&gt; { is =&gt; 'String' }
            property_b  =&gt; { is =&gt; 'Integer', is_optional =&gt; 1 },
        ],
    };
    my $meta = MyClass-&gt;__meta__;
    
    my @parent_class_metas = $meta-&gt;parents();
    # 2 meta objects, see UR::Object::Property
    my @property_meta = $meta-&gt;properties();
    # N properties (4, +1 from UR::Object, +? from ParentClass1 and ParentClass2)
    
    $meta-&gt;is_abstract;
    $meta-&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>UR::Object::Type implements the class behind the central metadata in the UR class framework. It contains methods for introspection and manipulation of related class data.</p>
<p>A UR::Object::Type object describes UR::Object, and also every subclass of UR::Object.</p> <h2>INHERITANCE</h2>
<p>In addition to describing UR::Object an each of its subclasses, UR::Object::Type is _itself_ a subclass of UR::Object. This means that the same query APIs used for regular objects can be used for meta objects.</p>

<pre>   UR::Object  -&gt; has-meta -&gt; UR::Object::Type
          A                         |
          \                        / 
           \-----&lt;- is-a  &lt;-------/
</pre>
<p>Further, new classes which generate a new UR::Objec::Type, also generate a new subclass for the meta-class. This means that each new class can have private meta methods, (ala Ruby).</p>
<p>This means that extensions to a meta-class, apply to the meta-class of its derivatives.</p>

<pre>     Regular                    Meta-Class 
     Entity                     Singleton
     -------                    ----------
    Greyhound   has-meta -&gt;   Greyhound::Type
        |                          |
        V                          V
      is-a                       is-a 
        |                          |
        V                          V
       Dog      has-meta -&gt;    Dog::Type
        |                          |
        V                          V
      is-a                       is-a
        |                          |
        V                          V
      Animal    has-meta -&gt;   Animal::Type        
        |                          |
        V                          V
      is-a                       is-a
        |                          |     /-----------------\
        V                          V     V                 |
   UR::Object   has-meta -&gt;   UR::Object::Type   has-meta -/ 
          A                      is-a
          |                        |
           \______________________/
</pre> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>&quot;class&quot;</dt> 
<dd> <pre>  class MyClass1 {};
  class MyClass2 { is =&gt; 'MyClass1' };
  class MyClass3 {
      is =&gt; ['Parent1','Parent2'],
      is_abstract =&gt; 1,
      is_transient =&gt; 1,
      has =&gt; [ qw/p1 p2 p3/ ],
      doc =&gt; 'woo hoo!'
  };
    </pre> <p>The primary constructor is not a method on this class at all. UR catches &quot;class SOMENAME { ... }&quot; and calls <b>define()</b> with the parameters.</p> </dd> 
<dt>define</dt> 
<dd> <pre>  my $class_obj = UR::Object::Type-&gt;define(
                      class_name =&gt; 'MyClass',
                      ...
                  );
    </pre> <p>Register a class with the system. The given class_name must be unique within the application. As a side effect, a new Perl namespace will be created for the class's name, and methods will be injected into that namespace for any of the class properties. Other types of metadata objects will get created to manage the properties and relationships to other classes. See the UR::Object::Type::Initializer documentation for more information about the parameters define() accepts.</p> </dd> 
<dt>create</dt> 
<dd> <pre>  my $class_obj = UR::Object::Type-&gt;create(
                      class_name =&gt; 'Namespace::MyClass',
                      ...
                  );
    </pre> <p>Create a brand new class within an already existing UR namespace. create() takes all the same parameters as define(). Another side effect of create is that when the application commits its Context, a new Perl module will be created to implement the class, complete with a class definition.</p> <p>Applications will not normally use <b>create()</b>.</p> </dd>
</dl> <h2>PROPERTIES</h2>
<p>Each property has a method of the same name</p> <h3>External API</h3>
<dl> 
<dt>class_name</dt> 
<dd> <pre>    $name = $class_obj-&gt;class_name
    </pre> <p>The name of the class. Class names are unique within a UR namespace and an application.</p> <p>This is symmetrical with $class_obj = $name-&gt;__meta__.</p> </dd> 
<dt>properties</dt> 
<dd> <pre>  @all = $class_obj-&gt;properties();
  
  @some = $class_obj-&gt;properties(
      'is                    =&gt; ['Text','Number']
      'doc like'             =&gt; '%important%',
      'property_name like'   =&gt; 'someprefix_%',
  );
    </pre> <p>Access the related property meta-objects for all properties of this class. It includes the properties of any parent classes which are inherited by this class.</p> <p>See UR::Object::Property for details.</p> </dd> 
<dt>property</dt> 
<dd> <pre>  $property_meta = $class_obj-&gt;property('someproperty');
    </pre> <p>The singular version of the above. A single argument, as usual, is treated as the remainder of the ID, and will select a property by name.</p> </dd> 
<dt>namespace</dt> 
<dd> <pre>  $namespace_name = $class_obj-&gt;namespace
    </pre> <p>Returns the name of the class's UR namespace.</p> </dd> 
<dt>doc</dt> 
<dd> <pre>  $doc = $class_obj-&gt;doc
    </pre> <p>A place to put general class-specific notes.</p> </dd> 
<dt>data_source_id</dt> 
<dd> <pre>  $ds_id = $class_obj-&gt;data_source_id
    </pre> <p>The name of the external data source behind this class. Classes without data sources cannot be saved and exist only during the life of the application. data_source_id will resolve to an UR::DataSource id.</p> </dd> 
<dt>table_name</dt> 
<dd> <pre>  $table_name = $class_object-&gt;table_name
    </pre> <p>For classes with data sources, this is the name of the table within that data source. This is usually a table in a relational database.</p> <p>At a basic level, it is a storage directive interpreted by the data_source, and may or may not related to a storage table at that level.</p> </dd> 
<dt>is_abstract</dt> 
<dd> <pre>  $bool = $class_obj-&gt;is_abstract
    </pre> <p>A flag indicating if this is an abstract class. Abstract classes cannot have instances, but can be inherited by other classes.</p> </dd> 
<dt>is_final</dt> 
<dd> <pre>  $bool = $class_obj-&gt;is_final
    </pre> <p>A flag indicating if this class cannot have subclasses.</p> </dd> 
<dt>is_singleton</dt> 
<dd> <pre>  $bool = $class_obj-&gt;is_singleton
    </pre> <p>A flag indicating whether this is a singleton class. If true, the class will inherit from UR::Singleton.</p> </dd> 
<dt>is_transactional</dt> 
<dd> <pre>  $bool = $class_obj-&gt;is_transactional
    </pre> <p>A flag indicating whether changes to this class's instances will be tracked. Non-transactional objecs do not change when an in-memory transaction rolls back.</p> <p>It is similar to the is_transient meta-property, which does the same for an individual property.</p> </dd>
</dl> <h3>Internal API</h3>
<p>These methods return data about how this class relates to other classes.</p>
<dl> 
<dt>namespace_meta</dt> 
<dd> <pre>  $ns_meta = $class_obj-&gt;namespace_meta
    </pre> <p>Returns the UR::Namespace object with the class's namespace name.</p> </dd> 
<dt>parent_class_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;parent_class_names
    </pre> <p>Returns a list of the immediate parent classes.</p> </dd> 
<dt>parent_class_metas</dt> 
<dd> <pre>  @class_objs = $class_obj-&gt;parent_class_metas
    </pre> <p>Returns a list of the class objects (UR::Object::Type instances) of the immediate parent classes</p> </dd> 
<dt>ancestry_class_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;ancestry_class_names
    </pre> <p>Returns a list of all the class names this class inherits from, directly or indirectly. This list may have duplicate names if there is multiple inheritance in the family tree.</p> </dd> 
<dt>ancestry_class_metas</dt> 
<dd> <pre>  @class_objs = $class_obj-&gt;ancestry_class_metas
    </pre> <p>Returns a list of the class objects for each inherited class.</p> </dd> 
<dt>direct_property_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;direct_property_names
    </pre> <p>Returns a list of the property names defined within this class. This list will not include the names of any properties inherited from parent classes unless they have been overridden.</p> </dd> 
<dt>direct_property_metas</dt> 
<dd> <pre>  @property_objs = $class_obj-&gt;direct_property_metas
    </pre> <p>Returns a list of the UR::Object::Property objects for each direct property name.</p> </dd> 
<dt>ancestry_property_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;ancestry_property_names
    </pre> <p>Returns a list of property names of the parent classes and their inheritance hierarchy. The list may include duplicates if a property is overridden somewhere in the hierarchy.</p> </dd> 
<dt>ancestry_property_metas</dt> 
<dd> <pre>  @property_objs = $class_obj-&gt;ancestry_property_metas;
    </pre> <p>Returns a list of the UR::Object::Property objects for each ancestry property name.</p> </dd> 
<dt>all_property_names</dt> 
<dd>Returns a list of property names of the given class and its inheritance hierarchy. The list may include duplicates if a property is overridden somewhere in the hierarchy.</dd> 
<dt>all_property_metas</dt> 
<dd> <pre>  @property_objs = $class_obj-&gt;all_property_metas;
    </pre> <p>Returns a list of the UR::Object::Property objects for each name returned by all_property_names.</p> </dd> 
<dt>direct_id_property_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;direct_id_property_names
    </pre> <p>Returns a list of the property names designated as &quot;id&quot; properties in the class definition.</p> </dd> 
<dt>direct_id_property_metas</dt> 
<dd> <pre>  @property_objs = $class_obj-&gt;direct_id_property_metas
    </pre> <p>Returns a list of the UR::Object::Property objects for each id property name.</p> </dd> 
<dt>ancestry_id_property_names</dt> 
 
<dt>ancestry_id_property_metas</dt> 
 
<dt>all_id_property_names</dt> 
 
<dt>all_id_property_metas</dt> 
<dd> <pre>  @names         = $class_obj-&gt;ancestry_id_property_names;
  @property_objs = $class_obj-&gt;ancestry_id_property_metas;
  @names         = $class_obj-&gt;all_id_property_names;
  @property_objs = $class_obj-&gt;all_id_property_metas;
    </pre> <p>Returns the property names or UR::Object::Property objects for either the parent classes and their inheritance hierarchy, or for the given class and all of its inheritance hierarchy. The lists may include duplicates if properties are overridden somewhere in the hierarchy.</p> </dd> 
<dt>unique_property_set_hashref</dt> 
<dd> <pre>  $constraints = $class_obj-&gt;unique_property_set_hashref
    </pre> <p>Return a hashref describing the unique constraints on the given class. The keys of $constraint are constraint names, and the values are listrefs of property names that make up the unique constraint.</p> </dd> 
<dt>add_unique_constraint</dt> 
<dd> <pre>  $class_obj-&gt;add_unique_constraint($constraint_name, @property_name_list)
    </pre> <p>Add a unique constraint to the given class. It is an exception if the given $constraint_name already exists as a constraint on this class or its parent classes.</p> </dd> 
<dt>remove_unique_constraint</dt> 
<dd> <pre>  $class_obj-&gt;remove_unique_constraint($constraint_name)
    </pre> <p>Remove a unique constraint from the given class. It is an exception if the given constraint name does not exist.</p> </dd> 
<dt>ancestry_table_names</dt> 
 
<dt>all_table_names</dt> 
<dd> <pre>  @names = $class_obj-&gt;ancestry_table_names
    </pre> <p>Returns a list of table names in the class's inheritance hierarchy.</p> </dd> 
<dt>direct_column_names</dt> 
<dd>Returns a list of column names for each direct property meta. Classes with data sources and table names will have properties with column names.</dd> 
<dt>direct_id_column_names</dt> 
<dd>Returns a list of ID column names for each direct property meta.</dd> 
<dt>direct_columnless_property_names</dt> 
 
<dt>direct_columnless_property_metas</dt> 
 
<dt>ancestry_columnless_property_names</dt> 
 
<dt>ancestry_columnless_property_metas</dt> 
 
<dt>all_columnless_property_names</dt> 
 
<dt>all_columnless_property_metas</dt> 
<dd>Return lists of property meta objects and their names for properties that have no column name.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>property_meta_for_name</dt> 
<dd> <pre>  $property_obj = $class_obj-&gt;property_meta_for_name($property_name);
    </pre> <p>Return the UR::Object::Property object in the class's inheritance hierarchy with the given name. If the property name has been overridden somewhere in the hierarchy, then it will return the property object most specific to the class.</p> </dd> 
<dt>id_property_sorter</dt> 
<dd> <pre>  $subref = $class_obj-&gt;id_property_sorter;
  @sorted_objs = sort $subref @unsorted_objs;
    </pre> <p>Returns a subroutine reference that can be used to sort object instances of the class. The subref is able to handle classes with multiple ID properties, and mixes of numeric and non-numeric data and data types.</p> </dd> 
<dt>autogenerate_new_object_id</dt> 
<dd>This method is called whenever new objects of the given class are created through &quot;ClassName-&gt;create()&quot;, and not all of their ID properties were specified. UR::Object::Type has an implementation used by default, but other classes can override this if they need special handling.</dd> 
<dt>singular_accessor_name_for_is_many_accessor</dt> 
<dd> <pre>  $property_name = $class_obj-&gt;singular_accessor_name_for_is_many_accessor($is_many_name);
    </pre> <p>For is_many properties, returns the name of the singular accessor. Usually, this the singular version of the plural, is_many property's name. The singular accessor accepts key/value pairs as arguments, which are used to filter the results of the is_many accessor. For example, the singular for the 'cars' accessor is 'car'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>iterator_accessor_name_for_is_many_accessor</dt> 
<dd> <pre>  $iter_name = $class_obj-&gt;iterator_accessor_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the accessor name used to get the UR::Object::Iterator that corresponds with the is_many accessor. For example, the iterator for the 'cars' accessor is 'car_iterator'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>set_accessor_name_for_is_many_accessor</dt> 
<dd> <pre>  $set_name = $class_obj-&gt;set_accessor_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the accessor name used to get the UR::Object::Set that corresponds with the is_many accessor. For example, the set for the 'cars' accessor is 'car_set'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>rule_accessor_name_for_is_many_accessor</dt> 
<dd> <pre>  $rule_name = $class_obj-&gt;rule_accessor_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the accessor name used to get the UR::BoolExpr that corresponds with the is_many accessor. For example, the rule for the 'cars' accessor is '__car_rule'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>arrayref_accessor_name_for_is_many_accessor</dt> 
<dd> <pre>  $arrayref_name = $class_obj-&gt;arrayref_accessor_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the accessor name used to get the arrayref of objects that corresponds with the is_many accessor. For example, the arrayref for the 'cars' accessor is 'car_arrayref'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>adder_name_for_is_many_accessor</dt> 
<dd> <pre>  $adder_name = $class_obj-&gt;adder_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the method name used to get the adder method that corresponds with the is_many accessor. For example, the adder for the 'cars' accessor is 'add_car'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd> 
<dt>remover_name_for_is_many_accessor</dt> 
<dd> <pre>  $remover_name = $class_obj-&gt;remover_name_for_is_many_accessor($is_many_name);
    </pre> <p>Returns the method name used to get the remover method that corresponds with the is_many accessor. For example, the adder for the 'cars' accessor is 'remove_car'.</p> <p>Returns a false value if the given property name does not exist or is not is_many.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>UR::Object::Property, UR::Object::Iterator, UR::Object::Set, UR::BoolExpr</p>
