---
title: "Rose::DB::Object::Metadata::ForeignKey(3)"
name: "rose-db-object-metadata-foreignkey"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-foreignkey/"
description: "Rose::DB::Object::Metadata::ForeignKey – Foreign key metadata."
---

<p>Rose::DB::Object::Metadata::ForeignKey – Foreign key metadata.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::ForeignKey;
  $fk = Rose::DB::Object::Metadata::ForeignKey-&gt;new(...);
  $fk-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for foreign keys in a database table. It stores information about which columns in the local table map to which columns in the foreign table.</p>
<p>This class will create methods for &quot;the thing referenced by&quot; the foreign key column(s). You'll still need accessor method(s) for the foreign key column(s) themselves.</p>
<p>Both the local table and the foreign table must have Rose::DB::Object-derived classes fronting them.</p>
<p>Foreign keys can represent both &quot;one to one&quot; and &quot;many to one&quot; relationships. To choose, set the relationship_type attribute to either &quot;one to one&quot; or &quot;many to one&quot;. The default is &quot;many to one&quot;.</p> <h3>MAKING METHODS</h3>
<p>A Rose::DB::Object::Metadata::ForeignKey-derived object is responsible for creating object methods that manipulate objects referenced by a foreign key. Each foreign key object can make zero or more methods for each available foreign key method type. A foreign key method type describes the purpose of a method. The default list of foreign key method types contains only one type:</p>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>A method that returns the object referenced by the foreign key.</dd>
</dl>
<p>Methods are created by calling make_methods. A list of method types can be passed to the call to make_methods. If absent, the list of method types is determined by the auto_method_types method. A list of all possible method types is available through the available_method_types method.</p>
<p>These methods make up the &quot;public&quot; interface to foreign key method creation. There are, however, several &quot;protected&quot; methods which are used internally to implement the methods described above. (The word &quot;protected&quot; is used here in a vaguely C++ sense, meaning &quot;accessible to subclasses, but not to the public.&quot;) Subclasses will probably find it easier to override and/or call these protected methods in order to influence the behavior of the &quot;public&quot; method maker methods.</p>
<p>A Rose::DB::Object::Metadata::ForeignKey object delegates method creation to a Rose::Object::MakeMethods-derived class. Each Rose::Object::MakeMethods-derived class has its own set of method types, each of which takes it own set of arguments.</p>
<p>Using this system, four pieces of information are needed to create a method on behalf of a Rose::DB::Object::Metadata::ForeignKey-derived object:</p>
<ul> <li>The <b>foreign key method type</b> (e.g., &quot;get_set&quot;)</li> <li>The <b>method maker class</b> (e.g., Rose::DB::Object::MakeMethods::Generic)</li> <li>The <b>method maker method type</b> (e.g., object_by_key)</li> <li>The <b>method maker arguments</b> (e.g., &quot;interface =&gt; 'get_set'&quot;)</li>
</ul>
<p>This information can be organized conceptually into a &quot;method map&quot; that connects a foreign key method type to a method maker class and, finally, to one particular method type within that class, and its arguments.</p>
<p>The default method map for Rose::DB::Object::Metadata::ForeignKey is:</p>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'get_set'&quot; ...</dd> 
<dt>&quot;get_set_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'get_set_now'&quot; ...</dd> 
<dt>&quot;get_set_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'get_set_on_save'&quot; ...</dd> 
<dt>&quot;delete_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'delete_now'&quot; ...</dd> 
<dt>&quot;delete_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'delete_on_save'&quot; ...</dd>
</dl>
<p>Each item in the map is a foreign key method type. For each foreign key method type, the method maker class, the method maker method type, and the &quot;interesting&quot; method maker arguments are listed, in that order.</p>
<p>The &quot;...&quot; in the method maker arguments is meant to indicate that arguments have been omitted. Arguments that are common to all foreign key method types are routinely omitted from the method map for the sake of brevity.</p>
<p>The purpose of documenting the method map is to answer the question, &quot;What kind of method(s) will be created by this foreign key object for a given method type?&quot; Given the method map, it's possible to read the documentation for each method maker class to determine how methods of the specified type behave when passed the listed arguments.</p>
<p>Remember, the existence and behavior of the method map is really implementation detail. A foreign key object is free to implement the public method-making interface however it wants, without regard to any conceptual or actual method map.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of foreign key method types. Returns the list of default foreign key method types (in list context) or a reference to an array of the default foreign key method types (in scalar context). The default list contains the &quot;get_set_on_save&quot; and &quot;delete_on_save&quot; foreign key method types.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>available_method_types</b></dt> 
<dd>Returns the full list of foreign key method types supported by this class.</dd> 
<dt><b>auto_method_types [TYPES]</b></dt> 
<dd>Get or set the list of foreign key method types that are automatically created when make_methods is called without an explicit list of foreign key method types. The default list is determined by the default_auto_method_types class method.</dd> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the foreign key method type TYPE. The default implementation returns the following. <p>For the method types &quot;get_set&quot;, &quot;get_set_now&quot;, and &quot;get_set_on_save&quot;, the foreign key's name is returned.</p> <p>For the method types &quot;delete_now&quot; and &quot;delete_on_save&quot;, the foreign key's name prefixed with &quot;delete_&quot; is returned.</p> <p>Otherwise, undef is returned.</p> </dd> 
<dt><b>class [CLASS]</b></dt> 
<dd>Get or set the class name of the Rose::DB::Object-derived object that encapsulates rows from the table referenced by the foreign key column(s).</dd> 
<dt><b>column_map [HASH | HASHREF]</b></dt> 
<dd>This is an alias for the key_columns method.</dd> 
<dt><b>key_column LOCAL [, FOREIGN]</b></dt> 
<dd>If passed a local column name LOCAL, return the corresponding column name in the foreign table. If passed both a local column name LOCAL and a foreign column name FOREIGN, set the local/foreign mapping and return the foreign column name.</dd> 
<dt><b>key_columns [ HASH | HASHREF ]</b></dt> 
<dd>Get or set a hash that maps local column names to foreign column names in the table referenced by the foreign key. Returns a reference to a hash in scalar context, or a list of key/value pairs in list context.</dd> 
<dt><b>make_methods PARAMS</b></dt> 
<dd>Create object method used to manipulate object referenced by the foreign key. Any applicable column triggers are also added. PARAMS are name/value pairs. Valid PARAMS are:</dd>
</dl> <dl> 
<dt>&quot;preserve_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to preserve existing methods in the case of a name conflict.</dd> 
<dt>&quot;replace_existing BOOL&quot;</dt> 
<dd>Boolean flag that indicates whether or not to replace existing methods in the case of a name conflict.</dd> 
<dt>&quot;target_class CLASS&quot;</dt> 
<dd>The class in which to make the method(s). If omitted, it defaults to the calling class.</dd> 
<dt>&quot;types ARRAYREF&quot;</dt> 
<dd>A reference to an array of foreign key method types to be created. If omitted, it defaults to the list of foreign key method types returned by auto_method_types.</dd>
</dl> <p>If any of the methods could not be created for any reason, a fatal error will occur.</p> <dl> 
<dt><b>methods MAP</b></dt> 
<dd>Set the list of auto_method_types and method names all at once. MAP should be a reference to a hash whose keys are method types and whose values are either undef or method names. If a value is undef, then the method name for that method type will be generated by calling <b>build_method_name_for_type|/build_method_name_for_type</b>, as usual. Otherwise, the specified method name will be used.</dd> 
<dt><b>method_name TYPE [, NAME]</b></dt> 
<dd>Get or set the name of the relationship method of type TYPE.</dd> 
<dt><b>method_types [TYPES]</b></dt> 
<dd>This method is an alias for the auto_method_types method.</dd> 
<dt><b>name [NAME]</b></dt> 
<dd>Get or set the name of the foreign key. This name must be unique among all other foreign keys for a given Rose::DB::Object-derived class.</dd> 
<dt><b>referential_integrity [BOOL]</b></dt> 
<dd>Get or set the boolean value that determines what happens when the local key columns have defined values, but the object they point to is not found. If true, a fatal error will occur when the methods that fetch objects through this foreign key are called. If false, then the methods will simply return undef. The default is true.</dd> 
<dt><b>rel_type [TYPE]</b></dt> 
<dd>This method is an alias for the relationship_type method described below.</dd> 
<dt><b>relationship_type [TYPE]</b></dt> 
<dd>Get or set the relationship type represented by this foreign key. Valid values for TYPE are &quot;one to one&quot; and &quot;many to one&quot;.</dd> 
<dt><b>share_db [BOOL]</b></dt> 
<dd>Get or set the boolean flag that determines whether the db attribute of the current object is shared with the foreign object to be fetched. The default value is true.</dd> 
<dt><b>soft [BOOL]</b></dt> 
<dd>This method is the mirror image of the referential_integrity method. Passing a true is the same thing as setting referential_integrity to false, and vice versa. Similarly, the return value is the logical negation of referential_integrity.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;foreign key&quot;.</dd> 
<dt><b>with_column_triggers [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not triggers should be added to the key columns in an attempt to keep foreign objects and foreign key columns in sync. Defaults to false.</dd>
</dl> <h2>PROTECTED API</h2>
<p>These methods are not part of the public interface, but are supported for use by subclasses. Put another way, given an unknown object that &quot;isa&quot; Rose::DB::Object::Metadata::ForeignKey, there should be no expectation that the following methods exist. But subclasses, which know the exact class from which they inherit, are free to use these methods in order to implement the public API described above.</p>
<dl> 
<dt><b>method_maker_arguments TYPE</b></dt> 
<dd>Returns a hash (in list context) or reference to a hash (in scalar context) of name/value arguments that will be passed to the method_maker_class when making the foreign key method type TYPE.</dd> 
<dt><b>method_maker_class TYPE [, CLASS]</b></dt> 
<dd>If CLASS is passed, the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE is set to CLASS. <p>Returns the name of the Rose::Object::MakeMethods-derived class used to create the object method of type TYPE.</p> </dd> 
<dt><b>method_maker_type TYPE [, NAME]</b></dt> 
<dd>If NAME is passed, the name of the method maker method type for the foreign key method type TYPE is set to NAME. <p>Returns the method maker method type for the foreign key method type TYPE.</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
