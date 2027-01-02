---
title: "Tickit::Widget::GridBox(3)"
name: "tickit-widget-gridbox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-gridbox/"
description: "\"Tickit::Widget::GridBox\" – lay out a set of child widgets in a grid"
---

<p>&quot;Tickit::Widget::GridBox&quot; – lay out a set of child widgets in a grid</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit;
   use Tickit::Widget::GridBox;
   use Tickit::Widget::Static;
   my $gridbox = Tickit::Widget::GridBox-&gt;new(
      style =&gt; {
         col_spacing =&gt; 2,
         row_spacing =&gt; 1,
      }
   )
      -&gt;append_row(
        [ Tickit::Widget::Static-&gt;new( text =&gt; "top left" ),
          Tickit::Widget::Static-&gt;new( text =&gt; "top right" ) ],
      )
      -&gt;append_row(
        [ Tickit::Widget::Static-&gt;new( text =&gt; "bottom left" ),
          Tickit::Widget::Static-&gt;new( text =&gt; "bottom right" ) ],
      );
   Tickit-&gt;new( root =&gt; $gridbox )-&gt;run;</code></pre><h2>DESCRIPTION</h2>
<p>This container widget holds a set of child widgets distributed in a regular grid shape across rows and columns.</p> <h2>STYLE</h2>
<p>The default style pen is used as the widget pen.</p>
<p>The following style keys are used:</p>
<dl> 
<dt>col_spacing =&gt; INT</dt> 
<dd>The number of columns of spacing between columns</dd> 
<dt>row_spacing =&gt; INT</dt> 
<dd>The number of rows of spacing between rows</dd>
</dl> <h2>CONSTRUCTOR</h2> <h3>new</h3>
<pre>   $gridbox = Tickit::Widget::GridBox-&gt;new( %args );
</pre>
<p>Constructs a new &quot;Tickit::Widget::GridBox&quot; object.</p> <h2>METHODS</h2> <h3>rowcount</h3> <h3>colcount</h3>
<pre>   $count = $gridbox-&gt;rowcount;
   $count = $gridbox-&gt;colcount;
</pre>
<p>Returns the number of rows or columns in the grid.</p> <h3>add</h3>
<pre>   $gridbox-&gt;add( $row, $col, $child, %opts );
</pre>
<p>Sets the child widget to display in the given grid cell. Cells do not need to be explicitly constructed; the grid will automatically expand to the size required. This method can also be used to replace an existing child at the given cell location. To remove a cell entirely, use the &quot;remove&quot; method.</p>
<p>The following options are recognised:</p>
<dl> 
<dt>col_expand =&gt; INT</dt> 
 
<dt>row_expand =&gt; INT</dt> 
<dd>Values for the &quot;expand&quot; setting for this column or row of the table. The largest &quot;expand&quot; setting for any cell in a given column or row sets the value used to distribute space to that column or row.</dd>
</dl> <h3>remove</h3>
<pre>   $gridbox-&gt;remove( $row, $col );
</pre>
<p>Removes the child widget on display in the given cell. May shrink the grid if this was the last child widget in the given row or column.</p> <h3>get</h3>
<pre>   $child = $gridbox-&gt;get( $row, $col );
</pre>
<p>Returns the child widget at the given cell in the grid. If the row or column index are beyond the bounds of the grid, or if there is no widget in the given cell, returns &quot;undef&quot;.</p> <h3>get_row</h3> <h3>get_col</h3>
<pre>   @children = $gridbox-&gt;get_row( $row );
   @children = $gridbox-&gt;get_col( $col );
</pre>
<p>Convenient shortcut to call &quot;get&quot; on an entire row or column of the grid.</p> <h3>insert_row</h3>
<pre>   $gridbox-&gt;insert_row( $before_row, [ @children ] );
</pre>
<p>Inserts a new row into the grid by moving the existing rows after it lower down. Any child widgets in the referenced array will be set on the cells of the new row, at an column corresponding to its index in the array. A child of &quot;undef&quot; will be skipped over.</p>
<p>Each element of the list should either be a widget object reference directly, or an unblessed hash reference containing additional options. (See &quot;split_widget_opts&quot; in Tickit::Widget).</p> <h3>insert_col</h3>
<pre>   $gridbox-&gt;insert_col( $before_col, [ @children ] );
</pre>
<p>Inserts a new column into the grid by moving the existing columns after it to the right. Any child widgets in the referenced array will be set on the cells of the new column, at a row corresponding to its index in the array. A child of &quot;undef&quot; will be skipped over.</p>
<p>Each child is specified as for &quot;insert_row&quot;.</p> <h3>append_row</h3>
<pre>   $gridbox-&gt;append_row( [ @children ] );
</pre>
<p>Shortcut to inserting a new row after the end of the current grid.</p> <h3>append_col</h3>
<pre>   $gridbox-&gt;append_col( [ @children ] );
</pre>
<p>Shortcut to inserting a new column after the end of the current grid.</p>
<p>These four methods return the container widget instance itself making them suitable to use as a chaining mutator; e.g.</p>

<pre>   my $container = Tickit::Widget::GridBox-&gt;new( ... )
      -&gt;append_row( [ Tickit::Widget::Static-&gt;new( ... ),
                      Tickit::Widget::Static-&gt;new( ... ) ] )
      -&gt;append_row( ... );
</pre> <h3>delete_row</h3>
<pre>   $gridbox-&gt;delete_row( $row );
</pre>
<p>Deletes a row of the grid by moving the existing rows after it higher up.</p> <h3>delete_col</h3>
<pre>   $gridbox-&gt;delete_col( $col );
</pre>
<p>Deletes a column of the grid by moving the existing columns after it to the left.</p> <h2>TODO</h2>
<ul> <li>Add &quot;move_{row,col}&quot; methods for re-ordering existing rows or columns</li> <li>Make &quot;{insert,append,delete,move}&quot; operations more efficient by deferring the &quot;children_changed&quot; call until they are done.</li>
</ul> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
