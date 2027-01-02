---
title: "Rose::DB::Object::Metadata::Relationship::OneToMany(3)"
name: "rose-db-object-metadata-relationship-onetomany"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-relationship-onetomany/"
description: "Rose::DB::Object::Metadata::Relationship::OneToMany – One to many table relationship metadata object."
---

<p>Rose::DB::Object::Metadata::Relationship::OneToMany – One to many table relationship metadata object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Relationship::OneToMany;
  $rel = Rose::DB::Object::Metadata::Relationship::OneToMany-&gt;new(...);
  $rel-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for relationships in which a single row from one table refers to multiple rows in another table.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Relationship. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Relationship documentation for more information.</p> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;count&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'count'&quot; ...</dd> 
<dt>&quot;find&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'find'&quot; ...</dd> 
<dt>&quot;iterator&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'iterator'&quot; ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'get_set'&quot; ...</dd> 
<dt>&quot;get_set_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'get_set_now'&quot; ...</dd> 
<dt>&quot;get_set_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'get_set_on_save'&quot; ...</dd> 
<dt>&quot;add_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'add_now'&quot; ...</dd> 
<dt>&quot;add_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_key, &quot;interface =&gt; 'add_on_save'&quot; ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Relationship documentation for an explanation of this method map.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of relationship method types. Returns the list of default relationship method types (in list context) or a reference to an array of the default relationship method types (in scalar context). The default list contains &quot;find&quot;, &quot;get_set_on_save&quot;, and &quot;add_on_save&quot;.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the relationship method type TYPE. <p>For the method types &quot;get_set&quot;, &quot;get_set_now&quot;, and &quot;get_set_on_save&quot;, the relationship's name is returned.</p> <p>For the method types &quot;add_now&quot; and &quot;add_on_save&quot;, the relationship's name prefixed with &quot;add_&quot; is returned.</p> <p>For the method type &quot;find&quot;, the relationship's name prefixed with &quot;find_&quot; is returned.</p> <p>For the method type &quot;count&quot;, the relationship's name suffixed with &quot;_count&quot; is returned.</p> <p>For the method type &quot;iterator&quot;, the relationship's name suffixed with &quot;_iterator&quot; is returned.</p> <p>Otherwise, undef is returned.</p> </dd> 
<dt><b>is_singular</b></dt> 
<dd>Returns false.</dd> 
<dt><b>manager_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Object::Manager-derived class used to fetch objects. The make_methods method will use Rose::DB::Object::Manager if this value is left undefined. <p><b>Note:</b> when the name of a relationship that has &quot;manager_args&quot; is used in a Rose::DB::Object::Manager with_objects or require_objects parameter value, <i>only</i> the sort_by argument will be copied from &quot;manager_args&quot; and incorporated into the query.</p> </dd> 
<dt><b>manager_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when fetching objects. The make_methods method will use get_objects if this value is left undefined.</dd> 
<dt><b>manager_count_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when counting objects. The make_methods method will use get_objects_count if this value is left undefined.</dd> 
<dt><b>manager_iterator_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when creating an iterator. The make_methods method will use get_objects_iterator if this value is left undefined.</dd> 
<dt><b>manager_args [HASHREF]</b></dt> 
<dd>Get or set a reference to a hash of name/value arguments to pass to the manager_method when fetching objects. For example, this can be used to enforce a particular sort order for objects fetched via this relationship. For example:  <pre>  Product-&gt;meta-&gt;add_relationship
  (
    code_names =&gt;
    {
      type         =&gt; 'one to many',
      class        =&gt; 'CodeName',
      column_map   =&gt; { id =&gt; 'product_id' },
      manager_args =&gt; 
      {
        sort_by =&gt; CodeName-&gt;meta-&gt;table . '.name',
      },
    },
  );
    </pre> <p>This would ensure that a &quot;Product&quot;'s code_names() are listed in alphabetical order. Note that the &quot;name&quot; column is prefixed by the name of the table fronted by the &quot;CodeName&quot; class. This is important because several tables may have a column named &quot;name.&quot; If this relationship is used to form a JOIN in a query along with one of those tables, then the &quot;name&quot; column will be ambiguous. Adding a table name prefix disambiguates the column name.</p> <p>Also note that the table name is not hard-coded. Instead, it is fetched from the Rose::DB::Object-derived class that fronts the table. This is more verbose, but is a much better choice than including the literal table name when it comes to long-term maintenance of the code.</p> <p>See the documentation for Rose::DB::Object::Manager's get_objects method for a full list of valid arguments for use with the &quot;manager_args&quot; parameter, but remember that you can define your own custom manager_class and thus can also define what kinds of arguments &quot;manager_args&quot; will accept.</p> </dd> 
<dt><b>map_column LOCAL [, FOREIGN]</b></dt> 
<dd>If passed a local column name LOCAL, return the corresponding column name in the foreign table. If passed both a local column name LOCAL and a foreign column name FOREIGN, set the local/foreign mapping and return the foreign column name.</dd> 
<dt><b>column_map [HASH | HASHREF]</b></dt> 
<dd>Get or set a reference to a hash that maps local column names to foreign column names.</dd> 
<dt><b>query_args [ARRAYREF]</b></dt> 
<dd>Get or set a reference to an array of query arguments to add to the query passed to the manager_method when fetching objects.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;one to many&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
