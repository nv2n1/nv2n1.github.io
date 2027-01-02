---
title: "UR::Manual::Cookbook(3)"
name: "ur-manual-cookbook"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-manual-cookbook/"
description: "UR::Manual::Cookbook – Recepies for getting things working"
---

<p>UR::Manual::Cookbook – Recepies for getting things working</p> <h2>Database Changes</h2> <h3>Synchronizing your classes to the database schema</h3>
<p>From under your application's Namespace directory, use the command-line tool</p>

<pre>  ur update classes
</pre>
<p>This will load all the data sources under the DataSource subdirectory of the Namespace, find out what has changed between the last time you ran update classes (possibly never) and now, save the current database schema information in the Namespace's MetaDB, and update the class definitions for any changed entities.</p> <h3>Possible conflicts</h3>
<p>Avoid tables called 'type' or 'types'. It will conflict with the class metadata class names where their class names end in '::Type'. The 'ur update classes' tool will rename the class to 'YourNamespace::TypeTable' to avoid the conflict, while keeping the table_name the same.</p>
<p>A table with multiple primary keys should not have one of them called 'id'. This will result in a conflict with the requirement that a class must have have a property called 'id' that uniquely identifies a member.</p> <h2>Relationships</h2>
<p>Class relationships provide a way to describe how one class links to another. They are added to a class by creating a property that lists how the class' properties relate to each other.</p>
<p>There are two basic kinds of relationships: forward and reverse, Forward relationships are used to model the has-a condition, where the primary class holds the ID of the related class's instance. Reverse relationships are used when the related class has a property pointing back to the primary class. They are usually used to model a has-many situation where the related class holds the ID of which primary class instance it is related to.</p> <h3>Has-a (One-to-one)</h3>
<p>The container class/table has a foreign key pointing to a contained class/table as in</p>

<pre>  table Container
  column          type        constraint
  ----------------------------------------
  container_id    Integer     primary key
  value           Varchar     not null
  contained_id    Integer     references contained(contained_id)
  table Contained
  column          type        constraint
  ----------------------------------------
  contained_id    Integer     primary key
  contained_value Varchar   not null
</pre>
<p>Adding a forward relationship involves creating a property where the 'is' is the name of the related class, and an 'id_by' indicating which property on the primary class provides the foreign key with the related class' ID.</p>
<p>The class definition for the container would look like this:</p>

<pre>  class TheNamespace::Container {
     table_name =&gt; 'container',
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [ 
         value =&gt; { is =&gt; 'Varchar' },
     ],
     has_optional =&gt; [
         contained_id =&gt; { is =&gt; 'Integer' },
         contained =&gt; { is =&gt; 'TheNamespace::Contained',
                        id_by =&gt; 'contained_id' },
     ],
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre>
<p>If there was a NOT NULL constraint on the contained_id column, then the contained_id and contained properties should go in the &quot;has&quot; section.</p>
<p>And now for the contained class. We'll also include a reverse relationship pointing back to the container it's a part of.</p>

<pre>  class TheNamespace::Contained {
     table_name =&gt; 'contained',
     id_by =&gt; [
         contained_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         container =&gt; { is =&gt; 'TheNamespace::Container',
                        reverse_as =&gt; 'contained',
                        is_many =&gt; 1 },
         contained_value =&gt; { is =&gt; 'Varchar' },
     ],
     data_source =&gt; 'TheNamsapce::DataSource::TheDatabase',
  };
</pre>
<p>Note that the reverse_as parameter of the container property actually points to the object accessor, not the id accessor. It doesn't make sense, but that's how it is for now. Hopefully we'll come up with a better syntax.</p> <h3>Has-many</h3>
<p>The contained class/table has a foreign key pointing to the container it's a part of.</p>

<pre>  table Container
  column          type        constraint
  ------------------------------------------
  container_id    Integer     primary key
  value           Varchar     not null
  table Contained
  column          type        constraint
  ------------------------------------------
  contained_id    Integer     primary key
  contained_value Varchar     not null
  container_id    Integer     references container(container_id)
</pre>
<p>To create a reverse relationship, you must first create a forward relationship on the related class pointing back to the primary class. Then, creating the reverse relationship involves adding a property where the 'is' is the name of the related class, and a 'reverse_as' indicating which property on the related class describes the forward relationship between that related class and the primary class.</p>

<pre>  class TheNamespace::Container {
     table_name =&gt; 'container',
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         value =&gt; { is =&gt; 'Varchar' },
         containeds =&gt; { is =&gt; 'TheNamespace::Contained',
                         reverse_as =&gt; 'container',
                         is_many =&gt; 1 },
     ],
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
  
  class TheNamespace::Contained {
     table_name =&gt; 'contained',
     id_by =&gt; [
         contained_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         contained_value =&gt; { is =&gt; 'Varchar' },
         container_id =&gt; { is =&gt; 'Integer' },
         container =&gt; { is =&gt; 'TheNamespace::Container',
                        id_by =&gt; 'container_id' },
     ],
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre> <h3>Many-to-many</h3>
<p>Storing a has-many relationship requires a bridge table between the two main entities.</p>

<pre>  table Container
  column          type        constraint
  --------------------------------------------
  container_id    Integer     primary key
  value           Varchar     not null
  table Contained
  column          type        constraint
  --------------------------------------------
  contained_id    Integer     primary key
  contained_value Varchar     not null
  container_id    Integer     references container(container_id)
  table Bridge
  column          type        constraint
  --------------------------------------------
  container_id    Integer     references container(container_id)
  contained_id    Integer     references contained(contained_id)
  primary key(container_id,contained_id)
</pre>
<p>Here, both the Container and Contained classes have accessors to return a list of all the objects satisfying the relationship through the bridge table.</p>

<pre>  class TheNamespace::Container {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         value =&gt; { is =&gt; 'Varchar' },
     ],
     has_many =&gt; [
         bridges =&gt;    { is =&gt; 'TheNamespace::Bridge',
                         reverse_as =&gt; 'container' },
         containeds =&gt; { is =&gt; 'TheNamespace::Contained',
                         via =&gt; 'bridge',
                         to =&gt; 'contained' },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
  
  class TheNamespace::Bridge {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
         contained_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         container =&gt; { is =&gt; 'TheNamespace::Container',
                        id_by =&gt; 'container_id' },
         contained =&gt; { is =&gt; 'TheNamespace::Contained',
                        id_by =&gt; 'contained_id' },
     ],
     table_name =&gt; 'bridge',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
  
  class TheNamespace::Contained {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         contained_value =&gt; { is =&gt; 'Varchar' },
     ],
     has_many =&gt; [
         bridges =&gt;    { is =&gt; 'TheNamespace::Bridge',
                         reverse_as =&gt; 'contained' },
         containers =&gt; { is =&gt; 'TheNamespace::Container',
                         via =&gt; 'bridge',
                         to =&gt; 'container' },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre> <h2>Indirect Properties</h2>
<p>Indirect properties are used to add a property to a class where the data is actually stored in a direct property of a related class.</p> <h3>Singly-indirect</h3>
<p>As in the has-a relationship, and the container class wants to have a property actually stored on the contained class. Using the same schema in the has-a relationship above, and we want the contained_value property to be accessible from the container class.</p>

<pre>  class TheNamespace::Container {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         # This implies a contained_id property, too
         contained       =&gt; { is =&gt; 'TheNamespace::Contained',
                              id_by =&gt; 'contained_id' },
         contained_value =&gt; { via =&gt; 'contained',
                              to =&gt; 'contained_value' },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre>
<p>You can now use &quot;contained_value&quot; as an accessor on TheNamespace::Container objects. You can also use &quot;contained_value&quot; as a parameter in get(), and the underlying data source will use a join if possible in the SQL query.</p> <h3>Many Singly-indirect</h3>
<p>As in the singly-indirect recipe, but the container-contained relationship is has-many</p>

<pre>  class Container {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         containeds =&gt; { is =&gt; 'TheNamespace::Contained',
                         reverse_as =&gt; 'container',
                         is_many =&gt; 1 },
         contained_values =&gt; { via =&gt; 'containeds',
                               to =&gt; 'container_value',
                               is_many =&gt; 1 },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre> <h3>Doubly-indirect</h3>
<p>If you have a normal has-a relationship between a container and a contained item, and the contained item also has-a third-level contained thing, and you'd like to have a property of the innermost class available to the first container:</p>

<pre>  class Container {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         contained       =&gt; { is =&gt; 'TheNamsepace::Contained',
                              id_by =&gt; 'contained_id '},
         inner_contained =&gt; { is =&gt; 'TheNamespace::InnerContained,
                              via =&gt; 'contained',
                              to =&gt; 'inner_contained_id' },
         inner_contained_value =&gt; { via =&gt; 'inner_contained',
                                    to =&gt; 'inner_contained_value' },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre> <h3>Many doubly-indirect</h3>
<p>Combining the has-many relationship and the doubly indirect recipe</p>

<pre>  class Container {
     id_by =&gt; [
         container_id =&gt; { is =&gt; 'Integer' },
     ],
     has =&gt; [
         containeds       =&gt; { is =&gt; 'TheNamsepace::Contained',
                               reverse_as =&gt; 'container',
                               is_many =&gt; 1},
         inner_containeds =&gt; { is =&gt; 'TheNamespace::InnerContained,
                               via =&gt; 'contained',
                               to =&gt; 'contained',
                               is_many =&gt; 1 },
         inner_contained_values =&gt; { via =&gt; 'inner_containeds',
                                     to =&gt; 'inner_contained_value',
                                     is_many =&gt; 1 },
     ],
     table_name =&gt; 'container',
     data_source =&gt; 'TheNamespace::DataSource::TheDatabase',
  };
</pre>
<p>And then you get an accessor inner_containeds to return a list of inner-contained objects, and another accessor inner_contained_values to return a list of their values.</p>
