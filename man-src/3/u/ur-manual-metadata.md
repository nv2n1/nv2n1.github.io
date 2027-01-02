---
title: "UR::Manual::Metadata(3)"
name: "ur-manual-metadata"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-manual-metadata/"
description: "UR::Manual::Metadata – Overview of the metadata classes in UR"
---

<p>UR::Manual::Metadata – Overview of the metadata classes in UR</p> <h2>SYNOPSIS</h2>
<pre><code>  use MyNamespace;
  my $class_meta = MyNamespace::SomeClass-&gt;__meta__;
  my @property_metas = $class_meta-&gt;direct_property_metas();
  my @parent_class_metas = $class_meta-&gt;ancestry_class_metas();
  my $table_obj = UR::DataSource::RDBMS::Table-&gt;get(
                  table_name =&gt; $class_meta-&gt;table_name,
              );
  my @column_objs = $table_obj-&gt;columns();</code></pre><h2>DESCRIPTION</h2>
<p>The UR system creates and uses several classes and objects to represent information about the many classes and objects in the system - metadata. For example, for each class, there is an object, called a class metadata object, to represent it. Each property in a class has metadata. So does the relationship between parent and child classes and relationships involved in delegated properties. metadata about any database schemas your namespace knows about is also tracked and stored.</p>
<p>These classes define an API for introspection and reflection, a way for the system to change itself as it runs, and methods for tracking changes and applying those changes to files and databases.</p> <h2>APIs</h2>
<p>The metadata API is divided into 5 primary parts:</p>
<dl> 
<dt>Defining Classes</dt> 
<dd>The mechanism for defining class structure, including their properties and relationships. It handles creating accessor/mutator methods for you. The syntax for defining classes is detailed in the UR::Object::Type::Initializer page.</dd> 
<dt>Objects Representing Classes, Properties, Relationships, etc.</dt> 
<dd>UR Classes aren't just conceptual entities like a package name, they have object instances to represent them. For every named class, you can get a UR::Object::Type instance with that &quot;class_name&quot;. Each property defined on that class has a UR::Object::Property with a matching &quot;class_name&quot; and &quot;property_name&quot; pair. Even those basic metadata classes have class, property and relationship metadata of their own.</dd> 
<dt>Schema Objects</dt> 
<dd>If you use the &quot;ur update classes&quot; command-line tool to manage the linkage between your database schema(s) and class structure (it's not necessary; you can also manage it by hand), then objects will also exist to represent the database entities. See also UR::DataSource::Meta</dd>
</dl> <dl> 
<dt>. tables UR::DataSource::RDBMS::Table</dt> 
 
<dt>. columns UR::DataSource::RDBMS::TableColumn</dt> 
 
<dt>. Foreign key constraints UR::DataSource::RDBMS::FkConstraint and UR::DataSource::RDBMS::FkConstraintColumn</dt> 
 
<dt>. Primary key constraints UR::DataSource::RDBMS::PkConstraintColumn</dt> 
 
<dt>. Unique constraints UR::DataSource::RDBMS::UniqueConstraintColumn</dt> 

</dl> 
<dl> 
<dt>Namespaces, Contexts and Data Sources</dt> 
<dd>Namespaces (UR::Namespace) collect and manage groups of related classes. Classes can be a member of one Namespace, and in practice will live in a subdirectory under the Namespace module's name. <p>Contexts (UR::Context) and Data Sources (UR::DataSource) provide a filtered view of the data that is reachable through the current Namespace.</p> </dd> 
<dt>Index, Change, Observer and other incidentals</dt> 
<dd>And then there's everything else <p>UR::Object::Index objects are created by the system to handle <b>get()</b> requests for non-ID parameters.</p> <p>UR::Change objects represent a change in the system during a software transaction, such as an object's property changind value or creating a new instance of something.</p> <p>UR::Observer objects manage the change subscription system, where the application can be notified of changes through callbacks. See also &quot;create_subscription&quot; in UR::Object.</p> </dd>
</dl>
