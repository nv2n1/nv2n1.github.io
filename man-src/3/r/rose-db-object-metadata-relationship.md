---
title: "Rose::DB::Object::Metadata::Relationship(3)"
name: "rose-db-object-metadata-relationship"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-relationship/"
description: "Rose::DB::Object::Metadata::Relationship – Base class for table relationship metadata objects."
---

<p>Rose::DB::Object::Metadata::Relationship – Base class for table relationship metadata objects.</p> <h2>SYNOPSIS</h2>
<pre><code>  package MyRelationshipType;
  use Rose::DB::Object::Metadata::Relationship;
  our @ISA = qw(Rose::DB::Object::Metadata::Relationship);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for objects that store and manipulate database table relationship metadata. Relationship metadata objects are responsible for creating object methods that fetch and/or manipulate objects from related tables. See the Rose::DB::Object::Metadata documentation for more information.</p> <h3>MAKING METHODS</h3>
<p>A Rose::DB::Object::Metadata::Relationship-derived object is responsible for creating object methods that manipulate objects in related tables. Each relationship object can make zero or more methods for each available relationship method type. A relationship method type describes the purpose of a method. The default list of relationship method types contains only one type:</p>
<dl> 
<dt>&quot;get&quot;</dt> 
<dd>A method that returns one or more objects from the related table.</dd>
</dl>
<p>Methods are created by calling make_methods. A list of method types can be passed to the call to make_methods. If absent, the list of method types is determined by the auto_method_types method. A list of all possible method types is available through the available_method_types method.</p>
<p>These methods make up the &quot;public&quot; interface to relationship method creation. There are, however, several &quot;protected&quot; methods which are used internally to implement the methods described above. (The word &quot;protected&quot; is used here in a vaguely C++ sense, meaning &quot;accessible to subclasses, but not to the public.&quot;) Subclasses will probably find it easier to override and/or call these protected methods in order to influence the behavior of the &quot;public&quot; method maker methods.</p>
<p>A Rose::DB::Object::Metadata::Relationship object delegates method creation to a Rose::Object::MakeMethods-derived class. Each Rose::Object::MakeMethods-derived class has its own set of method types, each of which takes it own set of arguments.</p>
<p>Using this system, four pieces of information are needed to create a method on behalf of a Rose::DB::Object::Metadata::Relationship-derived object:</p>
<ul> <li>The <b>relationship method type</b> (e.g., &quot;get&quot;)</li> <li>The <b>method maker class</b> (e.g., Rose::DB::Object::MakeMethods::Generic)</li> <li>The <b>method maker method type</b> (e.g., object_by_key)</li> <li>The <b>method maker arguments</b> (e.g., &quot;interface =&gt; 'get'&quot;)</li>
</ul>
<p>This information can be organized conceptually into a &quot;method map&quot; that connects a relationship method type to a method maker class and, finally, to one particular method type within that class, and its arguments.</p>
<p>There is no default method map for the Rose::DB::Object::Metadata::Relationship base class, but here is the method map from Rose::DB::Object::Metadata::Relationship::OneToOne as an example:</p>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, scalar, &quot;interface =&gt; 'get_set', ...&quot;</dd> 
<dt>&quot;get&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, ...</dd>
</dl>
<p>Each item in the map is a relationship method type. For each relationship method type, the method maker class, the method maker method type, and the &quot;interesting&quot; method maker arguments are listed, in that order.</p>
<p>The &quot;...&quot; in the method maker arguments is meant to indicate that arguments have been omitted. Arguments that are common to all relationship method types are routinely omitted from the method map for the sake of brevity. If there are no &quot;interesting&quot; method maker arguments, then &quot;...&quot; may appear by itself, as shown above.</p>
<p>The purpose of documenting the method map is to answer the question, &quot;What kind of method(s) will be created by this relationship object for a given method type?&quot; Given the method map, it's possible to read the documentation for each method maker class to determine how methods of the specified type behave when passed the listed arguments.</p>
<p>To this end, each Rose::DB::Object::Metadata::Relationship-derived class in the Rose::DB::Object module distribution will list its method map in its documentation. This is a concise way to document the behavior that is specific to each relationship class, while omitting the common functionality (which is documented here, in the relationship base class).</p>
<p>Remember, the existence and behavior of the method map is really implementation detail. A relationship object is free to implement the public method-making interface however it wants, without regard to any conceptual or actual method map. It must then, of course, document what kinds of methods it makes for each of its method types, but it does not have to use a method map to do so.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of relationship method types. Returns the list of default relationship method types (in list context) or a reference to an array of the default relationship method types (in scalar context). The default list is empty.</dd>
</dl> <h2>CONSTRUCTOR</h2>
<dl> 
<dt><b>new PARAMS</b></dt> 
<dd>Constructs a new object based on PARAMS, where PARAMS are name/value pairs. Any object method is a valid parameter name.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>available_method_types</b></dt> 
<dd>Returns the full list of relationship method types supported by this class.</dd> 
<dt><b>auto_method_types [TYPES]</b></dt> 
<dd>Get or set the list of relationship method types that are automatically created when make_methods is called without an explicit list of relationship method types. The default list is determined by the default_auto_method_types class method.</dd> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the relationship method type TYPE. Subclasses must override this method. The default implementation causes a fatal error if called.</dd> 
<dt><b>class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Object-derived class that fronts the foreign table referenced by this relationship.</dd> 
<dt><b>is_singular</b></dt> 
<dd>Returns true of the relationship may refer to more than one related object, false otherwise. For example, this method returns true for &quot;is_singular&quot; in Rose::DB::Object::Metadata::Relationship::OneToMany objects, but false for &quot;is_singular&quot; in Rose::DB::Object::Metadata::Relationship::ManyToOne objects. <p>Relationship subclasses must override this method and return an appropriate value.</p> </dd> 
<dt><b>make_methods PARAMS</b></dt> 
<dd>Create object method used to manipulate objects in related tables. Any applicable column triggers are also added. PARAMS are name/value pairs. Valid PARAMS are:</dd>
</dl> <dl> 
<dt>&quot;preserve_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to preserve existing methods in the case of a name conflict.</dd> 
<dt>&quot;replace_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to replace existing methods in the case of a name conflict.</dd> 
<dt>&quot;target_class CLASS&quot;</dt> 
<dd>The class in which to make the method(s). If omitted, it defaults to the calling class.</dd> 
<dt>&quot;types ARRAYREF&quot;</dt> 
<dd>A reference to an array of relationship method types to be created. If omitted, it defaults to the list of relationship method types returned by auto_method_types.</dd>
</dl> <p>If any of the methods could not be created for any reason, a fatal error will occur.</p> <dl> 
<dt><b>methods MAP</b></dt> 
<dd>Set the list of auto_method_types and method names all at once. MAP should be a reference to a hash whose keys are method types and whose values are either undef or method names. If a value is undef, then the method name for that method type will be generated by calling build_method_name_for_type, as usual. Otherwise, the specified method name will be used.</dd> 
<dt><b>method_types [TYPES]</b></dt> 
<dd>This method is an alias for the auto_method_types method.</dd> 
<dt><b>method_name TYPE [, NAME]</b></dt> 
<dd>Get or set the name of the relationship method of type TYPE.</dd> 
<dt><b>name [NAME]</b></dt> 
<dd>Get or set the name of the relationship. This name must be unique among all other relationships for a given Rose::DB::Object-derived class.</dd> 
<dt><b>type</b></dt> 
<dd>Returns a string describing the type of relationship. Subclasses must override this method. The default implementation causes a fatal error if called.</dd>
</dl> <h2>PROTECTED API</h2>
<p>These methods are not part of the public interface, but are supported for use by subclasses. Put another way, given an unknown object that &quot;isa&quot; Rose::DB::Object::Metadata::Relationship, there should be no expectation that the following methods exist. But subclasses, which know the exact class from which they inherit, are free to use these methods in order to implement the public API described above.</p>
<dl> 
<dt><b>method_maker_arguments TYPE</b></dt> 
<dd>Returns a hash (in list context) or reference to a hash (in scalar context) of name/value arguments that will be passed to the method_maker_class when making the relationship method type TYPE.</dd> 
<dt><b>method_maker_class TYPE [, CLASS]</b></dt> 
<dd>If CLASS is passed, the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE is set to CLASS. <p>Returns the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE.</p> </dd> 
<dt><b>method_maker_type TYPE [, NAME]</b></dt> 
<dd>If NAME is passed, the name of the method maker method type for the relationship method type TYPE is set to NAME. <p>Returns the method maker method type for the relationship method type TYPE.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
