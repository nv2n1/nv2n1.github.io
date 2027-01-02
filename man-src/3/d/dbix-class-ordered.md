---
title: "DBIx::Class::Ordered(3)"
name: "dbix-class-ordered"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-class-ordered/"
description: "DBIx::Class::Ordered – Modify the position of objects in an ordered list."
---

<p>DBIx::Class::Ordered – Modify the position of objects in an ordered list.</p> <h2>SYNOPSIS</h2>
<p>Create a table for your ordered data.</p><pre><code>  CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    position INTEGER NOT NULL
  );</code></pre><p>Optionally, add one or more columns to specify groupings, allowing you to maintain independent ordered lists within one table:</p><pre><code>  CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    position INTEGER NOT NULL,
    group_id INTEGER NOT NULL
  );</code></pre><p>Or even</p><pre><code>  CREATE TABLE items (
    item_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    position INTEGER NOT NULL,
    group_id INTEGER NOT NULL,
    other_group_id INTEGER NOT NULL
  );</code></pre><p>In your Schema or DB class add "Ordered" to the top of the component list.</p><pre><code>  __PACKAGE__-&gt;load_components(qw( Ordered ... ));</code></pre><p>Specify the column that stores the position number for each row.</p><pre><code>  package My::Item;
  __PACKAGE__-&gt;position_column('position');</code></pre><p>If you are using one grouping column, specify it as follows:</p><pre><code>  __PACKAGE__-&gt;grouping_column('group_id');</code></pre><p>Or if you have multiple grouping columns:</p><pre><code>  __PACKAGE__-&gt;grouping_column(['group_id', 'other_group_id']);</code></pre><p>That's it, now you can change the position of your objects.</p><pre><code>  #!/use/bin/perl
  use My::Item;
  my $item = My::Item-&gt;create({ name=&gt;'Matt S. Trout' });
  # If using grouping_column:
  my $item = My::Item-&gt;create({ name=&gt;'Matt S. Trout', group_id=&gt;1 });
  my $rs = $item-&gt;siblings();
  my @siblings = $item-&gt;siblings();
  my $sibling;
  $sibling = $item-&gt;first_sibling();
  $sibling = $item-&gt;last_sibling();
  $sibling = $item-&gt;previous_sibling();
  $sibling = $item-&gt;next_sibling();
  $item-&gt;move_previous();
  $item-&gt;move_next();
  $item-&gt;move_first();
  $item-&gt;move_last();
  $item-&gt;move_to( $position );
  $item-&gt;move_to_group( 'groupname' );
  $item-&gt;move_to_group( 'groupname', $position );
  $item-&gt;move_to_group( {group_id=&gt;'groupname', 'other_group_id=&gt;'othergroupname'} );
  $item-&gt;move_to_group( {group_id=&gt;'groupname', 'other_group_id=&gt;'othergroupname'}, $position );</code></pre><h2>DESCRIPTION</h2>
<p>This module provides a simple interface for modifying the ordered position of DBIx::Class objects.</p> <h2>AUTO UPDATE</h2>
<p>All of the move_* methods automatically update the rows involved in the query. This is not configurable and is due to the fact that if you move a record it always causes other records in the list to be updated.</p> <h2>METHODS</h2> <h3>position_column</h3>
<pre>  __PACKAGE__-&gt;position_column('position');
</pre>
<p>Sets and retrieves the name of the column that stores the positional value of each record. Defaults to &quot;position&quot;.</p> <h3>grouping_column</h3>
<pre>  __PACKAGE__-&gt;grouping_column('group_id');
</pre>
<p>This method specifies a column to limit all queries in this module by. This effectively allows you to have multiple ordered lists within the same table.</p> <h3>null_position_value</h3>
<pre>  __PACKAGE__-&gt;null_position_value(undef);
</pre>
<p>This method specifies a value of &quot;position_column&quot; which <b>would</b> <b>never be assigned to a row</b> during normal operation. When a row is moved, its position is set to this value temporarily, so that any unique constraints can not be violated. This value defaults to 0, which should work for all cases except when your positions do indeed start from 0.</p> <h3>siblings</h3>
<pre>  my $rs = $item-&gt;siblings();
  my @siblings = $item-&gt;siblings();
</pre>
<p>Returns an <b>ordered</b> resultset of all other objects in the same group excluding the one you called it on.</p>
<p>The ordering is a backwards-compatibility artifact - if you need a resultset with no ordering applied use &quot;_siblings&quot;</p> <h3>previous_siblings</h3>
<pre>  my $prev_rs = $item-&gt;previous_siblings();
  my @prev_siblings = $item-&gt;previous_siblings();
</pre>
<p>Returns a resultset of all objects in the same group positioned before the object on which this method was called.</p> <h3>next_siblings</h3>
<pre>  my $next_rs = $item-&gt;next_siblings();
  my @next_siblings = $item-&gt;next_siblings();
</pre>
<p>Returns a resultset of all objects in the same group positioned after the object on which this method was called.</p> <h3>previous_sibling</h3>
<pre>  my $sibling = $item-&gt;previous_sibling();
</pre>
<p>Returns the sibling that resides one position back. Returns 0 if the current object is the first one.</p> <h3>first_sibling</h3>
<pre>  my $sibling = $item-&gt;first_sibling();
</pre>
<p>Returns the first sibling object, or 0 if the first sibling is this sibling.</p> <h3>next_sibling</h3>
<pre>  my $sibling = $item-&gt;next_sibling();
</pre>
<p>Returns the sibling that resides one position forward. Returns 0 if the current object is the last one.</p> <h3>last_sibling</h3>
<pre>  my $sibling = $item-&gt;last_sibling();
</pre>
<p>Returns the last sibling, or 0 if the last sibling is this sibling.</p> <h3>move_previous</h3>
<pre>  $item-&gt;move_previous();
</pre>
<p>Swaps position with the sibling in the position previous in the list. Returns 1 on success, and 0 if the object is already the first one.</p> <h3>move_next</h3>
<pre>  $item-&gt;move_next();
</pre>
<p>Swaps position with the sibling in the next position in the list. Returns 1 on success, and 0 if the object is already the last in the list.</p> <h3>move_first</h3>
<pre>  $item-&gt;move_first();
</pre>
<p>Moves the object to the first position in the list. Returns 1 on success, and 0 if the object is already the first.</p> <h3>move_last</h3>
<pre>  $item-&gt;move_last();
</pre>
<p>Moves the object to the last position in the list. Returns 1 on success, and 0 if the object is already the last one.</p> <h3>move_to</h3>
<pre>  $item-&gt;move_to( $position );
</pre>
<p>Moves the object to the specified position. Returns 1 on success, and 0 if the object is already at the specified position.</p> <h3>move_to_group</h3>
<pre>  $item-&gt;move_to_group( $group, $position );
</pre>
<p>Moves the object to the specified position of the specified group, or to the end of the group if $position is undef. 1 is returned on success, and 0 is returned if the object is already at the specified position of the specified group.</p>
<p>$group may be specified as a single scalar if only one grouping column is in use, or as a hashref of column =&gt; value pairs if multiple grouping columns are in use.</p> <h3>insert</h3>
<p>Overrides the DBIC <b>insert()</b> method by providing a default position number. The default will be the number of rows in the table +1, thus positioning the new record at the last position.</p> <h3>update</h3>
<p>Overrides the DBIC <b>update()</b> method by checking for a change to the position and/or group columns. Movement within a group or to another group is handled by repositioning the appropriate siblings. Position defaults to the end of a new group if it has been changed to undef.</p> <h3>delete</h3>
<p>Overrides the DBIC <b>delete()</b> method by first moving the object to the last position, then deleting it, thus ensuring the integrity of the positions.</p> <h2>METHODS FOR EXTENDING ORDERED</h2>
<p>You would want to override the methods below if you use sparse (non-linear) or non-numeric position values. This can be useful if you are working with preexisting non-normalised position data, or if you need to work with materialized path columns.</p> <h3>_position_from_value</h3>
<pre>  my $num_pos = $item-&gt;_position_from_value ( $pos_value )
</pre>
<p>Returns the <b>absolute numeric position</b> of an object with a <b>position</b> <b>value</b> set to $pos_value. By default simply returns $pos_value.</p> <h3>_position_value</h3>
<pre>  my $pos_value = $item-&gt;_position_value ( $pos )
</pre>
<p>Returns the <b>value</b> of &quot;position_column&quot; of the object at numeric position $pos. By default simply returns $pos.</p> <h3>_initial_position_value</h3>
<pre>  __PACKAGE__-&gt;_initial_position_value(0);
</pre>
<p>This method specifies a <b>value</b> of &quot;position_column&quot; which is assigned to the first inserted element of a group, if no value was supplied at insertion time. All subsequent values are derived from this one by &quot;_next_position_value&quot; below. Defaults to 1.</p> <h3>_next_position_value</h3>
<pre>  my $new_value = $item-&gt;_next_position_value ( $position_value )
</pre>
<p>Returns a position <b>value</b> that would be considered &quot;next&quot; with regards to $position_value. Can be pretty much anything, given that &quot;$position_value &lt; $new_value&quot; where &quot;&lt;&quot; is the SQL comparison operator (usually works fine on strings). The default method expects $position_value to be numeric, and returns &quot;$position_value + 1&quot;</p> <h3>_shift_siblings</h3>
<pre>  $item-&gt;_shift_siblings ($direction, @between)
</pre>
<p>Shifts all siblings with <b>positions values</b> in the range @between (inclusive) by one position as specified by $direction (left if &lt; 0, <br/> right if &gt; 0). By default simply increments/decrements each &quot;position_column&quot; value by 1, doing so in a way as to not violate any existing constraints.</p>
<p>Note that if you override this method and have unique constraints including the &quot;position_column&quot; the shift is not a trivial task. Refer to the implementation source of the default method for more information.</p> <h2>CAVEATS</h2> <h3>Resultset Methods</h3>
<p>Note that all Insert/Create/Delete overrides are happening on DBIx::Class::Row methods only. If you use the DBIx::Class::ResultSet versions of update or delete, all logic present in this module will be bypassed entirely (possibly resulting in a broken order-tree). Instead always use the update_all and delete_all methods, which will invoke the corresponding row method on every member of the given resultset.</p> <h3>Race Condition on Insert</h3>
<p>If a position is not specified for an insert, a position will be chosen based either on &quot;_initial_position_value&quot; or &quot;_next_position_value&quot;, depending if there are already some items in the current group. The space of time between the necessary selects and insert introduces a race condition. Having unique constraints on your position/group columns, and using transactions (see &quot;txn_do&quot; in DBIx::Class::Storage) will prevent such race conditions going undetected.</p> <h3>Multiple Moves</h3>
<p>If you have multiple same-group result objects already loaded from storage, you need to be careful when executing &quot;move_*&quot; operations on them: without a &quot;position_column&quot; reload the &quot;_position_value&quot; of the &quot;siblings&quot; will be out of sync with the underlying storage.</p>
<p>Starting from version 0.082800 DBIC will implicitly perform such reloads when the &quot;move_*&quot; happens as a part of a transaction (a good example of such situation is &quot;$ordered_resultset-&gt;delete_all&quot;).</p>
<p>If it is not possible for you to wrap the entire call-chain in a transaction, you will need to call &quot;discard_changes&quot; in DBIx::Class::Row to get an object up-to-date before proceeding, otherwise undefined behavior will result.</p> <h3>Default Values</h3>
<p>Using a database defined default_value on one of your group columns could result in the position not being assigned correctly.</p> <h2>FURTHER QUESTIONS?</h2>
<p>Check the list of additional DBIC resources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This module is free software copyright by the DBIx::Class (DBIC) authors. You can redistribute it and/or modify it under the same terms as the DBIx::Class library.</p>
