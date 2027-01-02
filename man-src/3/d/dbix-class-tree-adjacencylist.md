---
title: "DBIx::Class::Tree::AdjacencyList(3)"
name: "dbix-class-tree-adjacencylist"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-tree-adjacencylist/"
description: "DBIx::Class::Tree::AdjacencyList – Manage a tree of data using the common adjacency list model."
---

<p>DBIx::Class::Tree::AdjacencyList – Manage a tree of data using the common adjacency list model.</p> <h2>SYNOPSIS</h2>
<p>Create a table for your tree data.</p><pre><code>  CREATE TABLE employees (
    employee_id INTEGER PRIMARY KEY AUTOINCREMENT,
    parent_id INTEGER NOT NULL DEFAULT 0,
    name TEXT NOT NULL
  );</code></pre><p>In your Schema or DB class add Tree::AdjacencyList to the top of the component list.</p><pre><code>  __PACKAGE__-&gt;load_components(qw( Tree::AdjacencyList ... ));</code></pre><p>Specify the column that contains the parent ID of each row.</p><pre><code>  package My::Employee;
  __PACKAGE__-&gt;parent_column('parent_id');</code></pre><p>Optionally, automatically maintane a consistent tree structure.</p><pre><code>  __PACKAGE__-&gt;repair_tree( 1 );</code></pre><p>That's it, now you can modify and analyze the tree.</p><pre><code>  #!/usr/bin/perl
  use My::Employee;
  my $employee = My::Employee-&gt;create({ name=&gt;'Matt S. Trout' });
  my $rs = $employee-&gt;children();
  my @siblings = $employee-&gt;children();
  my $parent = $employee-&gt;parent();
  $employee-&gt;parent( 7 );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for working with adjacency lists. The adjacency list model is a very common way of representing a tree structure. In this model each row in a table has a prent ID column that references the primary key of another row in the same table. Because of this the primary key must only be one column and is usually some sort of integer. The row with a parent ID of 0 is the root node and is usually the parent of all other rows. Although, there is no limitation in this module that would stop you from having multiple root nodes.</p> <h2>METHODS</h2> <h3>parent_column</h3>
<pre>  __PACKAGE__-&gt;parent_column('parent_id');
</pre>
<p>Declares the name of the column that contains the self-referential ID which defines the parent row. This will create a has_many (children) and belongs_to (parent) relationship.</p>
<p>This method also sets up an additional has_many relationship called parents which is useful when you want to treat an adjacency list as a DAG.</p> <h3>repair_tree</h3>
<pre>  __PACKAGE__-&gt;repair_tree( 1 );
</pre>
<p>When set a true value this flag causes all changes to a node's parent to trigger an integrity check on the tree. If, when changing a node's parent to one of it's descendents then all its children will first be moved to have the same current parent, and then the node's parent is changed.</p>
<p>So, for example, if the tree is like this:</p>

<pre>  A
    B
      C
      D
        E
    F
</pre>
<p>And you execute:</p>

<pre>  $b-&gt;parent( $d );
</pre>
<p>Since D is a descendant of B then all of D's siblings get their parent changed to A. Then B's parent is set to D.</p>

<pre>  A
    C
    D
      B
      E
    F
</pre> <h3>parent</h3>
<pre>  my $parent = $employee-&gt;parent();
  $employee-&gt;parent( $parent_obj );
  $employee-&gt;parent( $parent_id );
</pre>
<p>Retrieves the object's parent object, or changes the object's parent to the specified parent or parent ID. If you would like to make the object the root node, just set the parent to 0.</p>
<p>If you are setting the parent then 0 will be returned if the specified parent is already the object's parent and 1 on success.</p> <h3>ancestors</h3>
<pre>  @list = $employee-&gt;ancestors();
</pre>
<p>Returns a list of ancestors starting with a record's parent and moving toward the tree root.</p> <h3>has_descendant</h3>
<pre>  if ($employee-&gt;has_descendant( $id )) { ... }
</pre>
<p>Returns true if the object has a descendant with the specified ID.</p> <h3>parents</h3>
<pre>  my $parents = $node-&gt;parents();
  my @parents = $node-&gt;parents();
</pre>
<p>This has_many relationship is not that useful as it will never return more than one parent due to the one-to-many structure of adjacency lists. The reason this relationship is defined is so that this tree type may be treated as if it was a DAG.</p> <h3>children</h3>
<pre>  my $children_rs = $employee-&gt;children();
  my @children = $employee-&gt;children();
</pre>
<p>Returns a list or record set, depending on context, of all the objects one level below the current one. This method is created when <b>parent_column()</b> is called, which sets up a has_many relationship called children.</p> <h3>attach_child</h3>
<pre>  $parent-&gt;attach_child( $child );
  $parent-&gt;attach_child( $child, $child, ... );
</pre>
<p>Sets the child, or children, to the new parent. Returns 1 on success and returns 0 if the parent object already has the child.</p> <h3>siblings</h3>
<pre>  my $rs = $node-&gt;siblings();
  my @siblings = $node-&gt;siblings();
</pre>
<p>Returns either a result set or an array of all other objects with the same parent as the calling object.</p> <h3>attach_sibling</h3>
<pre>  $obj-&gt;attach_sibling( $sibling );
  $obj-&gt;attach_sibling( $sibling, $sibling, ... );
</pre>
<p>Sets the passed in object(s) to have the same parent as the calling object. Returns 1 on success and 0 if the sibling already has the same parent.</p> <h3>is_leaf</h3>
<pre>  if ($obj-&gt;is_leaf()) { ... }
</pre>
<p>Returns 1 if the object has no children, and 0 otherwise.</p> <h3>is_root</h3>
<pre>  if ($obj-&gt;is_root()) { ... }
</pre>
<p>Returns 1 if the object has no parent, and 0 otherwise.</p> <h3>is_branch</h3>
<pre>  if ($obj-&gt;is_branch()) { ... }
</pre>
<p>Returns 1 if the object has a parent and has children. Returns 0 otherwise.</p> <h3>set_primary_key</h3>
<p>This method is an override of DBIx::Class' method for setting the class' primary key column(s). This method passes control right on to the normal method after first validating that only one column is being selected as a primary key. If more than one column is then an error will be thrown.</p> <h2>INHERITED METHODS</h2> <h3>DBIx::Class</h3>
<ul> <li>mk_classdata</li> <li>component_base_class</li>
</ul> <h3>DBIx::Class::Componentised</h3>
<ul> <li>inject_base</li> <li>load_components</li> <li>load_own_components</li>
</ul> <h3>Class::Data::Accessor</h3>
<dl> 
<dt>•</dt> 
<dd>mk_classaccessor</dd>
</dl> <h2>AUTHOR</h2>
<p>Aran Clary Deltac &lt;bluefeet@cpan.org&gt;</p> <h2>LICENSE</h2>
<p>You may distribute this code under the same terms as Perl itself.</p>
