---
title: "Rose::DB::Object::Metadata::Relationship::ManyToMany(3)"
name: "rose-db-object-metadata-relationship-manytomany"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rose-db-object-metadata-relationship-manytomany/"
description: "Rose::DB::Object::Metadata::Relationship::ManyToMany – Many to many table relationship metadata object."
---

<p>Rose::DB::Object::Metadata::Relationship::ManyToMany – Many to many table relationship metadata object.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Rose::DB::Object::Metadata::Relationship::ManyToMany;
  $rel = Rose::DB::Object::Metadata::Relationship::ManyToMany-&gt;new(...);
  $rel-&gt;make_methods(...);
  ...</code></pre><h2>DESCRIPTION</h2>
<p>Objects of this class store and manipulate metadata for relationships in which rows from one table are connected to rows in another table through an intermediate table that maps between them.</p>
<p>This class inherits from Rose::DB::Object::Metadata::Relationship. Inherited methods that are not overridden will not be documented a second time here. See the Rose::DB::Object::Metadata::Relationship documentation for more information.</p> <h2>EXAMPLE</h2>
<p>Consider the following tables.</p>

<pre>    CREATE TABLE widgets
    (
      id    SERIAL PRIMARY KEY,
      name  VARCHAR(255)
    );
    CREATE TABLE colors
    (
      id    SERIAL PRIMARY KEY,
      name  VARCHAR(255)
    );
    CREATE TABLE widget_color_map
    (
      id         SERIAL PRIMARY KEY,
      widget_id  INT NOT NULL REFERENCES widgets (id),
      color_id   INT NOT NULL REFERENCES colors (id),
      UNIQUE(widget_id, color_id)
    );
</pre>
<p>Given these tables, each widget can have zero or more colors, and each color can be applied to zero or more widgets. This is the type of &quot;many to many&quot; relationship that this class is designed to handle.</p>
<p>In order to do so, each of the three of the tables that participate in the relationship must be fronted by its own Rose::DB::Object-derived class. Let's call those classes &quot;Widget&quot;, &quot;Color&quot;, and &quot;WidgetColorMap&quot;.</p>
<p>The class that maps between the other two classes is called the &quot;map class.&quot; In this example, it's &quot;WidgetColorMap&quot;. The map class <b>must</b> have a foreign key and/or &quot;many to one&quot; relationship pointing to each of the two classes that it maps between.</p>
<p>When it comes to actually creating the three classes that participate in a &quot;many to many&quot; relationship, there's a bit of a &quot;chicken and egg&quot; problem. All these classes need to know about each other more or less &quot;simultaneously,&quot; but they must be defined in a serial fashion, and may be loaded in any order by the user.</p>
<p>In order to account for this, method creation may be deferred for any foreign key or relationship that does not yet have all the information it requires to do its job. This should be transparent to the developer.</p>
<p>Here's a complete example using the &quot;Widget&quot;, &quot;Color&quot;, and &quot;WidgetColorMap&quot; classes. First, the &quot;Widget&quot; class which has a &quot;many to many&quot; relationship through which it can retrieve its colors.</p>

<pre>  package Widget;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'widgets',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
    ],
    relationships =&gt;
    [
      # Define &quot;many to many&quot; relationship to get colors
      colors =&gt;
      {
        type      =&gt; 'many to many',
        map_class =&gt; 'WidgetColorMap',
        # These are only necessary if the relationship is ambiguous
        #map_from  =&gt; 'widget',
        #map_to    =&gt; 'color',
      },
    ],
  );
  1;
</pre>
<p>Next, the &quot;Color&quot; class which has a &quot;many to many&quot; relationship through which it can retrieve all the widgets that have this color.</p>

<pre>  package Color;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'colors',
    columns =&gt;
    [
      id   =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      name =&gt; { type =&gt; 'varchar', length =&gt; 255 },
    ],
    relationships =&gt;
    [
      # Define &quot;many to many&quot; relationship to get widgets
      widgets =&gt;
      {
        type      =&gt; 'many to many',
        map_class =&gt; 'WidgetColorMap',
        # These are only necessary if the relationship is ambiguous
        #map_from  =&gt; 'color',
        #map_to    =&gt; 'widget',
      },
    ],
  );
  1;
</pre>
<p>Finally, the &quot;WidgetColorMap&quot; class must have a foreign key or &quot;many to one&quot; relationship for each of the two classes that it maps between (&quot;Widget&quot; and &quot;Color&quot;).</p>

<pre>  package WidgetColorMap;
  use base 'Rose::DB::Object';
  __PACKAGE__-&gt;meta-&gt;setup
  (
    table =&gt; 'widget_color_map',
    columns =&gt;
    [
      id        =&gt; { type =&gt; 'int', primary_key =&gt; 1 },
      widget_id =&gt; { type =&gt; 'int' },
      color_id  =&gt; { type =&gt; 'int' },
    ],
    foreign_keys =&gt;
    [
      # Define foreign keys that point to each of the two classes 
      # that this class maps between.
      color =&gt; 
      {
        class =&gt; 'Color',
        key_columns =&gt; { color_id =&gt; 'id' },
      },
      widget =&gt; 
      {
        class =&gt; 'Widget',
        key_columns =&gt; { widget_id =&gt; 'id' },
      },
    ],
  );
  1;
</pre>
<p>Here's an initial set of data and some examples of the above classes in action. First, the data:</p>

<pre>  INSERT INTO widgets (id, name) VALUES (1, 'Sprocket');
  INSERT INTO widgets (id, name) VALUES (2, 'Flange');
  INSERT INTO colors (id, name) VALUES (1, 'Red');
  INSERT INTO colors (id, name) VALUES (2, 'Green');
  INSERT INTO colors (id, name) VALUES (3, 'Blue');
  INSERT INTO widget_color_map (widget_id, color_id) VALUES (1, 1);
  INSERT INTO widget_color_map (widget_id, color_id) VALUES (1, 2);
  INSERT INTO widget_color_map (widget_id, color_id) VALUES (2, 3);
</pre>
<p>Now the code:</p>

<pre>  use Widget;
  use Color;
  $widget = Widget-&gt;new(id =&gt; 1);
  $widget-&gt;load;
  @colors = map { $_-&gt;name } $widget-&gt;colors; # ('Red', 'Green')
  $color = Color-&gt;new(id =&gt; 1);
  $color-&gt;load;
  @widgets = map { $_-&gt;name } $color-&gt;widgets; # ('Sprocket')
</pre> <h2>METHOD MAP</h2>
<dl> 
<dt>&quot;count&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'count'&quot; ...</dd> 
<dt>&quot;find&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'find'&quot; ...</dd> 
<dt>&quot;iterator&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'iterator'&quot; ...</dd> 
<dt>&quot;get_set&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'get_set'&quot; ...</dd> 
<dt>&quot;get_set_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'get_set_now'&quot; ...</dd> 
<dt>&quot;get_set_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'get_set_on_save'&quot; ...</dd> 
<dt>&quot;add_now&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'add_now'&quot; ...</dd> 
<dt>&quot;add_on_save&quot;</dt> 
<dd>Rose::DB::Object::MakeMethods::Generic, objects_by_map, &quot;interface =&gt; 'add_on_save'&quot; ...</dd>
</dl>
<p>See the Rose::DB::Object::Metadata::Relationship documentation for an explanation of this method map.</p> <h2>CLASS METHODS</h2>
<dl> 
<dt><b>default_auto_method_types [TYPES]</b></dt> 
<dd>Get or set the default list of auto_method_types. TYPES should be a list of relationship method types. Returns the list of default relationship method types (in list context) or a reference to an array of the default relationship method types (in scalar context). The default list contains &quot;get_set_on_save&quot; and &quot;add_on_save&quot;.</dd>
</dl> <h2>OBJECT METHODS</h2>
<dl> 
<dt><b>build_method_name_for_type TYPE</b></dt> 
<dd>Return a method name for the relationship method type TYPE. <p>For the method types &quot;get_set&quot;, &quot;get_set_now&quot;, and &quot;get_set_on_save&quot;, the relationship's name is returned.</p> <p>For the method types &quot;add_now&quot; and &quot;add_on_save&quot;, the relationship's name prefixed with &quot;add_&quot; is returned.</p> <p>For the method type &quot;find&quot;, the relationship's name prefixed with &quot;find_&quot; is returned.</p> <p>For the method type &quot;count&quot;, the relationship's name suffixed with &quot;_count&quot; is returned.</p> <p>For the method type &quot;iterator&quot;, the relationship's name suffixed with &quot;_iterator&quot; is returned.</p> <p>Otherwise, undef is returned.</p> </dd> 
<dt><b>is_singular</b></dt> 
<dd>Returns false.</dd> 
<dt><b>manager_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Object::Manager-derived class that the map_class will use to fetch records. The make_methods method will use Rose::DB::Object::Manager if this value is left undefined.</dd> 
<dt><b>manager_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when fetching records. The make_methods method will use get_objects if this value is left undefined.</dd> 
<dt><b>manager_count_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when counting objects. The make_methods method will use get_objects_count if this value is left undefined.</dd> 
<dt><b>manager_iterator_method [METHOD]</b></dt> 
<dd>Get or set the name of the manager_class class method to call when creating an iterator. The make_methods method will use get_objects_iterator if this value is left undefined.</dd> 
<dt><b>manager_args [HASHREF]</b></dt> 
<dd>Get or set a reference to a hash of name/value arguments to pass to the manager_method when fetching objects. For example, this can be used to enforce a particular sort order for objects fetched via this relationship. Modifying the example above:  <pre>  Widget-&gt;meta-&gt;add_relationship
  (
    colors =&gt;
    {
      type         =&gt; 'many to many',
      map_class    =&gt; 'WidgetColorMap',
      manager_args =&gt; { sort_by =&gt; Color-&gt;meta-&gt;table . '.name' },
    },
  );
    </pre> <p>This would ensure that a &quot;Widget&quot;'s colors() are listed in alphabetical order. Note that the &quot;name&quot; column is prefixed by the name of the table fronted by the &quot;Color&quot; class. This is important because several tables may have a column named &quot;name.&quot; If this relationship is used to form a JOIN in a query along with one of those tables, then the &quot;name&quot; column will be ambiguous. Adding a table name prefix disambiguates the column name.</p> <p>Also note that the table name is not hard-coded. Instead, it is fetched from the Rose::DB::Object-derived class that fronts the table. This is more verbose, but is a much better choice than including the literal table name when it comes to long-term maintenance of the code.</p> <p>See the documentation for Rose::DB::Object::Manager's get_objects method for a full list of valid arguments for use with the &quot;manager_args&quot; parameter, but remember that you can define your own custom manager_class and thus can also define what kinds of arguments &quot;manager_args&quot; will accept.</p> <p><b>Note:</b> when the name of a relationship that has &quot;manager_args&quot; is used in a Rose::DB::Object::Manager with_objects or require_objects parameter value, <i>only</i> the sort_by argument will be copied from &quot;manager_args&quot; and incorporated into the query.</p> </dd> 
<dt><b>map_class [CLASS]</b></dt> 
<dd>Get or set the name of the Rose::DB::Object-derived class that fronts the table that maps between the other two tables. This class must have a foreign key and/or &quot;many to one&quot; relationship for each of the two tables that it maps between. <p>In the example above, the map class is &quot;WidgetColorMap&quot;.</p> </dd> 
<dt><b>map_from [NAME]</b></dt> 
<dd>Get or set the name of the &quot;many to one&quot; relationship or foreign key in map_class that points to the object of the current class. Setting this value is only necessary if the map class has more than one foreign key or &quot;many to one&quot; relationship that points to one of the classes that it maps between. <p>In the example above, the value of map_from would be &quot;widget&quot; when defining the &quot;many to many&quot; relationship in the &quot;Widget&quot; class, or &quot;color&quot; when defining the &quot;many to many&quot; relationship in the &quot;Color&quot; class. Neither of these settings is necessary in the example because the &quot;WidgetColorMap&quot; class has one foreign key that points to each class, so there is no ambiguity.</p> </dd> 
<dt><b>map_to [NAME]</b></dt> 
<dd>Get or set the name of the &quot;many to one&quot; relationship or foreign key in map_class that points to the &quot;foreign&quot; object to be fetched. Setting this value is only necessary if the map class has more than one foreign key or &quot;many to one&quot; relationship that points to one of the classes that it maps between. <p>In the example above, the value of map_from would be &quot;color&quot; when defining the &quot;many to many&quot; relationship in the &quot;Widget&quot; class, or &quot;widget&quot; when defining the &quot;many to many&quot; relationship in the &quot;Color&quot; class. Neither of these settings is necessary in the example because the &quot;WidgetColorMap&quot; class has one foreign key that points to each class, so there is no ambiguity.</p> </dd> 
<dt><b>query_args [ARRAYREF]</b></dt> 
<dd>Get or set a reference to an array of query arguments to add to the query passed to the manager_method when fetching objects. <p>This can be used to limit the objects fetched via this relationship. For example, modifying the example above:</p>  <pre>  Widget-&gt;meta-&gt;add_relationship
  (
    colors =&gt;
    {
      type       =&gt; 'many to many',
      map_class  =&gt; 'WidgetColorMap',
      query_args =&gt; [ name =&gt; { like =&gt; '%e%' } ],
    },
  );
    </pre> <p>See the documentation for Rose::DB::Object::Manager's get_objects method for a full list of valid &quot;query&quot; arguments.</p> </dd> 
<dt><b>share_db [BOOL]</b></dt> 
<dd>Get or set a boolean flag that indicates whether or not all of the classes involved in fetching objects via this relationship (including the objects themselves) will share the same Rose::DB-derived db object. Defaults to true.</dd> 
<dt><b>type</b></dt> 
<dd>Returns &quot;many to many&quot;.</dd>
</dl> <h2>AUTHOR</h2>
<p>John C. Siracusa (siracusa@gmail.com)</p> <h2>LICENSE</h2>
<p>Copyright (c) 2010 by John C. Siracusa. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
