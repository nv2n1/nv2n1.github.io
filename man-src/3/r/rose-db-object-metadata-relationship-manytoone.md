---
title: "Rose::DB::Object::Metadata::Relationship::ManyToOne(3)"
name: "rose-db-object-metadata-relationship-manytoone"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-relationship-manytoone/"
description: "Rose::DB::Object::Metadata::Relationship::ManyToOne – Many to one table relationship metadata object."
---

<p>Rose::DB::Object::Metadata::Relationship::ManyToOne – Many to one table relationship metadata object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Relationship::ManyToOne;
  $rel = Rose::DB::Object::Metadata::Relationship::ManyToOne-&gt;new(...);
  $rel-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for relationships in which a many rows in one table may refer to a single row in another table.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Relationship. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Relationship documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, ...</dd> 
<dt>&quot;get_set_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'get_set_now'&quot;</dd> 
<dt>&quot;get_set_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'get_set_on_save'&quot;</dd> 
<dt>&quot;delete_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'delete_now'&quot;</dd> 
<dt>&quot;delete_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, object_by_key, &quot;interface =&gt; 'delete_on_save'&quot;</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Relationship documentation for an explanation of this method map.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of relationship method types. Returns the list of default relationship method types (in list context) or a reference to an array of the default relationship method types (in scalar context). The default list contains &quot;get_set_on_save&quot; and &quot;delete_on_save&quot;.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>column_map [HASH | HASHREF]</b></dt> 
<dd>Get or set a reference to a hash that maps local column names to foreign column names.</dd> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the relationship method type TYPE. <p>For the method types &quot;get_set&quot;, &quot;get_set_now&quot;, and &quot;get_set_on_save&quot;, the relationship's name is returned.</p> <p>For the method types &quot;delete_now&quot; and &quot;delete_on_save&quot;, the relationship's name prefixed with &quot;delete_&quot; is returned.</p> <p>Otherwise, undef is returned.</p> </dd> 
<dt><b>foreign_key [FK]</b></dt> 
<dd>Get or set the Rose::DB::Object::Metadata::ForeignKey object to which this object delegates all responsibility. <p>Many to one relationships encapsulate essentially the same information as foreign keys. If a foreign key object is stored in this relationship object, then <i>all compatible operations are passed through to the foreign key object.</i> This includes making object method(s) and adding or modifying the local-to-foreign column map. In other words, if a foreign_key is set, the relationship object simply acts as a proxy for the foreign key object.</p> </dd> 
<dt><b>is_singular</b></dt> 
<dd>Returns true.</dd> 
<dt><b>manager_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Object::Manager-derived class used to fetch the object.</dd> 
<dt><b>manager_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when fetching the object.</dd> 
<dt><b>manager_count_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when counting objects. The make_methods method will use get_objects_count if this value is left undefined.</dd> 
<dt><b>manager_iterator_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when creating an iterator. The make_methods method will use get_objects_iterator if this value is left undefined.</dd> 
<dt><b>manager_delete_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when deleting objects. The make_methods method will use delete_objects if this value is left undefined.</dd> 
<dt><b>manager_args [HASHREF]</b></dt> 
<dd>Get or set a reference to a hash of name/value arguments to pass to the manager_method when fetching the object. See the documentation for Rose::DB::Object::Manager's get_objects method for a full list of valid arguments for use with the &quot;manager_args&quot; parameter. <p><b>Note:</b> when the name of a relationship that has &quot;manager_args&quot; is used in a Rose::DB::Object::Manager with_objects or require_objects parameter value, <i>only</i> the sort_by argument will be copied from &quot;manager_args&quot; and incorporated into the query.</p> </dd> 
<dt><b>map_column LOCAL [, FOREIGN]</b></dt> 
<dd>If passed a local column name LOCAL, return the corresponding column name in the foreign table. If passed both a local column name LOCAL and a foreign column name FOREIGN, set the local/foreign mapping and return the foreign column name.</dd> 
<dt><b>object_args [HASHREF]</b></dt> 
<dd>Get or set a reference to a hash of name/value pairs to pass to the new method when constructing the related object. This attribute conflicts with any use of the &quot;manager_*&quot; or &quot;query_args&quot; attributes.</dd> 
<dt><b>optional [BOOL]</b></dt> 
<dd>This method is the mirror image of the required method. Passing a true value to this method is the same thing as setting required to false, and vice versa. Similarly, the return value is the logical negation of required.</dd> 
<dt><b>query_args [ARRAYREF]</b></dt> 
<dd>Get or set a reference to an array of query arguments to add to the query passed to the manager_method when fetching the object.</dd> 
<dt><b>required [BOOL]</b></dt> 
<dd>Get or set the boolean value that determines what happens when the local columns in the column_map have defined values, but the object they relate to is not found. If true, a fatal error will occur when the methods that fetch objects through this relationship are called. If false, then the methods will simply return undef. <p>The default is false if one or more of the local columns allow null values or if the local columns in the column map are the same as the primary key columns, true otherwise.</p> </dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;many to one&quot;.</dd> 
<dt><b>with_column_triggers [BOOL]</b></dt> 
<dd>Get or set a boolean value that indicates whether or not triggers should be added to the local columns in the column map in an attempt to keep related objects and local columns in sync. Defaults to false.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
