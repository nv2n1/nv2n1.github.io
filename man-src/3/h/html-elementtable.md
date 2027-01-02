---
title: "HTML::ElementTable(3)"
name: "html-elementtable"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-elementtable/"
description: "HTML::ElementTable – Perl extension for manipulating a table composed of HTML::Element style components."
---

<p>HTML::ElementTable – Perl extension for manipulating a table composed of HTML::Element style components.</p> <h2>SYNOPSIS</h2>
<pre><code>  use HTML::ElementTable;
  # Create a table 0..10 x 0..12
  $t = new HTML::ElementTable maxrow =&gt; 10, maxcol =&gt; 12;
  # Populate cells with coordinates
  $t-&gt;table-&gt;push_position;
  # Manipulate &lt;TABLE&gt; tag
  $t-&gt;attr('cellspacing',0);
  $t-&gt;attr('border',1);
  $t-&gt;attr('bgcolor','#DDBB00');
  # Manipulate entire table - optimize on &lt;TR&gt; or pass to all &lt;TD&gt;
  $t-&gt;table-&gt;attr('align','left');
  $t-&gt;table-&gt;attr('valign','top');
  # Manipulate rows (optimizes on &lt;TR&gt; if possible)
  $t-&gt;row(0,2,4,6)-&gt;attr('bgcolor','#9999FF');
  # Manipulate columns (all go to &lt;TD&gt; tags within column)
  $t-&gt;col(0,4,8,12)-&gt;attr('bgcolor','#BBFFBB');
  # Manipulate boxes (all go to &lt;TD&gt; elements
  # unless it contains full rows, then &lt;TR&gt;)
  $t-&gt;box(7,1 =&gt; 10,3)-&gt;attr('bgcolor','magenta');
  $t-&gt;box(7,7 =&gt; 10,5)-&gt;attr('bgcolor','magenta');
  $t-&gt;box(8,9 =&gt; 9,11)-&gt;attr('bgcolor','magenta');
  $t-&gt;box(7,10 =&gt; 10,10)-&gt;attr('bgcolor','magenta');
  # individual &lt;TD&gt; or &lt;TH&gt; attributes
  $t-&gt;cell(8,6)-&gt;attr('bgcolor','#FFAAAA');
  $t-&gt;cell(9,6)-&gt;attr('bgcolor','#FFAAAA');
  $t-&gt;cell(7,9, 10,9, 7,11, 10,11)-&gt;attr('bgcolor','#FFAAAA');
  # Take a look
  print $t-&gt;as_HTML;</code></pre><h2>DESCRIPTION</h2>
<p>HTML::ElementTable provides a highly enhanced HTML::ElementSuper structure with methods designed to easily manipulate table elements by using coordinates. Elements can be manipulated in bulk by individual cells, arbitrary groupings of cells, boxes, columns, rows, or the entire table.</p> <h2>PUBLIC METHODS</h2>
<p>Table coordinates start at 0,0 in the upper left cell.</p>
<p>CONSTRUCTORS</p>
<dl> 
<dt><b>new()</b></dt> 
 
<dt>new(maxrow =&gt; row, maxcol =&gt; col)</dt> 
<dd>Return a new HTML::ElementTable object. If the number of rows and columns were provided, all elements required for the rows and columns will be initialized as well. See <b>extent()</b>.</dd> 
<dt>new_from_tree($tree)</dt> 
<dd>Takes an existing top-level HTML::Element representing a table and converts the entire table structure into a cohesive HTML::ElementTable construct. (this is potentially useful if you want to use the power of this module for editing HTML tables <i>in situ</i> within an HTML::Element tree).</dd>
</dl>
<p>TABLE CONFIGURATION</p>
<dl> 
<dt><b>extent()</b></dt> 
 
<dt>extent(maxrow, maxcolumn)</dt> 
<dd>Set or return the extent of the current table. The <i>maxrow</i> and <i>maxcolumn</i> parameters indicate the maximum row and column coordinates you desire in the table. These are the coordinates of the lower right cell in the table, starting from (0,0) at the upper left. Providing a smaller extent than the current one will shrink the table with no ill effect, provided you do not mind losing the information in the clipped cells.</dd> 
<dt><b>maxrow()</b></dt> 
<dd>Set or return the coordinate of the last row.</dd> 
<dt><b>maxcol()</b></dt> 
<dd>Set or return the coordinate of the last column.</dd>
</dl>
<p>ELEMENT ACCESS</p>
<p>Unless accessing a single element, most table element access is accomplished through <i>globs</i>, which are collections of elements that behave as if they were a single element object.</p>
<p>Whenever possible, globbed operations are optimized into the most appropriate element. For example, if you set an attribute for a row glob, the attribute will be set either on the &lt;TR&gt; element or the collected &lt;TD&gt; elements, whichever is appropriate.</p>
<p>See <b>HTML::ElementGlob</b>(3) for more information on element globs.</p>
<dl> 
<dt>cell(row,col,[row2,col2],[...])</dt> 
<dd>Access an individual cell or collection of cells by their coordinates.</dd> 
<dt>row(row,[row2,...])</dt> 
<dd>Access the contents of a row or collection of rows by row coordinate.</dd> 
<dt>col(col,[col2,...])</dt> 
<dd>Access the contents of a column or collection of columns by column coordinate.</dd> 
<dt>box(row_a1,col_a1,row_a2,col_a2,[row_b1,col_b1,row_b2,col_b2],[...])</dt> 
<dd>Access the contents of a span of cells, specified as a box consisting of two sets of coordinates. Multiple boxes can be specified.</dd> 
<dt><b>table()</b></dt> 
<dd>Access all cells in the table. This is different from manipulating the table object itself, which is reserved for such things as CELLSPACING and other attributes specific to the &lt;TABLE&gt; tag. However, since <b>table()</b> returns a glob of cells, if the attribute is more appropriate for the top level &lt;TABLE&gt; tag, it will be placed there rather than in each &lt;TR&gt; tag or every &lt;TD&gt; tag.</dd>
</dl>
<p>ELEMENT/GLOB METHODS</p>
<p>The interfaces to a single table element or a glob of elements are identical. All methods available from the HTML::ElementSuper class are also available to a table element or glob of elements. See <b>HTML::ElementSuper</b>(3) for details on these methods.</p>
<p>Briefly, here are some of the more useful methods provided by HTML::ElementSuper:</p>
<dl> 
<dt><b>attr()</b></dt> 
 
<dt><b>push_content()</b></dt> 
 
<dt><b>replace_content()</b></dt> 
 
<dt><b>wrap_content()</b></dt> 
 
<dt>clone([element])</dt> 
 
<dt>mask([mode])</dt> 

</dl>
<p>TABLE SPECIFIC EXTENSIONS</p>
<dl> 
<dt>blank_fill([mode])</dt> 
<dd>Set or return the current fill mode for blank cells. The default is 0 for HTML::Element::Table elements. When most browsers render tables, if they are empty you will get a box the color of your browser background color rather than the BGCOLOR of that cell. When enabled, empty cells are provided with an '&amp;nbsp;', or invisible content, which will trigger the rendering of the BGCOLOR for that cell.</dd>
</dl> <h2>NOTES ON GLOBS</h2>
<p>Globbing was a convenient way to treat arbitrary collections of table cells as if they were a single HTML element. Methods are generally passed blindly and sequentially to the elements they contain.</p>
<p>Most of the time, this is fairly intuitive, such as when you are setting the attributes of the cells.</p>
<p>Other times, it might be problematic, such as with <b>push_content()</b>. Do you push the same object to all of the cells? HTML::Element based classes only support one parent, so this breaks if you try to push the same element into multiple parental hopefuls. In the specific case of <b>push_content()</b> on globs, the elements that eventually get pushed are clones of the originally provided content. It works, but it is not necessarily what you expect. An incestuous HTML element tree is probably not what you want anyway.</p>
<p>See <b>HTML::ElementGlob</b>(3) for more details on how globs work.</p> <h2>REQUIRES</h2>
<p>HTML::ElementSuper, HTML::ElementGlob</p> <h2>AUTHOR</h2>
<p>Matthew P. Sisk, &lt;<i>sisk@mojotoad.com</i>&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to William R. Ward for some conceptual nudging.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1998-2010 Matthew P. Sisk. All rights reserved. All wrongs revenged. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>A useful page of HTML::ElementTable examples can be found at http://www.mojotoad.com/sisk/projects/HTML-Element-Extended/examples.html.</p>
<p><b>HTML::ElementSuper</b>(3), <b>HTML::ElementGlob</b>(3), <b>HTML::Element</b>(3), <b>HTML::TableExtract</b>(3), <b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p>
