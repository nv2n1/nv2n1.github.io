---
title: "DBIx::Class::Tree::AdjacencyList::Ordered(3)"
name: "dbix-class-tree-adjacencylist-ordered"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-tree-adjacencylist-ordered/"
description: "DBIx::Class::Tree::AdjacencyList::Ordered – Glue DBIx::Class::Ordered and DBIx::Class::Tree::AdjacencyList together."
---

<p>DBIx::Class::Tree::AdjacencyList::Ordered – Glue DBIx::Class::Ordered and DBIx::Class::Tree::AdjacencyList together.</p> <h2>SYNOPSIS</h2>
<p>Create a table for your tree data.</p><pre><code>  CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    parent_id INTEGER NOT NULL DEFAULT 0,
    position INTEGER NOT NULL,
    name TEXT NOT NULL
  );</code></pre><p>In your Schema or DB class add Tree::AdjacencyList::Ordered to the front of the component list.</p><pre><code>  __PACKAGE__-&gt;load_components(qw( Tree::AdjacencyList::Ordered ... ));</code></pre><p>Specify the column that contains the parent ID and position of each row.</p><pre><code>  package My::Employee;
  __PACKAGE__-&gt;position_column('position');
  __PACKAGE__-&gt;parent_column('parent_id');</code></pre><p>This module provides a few extra methods beyond what DBIx::Class::Ordered and DBIx::Class::Tree::AdjacencyList already provide.</p><pre><code>  my $parent = $item-&gt;parent();
  $item-&gt;parent( $parent_obj );
  $item-&gt;parent( $parent_id );
  
  my $children_rs = $item-&gt;children();
  my @children = $item-&gt;children();
  
  $parent-&gt;append_child( $child );
  $parent-&gt;prepend_child( $child );
  
  $this-&gt;attach_before( $that );
  $this-&gt;attach_after( $that );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides methods for working with adjacency lists and ordered rows. All of the methods that DBIx::Class::Ordered and DBIx::Class::Tree::AdjacencyList provide are available with this module.</p> <h2>METHODS</h2> <h3>parent_column</h3>
<pre>  __PACKAGE__-&gt;parent_column('parent_id');
</pre>
<p>Works the same as AdjacencyList's <b>parent_column()</b> method, but it declares the <b>children()</b> has many relationship to be ordered by the position column.</p> <h3>parent</h3>
<pre>  my $parent = $item-&gt;parent();
  $item-&gt;parent( $parent_obj );
  $item-&gt;parent( $parent_id );
</pre>
<p>This method overrides AdjacencyList's <b>parent()</b> method but modifies it so that the object is moved to the last position, then the parent is changed, and then it is moved to the last position of the new list, thus maintaining the intergrity of the ordered lists.</p> <h3>children</h3>
<pre>  my $children_rs = $item-&gt;children();
  my @children = $item-&gt;children();
</pre>
<p>This method works just like it does in the DBIx::Class::Tree::AdjacencyList module except it orders the children by there position.</p> <h3>append_child</h3>
<pre>  $parent-&gt;append_child( $child );
</pre>
<p>Sets the child to have the specified parent and moves the child to the last position.</p> <h3>prepend_child</h3>
<pre>  $parent-&gt;prepend_child( $child );
</pre>
<p>Sets the child to have the specified parent and moves the child to the first position.</p> <h3>attach_before</h3>
<pre>  $this-&gt;attach_before( $that );
</pre>
<p>Attaches the object at the position just before the calling object's position.</p> <h3>attach_after</h3>
<pre>  $this-&gt;attach_after( $that );
</pre>
<p>Attaches the object at the position just after the calling object's position.</p> <h2>INHERITED METHODS</h2> <h3>DBIx::Class::Ordered</h3>
<ul> <li>siblings</li> <li>first_sibling</li> <li>last_sibling</li> <li>previous_sibling</li> <li>next_sibling</li> <li>move_previous</li> <li>move_next</li> <li>move_first</li> <li>move_last</li> <li>move_to</li> <li>insert</li> <li>delete</li>
</ul> <h3>DBIx::Class::Tree::AdjacencyList</h3>
<ul> <li>parent_column</li> <li>parent</li> <li>attach_child</li> <li>siblings</li> <li>attach_sibling</li>
</ul> <h3>DBIx::Class</h3>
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
