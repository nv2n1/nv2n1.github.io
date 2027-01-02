---
title: "DBIx::Class::Tree::NestedSet(3)"
name: "dbix-class-tree-nestedset"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-tree-nestedset/"
description: "DBIx::Class::Tree::NestedSet – Manage trees of data using the nested set model"
---

<p>DBIx::Class::Tree::NestedSet – Manage trees of data using the nested set model</p> <h2>SYNOPSIS</h2>
<p>Create a table for your tree data.</p><pre><code>    CREATE TABLE Department (
      id       INTEGER PRIMARY KEY AUTOINCREMENT,
      root_id  integer,
      lft      integer NOT NULL,
      rgt      integer NOT NULL,
      level    integer NOT NULL,
      name     text NOT NULL,
    );</code></pre><p>In your Schema or DB class add Tree::NestedSet to the top of the component list.</p><pre><code>  __PACKAGE__-&gt;load_components(qw( Tree::NestedSet ... ));</code></pre><p>Specify the columns required by the module.</p><pre><code>  package My::Department;
  __PACKAGE__-&gt;tree_columns({
      root_column     =&gt; 'root_id',
      left_column     =&gt; 'lft',
      right_column    =&gt; 'rgt',
      level_column    =&gt; 'level',
  });</code></pre><p>Using it:</p><pre><code>  my $root        = My::Department-&gt;create({ ... });
  my $child       = $root-&gt;add_to_children({ ... });
  my $rs          = $root-&gt;children;
  my @descendants = $root-&gt;children;
  my $parent      = $child-&gt;parent;
  my $rs          = $child-&gt;ancestors;
  my @ancestors   = $child-&gt;ancestors;</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for working with nested set trees. The nested tree model is a way of representing hierarchical information in a database. This takes a different approach to the Adjacency List implementation. (see DBIx::Class::Tree::AdjacencyList which uses &quot;parent&quot; relationships in a recursive manner.</p>
<p>The NestedSet implementation can be more efficient for most searches than the Adjacency List Implementation, for example, to obtain all descendants requires recursive queries in the Adjacency List implementation but is a single query in the NestedSet implementation.</p>
<p>The trade-off is that NestedSet inserts are more expensive so it is most useful if you have an application that does many reads but few inserts.</p>
<p>More about NestedSets can be found at &lt;http://en.wikipedia.org/wiki/Nested_set_model&gt;</p>
<p>Oh, and although I give some code examples of familial relationships (where there are usually two parents), both Adjacency List and NestedSet implementations can only have one parent.</p> <h2>RELATIONS</h2>
<p>This module automatically creates several relationships.</p> <h3>root</h3>
<pre>  $root_node = $node-&gt;root;
</pre>
<p>A belongs_to relation to the root of $nodes tree.</p> <h3>nodes</h3>
<pre>  $all_nodes = $node-&gt;nodes;
  $new_node  = $node-&gt;add_to_nodes({name =&gt; 'Mens Wear'});
</pre>
<p>A has_many relationship to all the nodes of $nodes tree.</p>
<p>Adding to this relationship creates a rightmost child to $node.</p> <h3>parent</h3>
<pre>  $parent = $node-&gt;parent;
</pre>
<p>A belongs_to relationship to the parent node of $nodes tree.</p>
<p>Note that only the root node does not have a parent.</p> <h3>children</h3>
<pre>  $rs          = $node-&gt;children;
  @children    = $node-&gt;children;
  $child       = $node-&gt;add_to_children({name =&gt; 'Toys'});
</pre>
<p>A has_many relation to the children of $node.</p>
<p>Adding to this relationship creates a rightmost child to $node.</p> <h3>descendants</h3>
<pre>  $rs          = $node-&gt;descendants;
  @descendants = $node-&gt;descendants;
  $child       = $node-&gt;add_to_descendants({name =&gt; 'Mens Wear'});
</pre>
<p>A has_many relation to the descendants of $node.</p>
<p>Adding to this relationship creates a rightmost child to $node.</p> <h3>ancestors</h3>
<pre>  $rs          = $node-&gt;ancestors;
  @ancestors   = $node-&gt;ancestors;
  $parent      = $node-&gt;add_to_ancestors({name =&gt; 'Head office'});
</pre>
<p>A has_many relation to the ancestors of $node.</p>
<p>Adding to this relationship creates a new node in place of $node and makes it the parent of $node. All descendants of $node will likewise be pushed town the hierarchy.</p> <h2>METHODS</h2>
<p>Many methods have alternative names, e.g. &quot;left_siblings&quot; and &quot;previous_siblings&quot;</p>
<p>This is in deference to the DBIx::Class::Ordered module which uses terms &quot;previous&quot; &quot;next&quot; &quot;first&quot; and &quot;last&quot;.</p>
<p>Similarly DBIx::Class::Tree::AdjacencyList::Ordered uses terms &quot;append&quot;, &quot;prepend&quot;, &quot;before&quot; and &quot;after&quot;</p>
<p>However, my preference to use terms &quot;left&quot; and &quot;right&quot; consistently when using this module. However, the other names are available if you are more familiar with those modules.</p> <h3>tree_columns</h3>
<pre>  __PACKAGE__-&gt;tree_columns({
      left_column   =&gt; 'lft',
      right_column  =&gt; 'rgt',
      root_column   =&gt; 'root_id',
      level_column  =&gt; 'level',
  });
</pre>
<p>Declare the name of the columns defined in the database schema.</p>
<p>None of these columns should be modified outside if this module. left_column and right_column are unlikely to be of any use to your application. They should be integer fields.</p>
<p>Multiple trees are allowed in the same table, each tree will have a unique value in the root_column. In the current implementation this should be an integer field</p>
<p>The level_column may be of use in your application, it defines the depth of each node in the tree (with the root at level zero).</p> <h3>create</h3>
<pre>  my $tree    = $schema-&gt;resultset('My::Department')-&gt;create({
      name    = 'Head Office',
  });
  my $tree    = $schema-&gt;resultset('My::Department')-&gt;create({
      name    = 'UK Office',
      root_id = $uk_office_ident,
  });
</pre>
<p>Creates a new root node.</p>
<p>If the root_column (root_id) is not provided then it defaults to producing a node where the root_column has the same value as the primary key. This will croak if the table is defined with multiple key primary index.</p>
<p>Note that no checks (yet) are made to stop you creating another key with the same root_id as an existing tree. If you do so you will get into a terrible mess!</p> <h3>delete</h3>
<pre>  $department-&gt;delete;
</pre>
<p>This will delete the node and all descendants. Cascade Delete is turned off in the has_many relationships &quot;nodes&quot; &quot;children&quot; &quot;descendants&quot; so that delete DTRT.</p> <h3>is_root</h3>
<pre>  if ($node-&gt;is_root) {
      print &quot;Node is a root\n&quot;;
  }
</pre>
<p>Returns true if the $node is a root node</p> <h3>is_branch</h3>
<pre>  $has_children = $node-&gt;is_branch;
</pre>
<p>Returns true if the node is a branche (i.e. has children)</p> <h3>is_leaf</h3>
<pre>  $is_terminal_node = $node-&gt;is_leaf;
</pre>
<p>Returns true if the node is a leaf (i.e. it has no children)</p> <h3>siblings</h3>
<pre>  @siblings    = $node-&gt;siblings;
  $siblings_rs = $node-&gt;siblings;
</pre>
<p>Returns all siblings of this $node excluding $node itself.</p>
<p>Since a root node has no siblings it returns undef.</p> <h3>left_siblings (or previous_siblings)</h3>
<pre>  @younger_siblings    = $node-&gt;left_siblings;
  $younger_siblings_rs = $node-&gt;left_siblings;
</pre>
<p>Returns all siblings of this $node to the left this $node.</p>
<p>Since a root node has no siblings it returns undef.</p> <h3>right_siblings (or next_siblings)</h3>
<pre>  @older_siblings      = $node-&gt;right_siblings;
  $older_siblings_rs   = $node-&gt;right_siblings;
</pre>
<p>Returns all siblings of this $node to the right of this $node.</p>
<p>Since a root node has no siblings it returns undef.</p> <h3>left_sibling (or previous_sibling)</h3>
<pre>  $younger_sibling = $node-&gt;left_sibling;
</pre>
<p>Returns the sibling immediately to the left of this $node (if any).</p> <h3>right_sibling (or next_sibling)</h3>
<pre>  $older_sibling = $node-&gt;right_sibling;
</pre>
<p>Returns the sibling immediately to the right of this $node (if any).</p> <h3>leftmost_sibling (or first_sibling)</h3>
<pre>  $youngest_sibling = $node-&gt;leftmost_sibling;
</pre>
<p>Returns the left most sibling relative to this $node (if any).</p>
<p>Does not return this $node if this node is the leftmost sibling.</p> <h3>rightmost_sibling (or last_sibling)</h3>
<pre>  $oldest_sibling = $node-&gt;rightmost_sibling;
</pre>
<p>Returns the right most sibling relative to this $node (if any).</p>
<p>Does not return this $node if this node is the rightmost sibling.</p> <h3>CREATE METHODS</h3>
<p>The following create methods create a new node in relation to an existing node.</p> <h3>create_right_sibling</h3>
<pre>  $bart-&gt;create_right_sibling({ name =&gt; 'Lisa' });
</pre>
<p>Create a new node as a right sibling to $bart.</p> <h3>create_left_sibling</h3>
<pre>  $bart-&gt;create_left_sibling({ name =&gt; 'Maggie' });
</pre>
<p>Create a new node as a left sibling to $bart.</p> <h3>create_rightmost_child</h3>
<pre>  $homer-&gt;create_rightmost_child({ name =&gt; 'Lisa' });
</pre>
<p>Create a new node as a rightmost child to $homer</p> <h3>create_leftmost_child</h3>
<pre>  $homer-&gt;create_leftmost_child({ name =&gt; 'Maggie' });
</pre>
<p>Create a new node as a leftmost child to $homer</p> <h3>ATTACH METHODS</h3>
<p>The following attach methods take an existing node (and all of it's descendants) and attaches them to the tree in relation to an existing node.</p>
<p>The node being inserted can either be from the same tree (as identified by the root_column) or from another tree. If the root of another tree is attached then the whole of that tree becomes a sub-tree of this node's tree.</p>
<p>The only restriction is that the node being attached cannot be an ancestor of this node.</p>
<p>When attaching multiple nodes we try to DWIM so that the order they are specified in the call represents the order they appear in the siblings list.</p>
<p>e.g. if we had a parent with children A,B,C,D,E</p>
<p>and we attached nodes 1,2,3 in the following calls, we expect the following results.</p>

<pre>  $parent-&gt;attach_rightmost_child    1,2,3 gives us children A,B,C,D,E,1,2,3
  $parent-&gt;attach_leftmost_child     1,2,3 gives us children 1,2,3,A,B,C,D,E
  $child_C-&gt;attach_right_sibling     1,2,3 gives us children A,B,C,1,2,3,D,E
  $child_C-&gt;attach_left_sibling      1,2,3 gives us children A,B,1,2,3,C,D,E
  $child_C-&gt;attach_rightmost_sibling 1,2,3 gives us children A,B,C,D,E,1,2,3
  $child_C-&gt;attach_leftmost_sibling  1,2,3 gives us children 1,2,3,A,B,C,D,E
</pre> <h3>attach_rightmost_child (or append_child)</h3>
<pre>  $parent-&gt;attach_rightmost_child($other_node);
  $parent-&gt;attach_rightmost_child($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $parent as the rightmost children.</p> <h3>attach_leftmost_child</h3>
<pre>  $parent-&gt;attach_leftmost_child($other_node);
  $parent-&gt;attach_leftmost_child($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $parent as the leftmost children.</p> <h3>attach_right_sibling (or attach_after)</h3>
<pre>  $node-&gt;attach_right_sibling($other_node);
  $node-&gt;attach_right_sibling($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $node as it's siblings.</p> <h3>attach_left_sibling</h3>
<pre>  $node-&gt;attach_left_sibling($other_node);
  $node-&gt;attach_left_sibling($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $node as it's left siblings.</p> <h3>attach_rightmost_sibling</h3>
<pre>  $node-&gt;attach_rightmost_sibling($other_node);
  $node-&gt;attach_rightmost_sibling($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $node as it's rightmost siblings.</p> <h3>attach_leftmost_sibling</h3>
<pre>  $node-&gt;attach_leftmost_sibling($other_node);
  $node-&gt;attach_leftmost_sibling($other_node_1, $other_node_2, ...);
</pre>
<p>Attaches the other_nodes to $node as it's leftmost siblings.</p> <h3>move_left (or move_previous)</h3>
<pre>  $node-&gt;move_left;
</pre>
<p>Exchange the $node with the sibling immediately to the left and return the node it exchanged with.</p>
<p>If the $node is already the leftmost node then no exchange takes place and the method returns undef.</p> <h3>move_right (or move_next)</h3>
<pre>  $node-&gt;move_right;
</pre>
<p>Exchange the $node with the sibling immediately to the right and return the node it exchanged with.</p>
<p>If the $node is already the rightmost node then no exchange takes place and the method returns undef.</p> <h3>move_leftmost (or move_first)</h3>
<pre>  $node-&gt;move_leftmost;
</pre>
<p>Exchange the $node with the leftmost sibling and return the node it exchanged with.</p>
<p>If the $node is already the leftmost node then no exchange takes place and the method returns undef.</p> <h3>move_rightmost (or move_last)</h3>
<pre>  $node-&gt;move_rightmost;
</pre>
<p>Exchange the $node with the rightmost sibling and return the node it exchanged with.</p>
<p>If the $node is already the rightmost node then no exchange takes place and the method returns undef.</p> <h3>CUTTING METHODS</h3> <h3>take_cutting</h3>
<p>Cuts the invocant and its descendants out of the tree they are in, making the invocant the root of a new tree. Returns the modified invocant.</p> <h3>dissolve</h3>
<p>Dissolves the entire thread, that is turn each node of the thread into a single-item tree of its own.</p> <h2>CAVEATS</h2> <h3>Multiple Column Primary Keys</h3>
<p>Support for Multiple Column Primary Keys is limited (mainly because I rarely use them) but I have tried to make it possible to use them. Please let me know if this does not work as well as you expect.</p> <h3>discard_changes</h3>
<p>By the nature of Nested Set implementations, moving, inserting or deleting nodes in the tree will potentially update many (sometimes most) other nodes.</p>
<p>Even if you have preloaded some of the objects, if you make a change to one object the other objects will not reflect their new value until you have reloaded them from the database. (see &quot;discard_changes&quot; in DBIx::Class::Row)</p>
<p>A simple demonstration of this</p>

<pre>  $grampa   = $schema-&gt;schema-&gt;resultset('Simpsons')-&gt;create({ name =&gt; 'Abraham' });
  $homer    = $grampa-&gt;add_children({name =&gt; 'Homer'});
  $bart     = $homer-&gt;add_children({name =&gt; 'Bart'});
</pre>
<p>The methods in this module will do their best to keep instances that they know about updated. For example the first call to &quot;add_children&quot; in the above example will update $grampa and $homer with the latest changes to the database.</p>
<p>However, the second call to &quot;add_children&quot; only knows about $homer and $bart and in adding a new node to the tree it will update the $grampa node in the database. To ensure you have the latest changes do the following.</p>

<pre>  $grampa-&gt;discard_changes.
</pre>
<p>Not doing so will have unpredictable results.</p> <h2>AUTHORS</h2>
<p>Code by Ian Docherty &lt;pause@iandocherty.com&gt;</p>
<p>Based on original code by Florian Ragwitz &lt;rafl@debian.org&gt;</p>
<p>Incorporating ideas and code from Pedro Melo &lt;melo@simplicidade.org&gt;</p>
<p>Special thanks to Moritz Lenz who sent in lots of patches and changes for version 0.08</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2009-2011 The above authors</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.10.0 or, at your option, any later version of Perl 5 you may have available.</p>
