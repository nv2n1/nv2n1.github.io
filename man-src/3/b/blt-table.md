---
title: "blt::table(3)"
name: "blt-table"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-table/"
description: "table – Arranges widgets in a table"
---

<p>table – Arranges widgets in a table</p> <h2>SYNOPSIS</h2>
<p>table container ?widget index option value?...</p><p>table arrange container</p><p>table cget container ?item? option</p><p>table configure container ?item?... ?option value?...</p><p>table extents container item</p><p>table forget widget ?widget?...</p><p>table info container item</p><p>table locate container x y</p><p>table containers ?switch? ?arg?</p><p>table save container</p><p>table search container ?switch arg?...</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>table</b> command arranges widgets in a table. The alignment of widgets is detemined by their row and column positions and the number of rows or columns that they span.</p> <h2>INTRODUCTION</h2>
<p>Probably the most painstaking aspect of building a graphical application is getting the placement and size of the widgets just right. It usually takes many iterations to align widgets and adjust their spacing. That's because managing the geometry of widgets is simply not a packing problem, but also graphical design problem. Attributes such as alignment, symmetry, and balance are more important than minimizing the amount of space used for packing.</p>
<p>The <b>table</b> geometry manager arranges widgets in a table. It's easy to align widgets (horizontally and vertically) or to create empty space to balance the arrangement of the widgets. Widgets (called <i>slaves</i> in the Tk parlance) are arranged inside a containing widget (called the <i>master</i>). Widgets are positioned at row,column locations and may span any number of rows or columns. More than one widget can occupy a single location.</p>
<p>The placement of widget windows determines both the size and arrangement of the table. The table queries the requested size of each widget. The <i>requested size</i> of a widget is the natural size of the widget (before the widget is shrunk or expanded). The height of each row and the width of each column is the largest widget spanning that row or column. The size of the table is in turn the sum of the row and column sizes. This is the table's <i>normal size</i>.</p>
<p>The total number of rows and columns in a table is determined from the indices specified. The table grows dynamically as windows are added at larger indices.</p> <h2>EXAMPLE</h2>
<p>The table geometry manager is created by invoking the <b>table</b> command.</p> <pre>
# Create a table in the root window
table .</pre> <p>The window <b>.</b> is now the <i>container</i> of the table. Widgets are packed into the table and displayed within the confines of the container.</p>
<p>You add widgets to the table by row and column location. Row and column indices start from zero.</p> <pre>
label .title -text &quot;This is a title&quot;
# Add a label to the table
table . .title 0,0 </pre> <p>The label <b>.title</b> is added to the table. We can add more widgets in the same way.</p> <pre>
button .ok -text &quot;Ok&quot;
button .cancel -text &quot;Cancel&quot;
# Add two buttons
table . .ok 1,0
table . .cancel 1,1</pre> <p>Two buttons <b>.ok</b> and <b>.cancel</b> are now packed into the second row of the table. They each occupy one cell of the table. By default, widgets span only a single row and column.</p>
<p>The first column contains two widgets, <b>.title</b> and <b>.ok</b>. By default, the widest of the two widgets will define the width of the column. However, we want <b>.title</b> to be centered horizontally along the top of the table. We can make <b>.title</b> span two columns using the <b>configure</b> operation.</p> <pre>
# Make the label span both columns
table configure . .title -cspan 2</pre> <p>The label <b>.title</b> will now be centered along the top row of the table.</p>
<p>In the above example, we've create and arranged the layout for the table invoking the <b>table</b> command several times. Alternately, we could have used a single <b>table</b> command.</p> <pre>
label .title -text &quot;This is a title&quot;
button .ok -text &quot;Ok&quot;
button .cancel -text &quot;Cancel&quot;
# Create and pack the table
table . \
    .title  0,0 -cspan 2 \
    .ok     1,0 \
    .cancel 1,1</pre> <p>The table will override the requested width and height of the container so that the window fits the table exactly. This also means that any change to the size of table will be propagated up through the Tk window hierarchy. This feature can be turned off using the <b>configure</b> operation again.</p> <pre>
table configure . -propagate no</pre> <p>You can also set the width of height of the table to a specific value. This supersedes the calculated table size.</p> <pre>
# Make the container 4 inches wide, 3 inches high
table configure . -reqwidth 4i -reqheight 3i</pre> <p>If a widget is smaller than the cell(s) it occupies, the widget will float within the extra space. By default, the widget will be centered within the space, but you can anchor the widget to any side of cell using the <b>-anchor</b> configuration option.</p> <pre>
table configure . .ok -anchor w</pre> <p>The <b>-fill</b> option expands the widget to fill the extra space either vertically or horizontally (or both).</p> <pre>
# Make the title label fill the entire top row
table configure . .title -cspan 2 -fill x 
# Each button will be as height of the 2nd row.
table configure . .ok .cancel -fill y</pre> <p>The width of <b>.title</b> will be the combined widths of both columns. Both <b>.ok</b> and <b>.cancel</b> will become as tall as the second row.</p>
<p>The <b>-padx</b> and <b>-pady</b> options control the amount of padding around the widget. Both options take a list of one or two values.</p> <pre>
# Pad the title by two pixels above and below.
table configure . .title -pady 2
# Pad each button 2 pixels on the left, and 4 on the right.
table configure . .ok .cancel -padx { 2 4 }</pre> <p>If the list has only one value, then both exterior sides (top and bottom or left and right) of the widget are padded by that amount. If the list has two elements, the first specifies padding for the top or left side and the second for the bottom or right side.</p>
<p>Like the container, you can also override the requested widths and heights of widgets using the <b>-reqwidth</b> and <b>-reqheight</b> options. This is especially useful with character-based widgets (such as buttons, labels, text, listbox, etc) that let you specify their size only in units of characters and lines, instead of pixels.</p> <pre>
# Make all buttons one inch wide
table configure . .ok .cancel -reqwidth 1i</pre> 
<p>Each row and column of the table can be configured, again using the <b>configure</b> operation. Rows are and columns are designated by <b>R</b><i>i</i> and <b>C</b><i>i</i> respectively, where <i>i</i> is the index of the row or column.</p>
<p>For example, you can set the size of a row or column.</p> <pre>
# Make the 1st column 2 inches wide
table configure . c0 -width 2.0i
# Make the 2nd row 1/2 inch high.
table configure . r1 -height 0.5i</pre> <p>The new size for the row or column overrides its calculated size. If no widgets span the row or column, its height or width is zero. So you can use the <b>-width</b> and <b>-height</b> options to create empty spaces in the table.</p> <pre>
# Create an empty row and column
table configure . r2 c2 -width 1i</pre> <p>The <b>-pady</b> option lets you add padding to the top and bottom sides of rows. The <b>-padx</b> option adds padding to the left and right sides of columns. Both options take a list of one or two values.</p> <pre>
# Pad above the title by two pixels 
table configure . r0 -pady { 2 0 }
# Pad each column 4 pixels on the left, and 2 on the right.
table configure . c* -padx { 2 4 }</pre> 
<p>Notice that you can configure all the rows and columns using either <b>R*</b> or <b>C*</b>.</p>
<p>When the container is resized, the rows and columns of the table are also resized. Only the rows or columns that contain widgets (a widget spans the row or column) grow or shrink. The <b>-resize</b> option indicates whether the row or column can be shrunk or stretched. If the value is <b>shrink</b>, the row or column can only be resized smaller. If <b>expand</b>, it can only be resized larger. If <b>none</b>, the row or column is frozen at its requested size.</p> <pre>
# Let the 1st column get smaller, but not bigger
table configure . c0 -resize shrink
# Let the 2nd column get bigger, not smaller
table configure . c1 -resize expand
# Don't resize the first row 
table configure . r0 -resize none</pre> <p>The following example packs a canvas, two scrollbars, and a title. The rows and columns containing the scrollbars are frozen at their requested size, so that even if the frame is resized, the scrollbars will remain the same width.</p> <pre>
table . \
    .title   0,0 -cspan 3 \
    .canvas  1,1 -fill both \
    .vscroll 1,2 -fill y \
    .hscroll 2,1 -fill x
# Don't let the scrollbars resize
table configure . c2 r2 -resize none
# Create an empty space to balance the scrollbar
table configure . c0 -width .vscroll</pre> <p>Note that the value of the <b>-width</b> option is the name of a widget window. This indicates that the width of the column should be the same as the requested width of <b>.vscroll</b>.</p>
<p>Finally, the <b>forget</b> operation removes widgets from the table.</p> <pre>
# Remove the windows from the table
table forget .quit .frame</pre> <p>It's not necessary to specify the container. The <b>table</b> command determines the container from the widget name.</p> <h2>OPERATIONS</h2>
<p>The following operations are available for the <b>table</b>:</p>
<dl> 
<dt><b>table </b><i>container</i> ?<i>widget index option value</i>?...</dt> 
<dd>Adds the widget <i>widget</i> to the table at <i>index</i>. <i>Index</i> is a row,column position in the table. It must be in the form <i>row</i>,<i>column</i> where <i>row</i> and <i>column</i> are the respective row and column numbers, starting from zero (0,0 is the upper leftmost position). <i>Row</i> and <i>column</i> may also be numeric expressions that are recursively evaluated. If a table doesn't exist for <i>container</i>, one is created. <i>Widget</i> is the path name of the window, that must already exist, to be arranged inside of <i>container</i>. <i>Option</i> and <i>value</i> are described in the <small><b>WIDGET OPTIONS</b></small> section.</dd> 
<dt><b>table arrange</b> <i>container</i></dt> 
<dd>Forces the table to compute its layout immediately. Normally, the table geometry manager will wait until the next idle point, before calculating the size of its rows and columns. This is useful for collecting the <i>normal</i> sizes of rows and columns, that are based upon the requested widget sizes.</dd> 
<dt><b>table cget</b> <i>container </i>?<i>item</i>?<i> option</i></dt> 
<dd>Returns the current value of the configuration option specific to <i>item</i> given by <i>option</i>. <i>Item</i> is either a row or column index, or the path name of a widget. <i>Item</i> can be in any form describe in the <b>configure</b> operation below. If no <i>item</i> argument is provided, then the configuration option is for the table itself. <i>Option</i> may be any one of the options described in the appropiate section for <i>item</i>.</dd> 
<dt><b>table configure</b> <i>container item</i>... ?<i>option value</i>?...</dt> 
<dd>Queries or modifies the configuration options specific to <i>item</i>. If no <i>option</i> is specified, this command returns a list describing all of the available options for <i>item</i> If the argument <i>item</i> is omitted, then the specified configuration options are for the table itself. Otherwise <i>item</i> must be either a row or column specification, or the path name of a widget. The following <i>item</i> types are available.</dd>
</dl> <dl> 
<dt><b>C</b><i>i</i></dt> 
<dd>Specifies the column of <i>container</i> to be configured. <i>Item</i> must be in the form <b>C</b><i>n</i>, where <i>i</i> is the index of the column. See the <small><b>COLUMN OPTIONS</b></small> section.</dd> 
<dt><b>R</b><i>i</i></dt> 
<dd>Specifies the row of <i>container</i> to be configured. <i>Item</i> must be in the form <b>R</b><i>i</i>, where <i>i</i> is the index of the row. See the <small><b>ROW OPTIONS</b></small> section.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies a widget of <i>container</i> to be queried. <i>Widget</i> is the path name of a widget packed in <i>container</i>. See the <small><b>WIDGET OPTIONS</b></small> section.</dd> 
<dt>No argument</dt> 
<dd>Specifies that the table itself is to be queried. See the <small><b>TABLE OPTIONS</b></small> section for a description of the option-value pairs for the table.</dd>
</dl> <p>The <i>option</i><i> and </i><i>value</i> pairs are specific to <i>item</i>. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns the empty string.</p> <dl> 
<dt><b>table extents </b><i>container</i> <i>index</i></dt> 
<dd>Queries the location and dimensions of row and columns in the table. <i>Index</i> can be either a row or column index or a table index. Returns a list of the x,y coordinates (upperleft corner) and dimensions (width and height) of the cell, row, or column.</dd> 
<dt><b>table forget </b><i>widget</i> ?<i>widget</i>?...</dt> 
<dd>Requests that <i>widget</i> no longer have its geometry managed. <i>Widget</i> is the pathname of the window currently managed by some table. The window will be unmapped so that it no longer appears on the screen. If <i>widget</i> is not currently managed by any table, an error message is returned, otherwise the empty string.</dd> 
<dt><b>table info </b><i>container</i> <i>item</i></dt> 
<dd>Returns a list of the current configuration options for <i>item</i>. The list returned is exactly in the form that might be specified to the <b>table</b> command. It can be used to save and reset table configurations. <i>Item</i> must be one of the following.</dd>
</dl> <dl> 
<dt><b>C</b><i>i</i></dt> 
<dd>Specifies the column of <i>container</i> to be queried. <i>Item</i> must be in the form <b>C</b><i>n</i>, where <i>n</i> is the index of the column.</dd> 
<dt><b>R</b><i>i</i></dt> 
<dd>Specifies the row of <i>container</i> to be queried. <i>Item</i> must be in the form <b>R</b><i>i</i>, where <i>i</i> is the index of the row.</dd> 
<dt><i>widget</i></dt> 
<dd>Specifies a widget of <i>container</i> to be queried. <i>Widget</i> is the path name of a widget packed in <i>container</i>.</dd> 
<dt>No argument</dt> 
<dd>Specifies that the table itself is to be queried.</dd>
</dl> <dl> 
<dt><b>table locate </b><i>container</i> <i>x y</i></dt> 
<dd>Returns the table index (row,column) of the cell containing the given screen coordinates. The <i>x</i> and <i>y</i> arguments represent the x and y coordinates of the sample point to be tested.</dd> 
<dt><b>table containers </b>?<i>switch arg</i>?</dt> 
<dd>Returns a list of all container windows matching a given criteria (using <i>switch</i> and <i>arg</i>). If no <i>switch</i> and <i>arg</i> arguments are given, the names of all container windows (only those using the <b>table</b> command) are returned. The following are valid switches:</dd>
</dl> <dl> 
<dt><b>-pattern</b> <i>pattern</i></dt> 
<dd>Returns a list of pathnames of all container windows matching <i>pattern</i>.</dd> 
<dt><b>-slave</b> <i>window</i></dt> 
<dd>Returns the name of the container window of table managing <i>window</i>. <i>Window</i> must be the path name of widget. If <i>window</i> is not managed by any table, the empty string is returned.</dd>
</dl> <dl> 
<dt><b>table search </b><i>container</i> ?<i>switch arg</i>?...</dt> 
<dd>Returns the names of all the widgets in <i>container</i> matching the criteria given by <i>switch</i> and <i>arg</i>. <i>Container</i> is name of the container window associated with the table to be searched. The name of the widget is returned if any one <i>switch</i>-<i>arg</i> criteria matches. If no <i>switch</i>-<i>arg</i> arguments are given, the names of all widgets managed by <i>container</i> are returned. The following are switches are available:</dd>
</dl> <dl> 
<dt><b>-pattern</b> <i>pattern</i></dt> 
<dd>Returns the names of any names of the widgets matching <i>pattern</i>.</dd> 
<dt><b>-span</b> <i>index</i></dt> 
<dd>Returns the names of widgets that span <i>index</i>. A widget does not need to start at <i>index</i> to be included. <i>Index</i> must be in the form <i>row</i>,<i>column</i>, where <i>row</i> and <i>column</i> are valid row and column numbers.</dd> 
<dt><b>-start</b> <i>index</i></dt> 
<dd>Returns the names of widgets that start at <i>index</i>. <i>Index</i> must be in the form <i>row</i>,<i>column</i>, where <i>row</i> and <i>column</i> are valid row and column numbers.</dd>
</dl> <h2>TABLE OPTIONS</h2>
<p>To configure the table itself, you omit the <i>item</i> argument when invoking the <b>configure</b> operation.</p> <pre>
<b>table configure</b> <i>container</i> ?<i>option value</i>?...</pre> <p>The following options are available for the table:</p> <dl> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets how much padding to add to the left and right exteriors of the table. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the left side of the table is padded by the first value and the right side by the second value. If <i>pad</i> has just one value, both the left and right sides are padded evenly by the value. The default is <b>0</b>.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets how much padding to add to the top and bottom exteriors of the table. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the area above the table is padded by the first value and the area below by the second value. If <i>pad</i> is just one number, both the top and bottom areas are padded by the value. The default is <b>0</b>.</dd> 
<dt><b>-propagate </b><i>boolean</i></dt> 
<dd>Indicates if the table should override the requested width and height of the <i>container</i> window. If <i>boolean</i> is false, <i>container</i> will not be resized. <i>Container</i> will be its requested size. The default is <b>1</b>.</dd>
</dl> <h2>WIDGET OPTIONS</h2>
<p>widgets are configured by specifying the name of the widget when invoking the <b>configure</b> operation.</p> <pre><b>table configure</b> <i>container </i><i>widget</i> ?<i>option value</i>?...</pre> <p><i>Widget</i> must be the path name of a window already packed in the table associated with <i>container</i>. The following options are available for widgets:</p> <dl> 
<dt><b>-anchor </b><i>anchor</i></dt> 
<dd>Anchors <i>widget</i> to a particular edge of the cell(s) it resides. This option has effect only if the space of the spans surrounding <i>widget</i> is larger than <i>widget</i>. <i>Anchor</i> specifies how <i>widget</i> will be positioned in the space. For example, if <i>anchor</i> is <b>center</b> then the window is centered in the rows and columns it spans; if <i>anchor</i> is <b>w</b> then the window will be aligned with the leftmost edge of the span. The default is <b>center</b>.</dd> 
<dt><b>-columnspan </b><i>number</i></dt> 
<dd>Sets the number of columns <i>widget</i> will span. The default is <b>1</b>.</dd> 
<dt><b>-columncontrol </b><i>control</i></dt> 
<dd>Specifies how the width of <i>widget</i> should control the width of the columns it spans. <i>Control</i> is either <b>normal</b>, <b>none</b>, or <b>full</b>. The default is <b>normal</b>.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>The width of <i>widget</i> is not considered.</dd> 
<dt><b>full</b></dt> 
<dd>Only the width of <i>widget</i> will be considered when computing the widths of the columns.</dd> 
<dt><b>normal</b></dt> 
<dd>Indicates that the widest widget spanning the column will determine the width of the span.</dd>
</dl> <dl> 
<dt><b>-fill </b><i>fill</i></dt> 
<dd>Specifies if <i>widget</i> should be stretched to fill any free space in the span surrounding <i>widget</i>. <i>Fill</i> is either <b>none</b>, <b>x</b>, <b>y</b>, <b>both</b>. The default is <b>none</b>.</dd>
</dl> <dl> 
<dt><b>x</b></dt> 
<dd>The widget can grow horizontally.</dd> 
<dt><b>y</b></dt> 
<dd>The widget can grow vertically.</dd> 
<dt><b>both</b></dt> 
<dd>The widget can grow both vertically and horizontally.</dd> 
<dt><b>none</b></dt> 
<dd>The widget does not grow along with the span.</dd>
</dl> <dl> 
<dt><b>-ipadx </b><i>pixels</i></dt> 
<dd>Sets how much horizontal padding to add internally on the left and right sides of <i>widget</i>. <i>Pixels</i> must be a valid screen distance like <b>2</b> or <b>0.3i</b>. The default is <b>0</b>.</dd> 
<dt><b>-ipady </b><i>pixels</i></dt> 
<dd>Sets how much vertical padding to add internally on the top and bottom of <i>widget</i>. <i>Pixels</i> must be a valid screen distance like <b>2</b> or <b>0.3i</b>. The default is <b>0</b>.</dd> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets how much padding to add to the left and right exteriors of <i>widget</i>. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the left side of <i>widget</i> is padded by the first value and the right side by the second value. If <i>pad</i> has just one value, both the left and right sides are padded evenly by the value. The default is <b>0</b>.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets how much padding to add to the top and bottom exteriors of <i>widget</i>. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the area above <i>widget</i> is padded by the first value and the area below by the second value. If <i>pad</i> is just one number, both the top and bottom areas are padded by the value. The default is <b>0</b>.</dd> 
<dt><b>-reqheight </b><i>height</i></dt> 
<dd>Specifies the limits of the requested height for <i>widget</i>. <i>Height</i> is a list of bounding values. See the <small><b>BOUNDING SIZES</b></small> section for a description of this list. By default, the height of <i>widget</i> is its requested height with its internal padding (see the <b>-ipady</b> option). The bounds specified by <i>height</i> either override the height completely, or bound the height between two sizes. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-reqwidth </b><i>width</i></dt> 
<dd>Specifies the limits of the requested width for <i>widget</i>. <i>Width</i> is a list of bounding values. See the <small><b>BOUNDING SIZES</b></small> section for a description of this list. By default, the width of <i>widget</i> is its requested width with its internal padding (set the <b>-ipadx</b> option). The bounds specified by <i>width</i> either override the width completely, or bound the height between two sizes. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-rowspan </b><i>number</i></dt> 
<dd>Sets the number of rows <i>widget</i> will span. The default is <b>1</b>.</dd> 
<dt><b>-rowcontrol </b><i>control</i></dt> 
<dd>Specifies how the height of <i>widget</i> should control the height of the rows it spans. <i>Control</i> is either <b>normal</b>, <b>none</b>, or <b>full</b>. The default is <b>normal</b>.</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>The height of <i>widget</i> is not considered.</dd> 
<dt><b>full</b></dt> 
<dd>Only the height of <i>widget</i> will be considered when computing the heights of the rows.</dd> 
<dt><b>normal</b></dt> 
<dd>Indicates that the tallest widget spanning the row will determine the height of the span.</dd>
</dl> <h2>COLUMN OPTIONS</h2>
<p>To configure a column in the table, specify the column index as <b>C</b><i>i</i>, where <i>i</i> is the index of the column to be configured.</p> <pre><b>table configure</b> <i>container </i><b>C</b><i>i</i> ?<i>option value</i>?...</pre> <p>If the index is specified as <b>C*</b>, then all columns of the table will be configured. The following options are available for table columns.</p> <dl> 
<dt><b>-padx </b><i>pad</i></dt> 
<dd>Sets the padding to the left and right of the column. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the left side of the column is padded by the first value and the right side by the second value. If <i>pad</i> has just one value, both the left and right sides are padded evenly by the value. The default is <b>0</b>.</dd> 
<dt><b>-resize </b><i>mode</i></dt> 
<dd>Indicates that the column can expand or shrink from its requested width when the table is resized. <i>Mode</i> must be one of the following: <b>none</b>, <b>expand</b>, <b>shrink</b>, or <b>both</b>. If <i>mode</i> is <b>expand</b> the width of the column is expanded if there is extra space in the container window. If <i>mode</i> is <b>shrink</b> its width may be reduced beyond its requested width if there is not enough space in the container. The default is <b>none</b>.</dd> 
<dt><b>-width </b><i>width</i></dt> 
<dd>Specifies the limits within that the width of the column may expand or shrink. <i>Width</i> is a list of bounding values. See the section <small><b>BOUNDING SIZES</b></small> for a description of this list. By default there are no constraints.</dd>
</dl> <h2>ROW OPTIONS</h2>
<p>To configure a row in the table, specify the row index as <b>R</b><i>i</i>, where <i>i</i> is the index of the row to be configured.</p> <pre><b>table configure</b> <i>container </i><b>R</b><i>i</i> ?<i>option value</i>?...</pre> <p>If the index is specified as <b>R*</b>, then all rows of the table will be configured. The following options are available for table rows.</p> <dl> 
<dt><b>-height </b><i>height</i></dt> 
<dd>Specifies the limits of the height that the row may expand or shrink to. <i>Height</i> is a list of bounding values. See the section <small><b>BOUNDING SIZES</b></small> for a description of this list. By default there are no constraints.</dd> 
<dt><b>-pady </b><i>pad</i></dt> 
<dd>Sets the padding above and below the row. <i>Pad</i> can be a list of one or two numbers. If <i>pad</i> has two elements, the area above the row is padded by the first value and the area below by the second value. If <i>pad</i> is just one number, both the top and bottom areas are padded by the value. The default is <b>0</b>.</dd> 
<dt><b>-resize </b><i>mode</i></dt> 
<dd>Indicates that the row can expand or shrink from its requested height when the table is resized. <i>Mode</i> must be one of the following: <b>none</b>, <b>expand</b>, <b>shrink</b>, or <b>both</b>. If <i>mode</i> is <b>expand</b> the height of the row is expanded if there is extra space in the container. If <i>mode</i> is <b>shrink</b> its height may be reduced beyond its requested height if there is not enough space in the container. The default is <b>none</b>.</dd>
</dl> <h2>BOUNDING SIZES</h2>
<p>Sometimes it's more useful to limit resizes to an acceptable range, than to fix the size to a particular value or disallow resizing altogether. Similar to the way the <b>wm</b> command lets you specify a <b>minsize</b> and <b>maxsize</b> for a toplevel window, you can bound the sizes the container, a widget, row, or column may take. The <b>-width</b>, <b>-height</b>, <b>-reqwidth</b>, and <b>-reqheight</b> options, take a list of one, two, or three values. We can take a previous example and instead preventing resizing, bound the size of the scrollbars between two values.</p> <pre>
table . \
    .title   0,0 -cspan 3 \
    .canvas  1,1 -fill both \
    .vscroll 1,2 -fill y \
    .hscroll 2,1 -fill x
# Bound the scrollbars between 1/8 and 1/2 inch
table configure . c2 -width { 0.125 0.5 }
table configure . r2 -height { 0.125 0.5 }
table configure . vscroll .hscroll -fill both</pre> <p>The scrollbars will get no smaller than 1/8 of an inch, or bigger than 1/2 inch. The initial size will be their requested size, so long as it is within the specified bounds.</p>
<p>How the elements of the list are interpreted is dependent upon the number of elements in the list.</p> <dl> 
<dt>{<i></i>}</dt> 
<dd>Empty list. No bounds are set. The default sizing is performed.</dd> 
<dt>{<i> x </i>}</dt> 
<dd>Fixes the size to <i>x</i>. The window or partition cannot grow or shrink.</dd> 
<dt>{<i> min max </i>}</dt> 
<dd>Sets up minimum and maximum limits for the size of the window or partition. The window or partition can be reduced less than <i>min</i>, nor can it be stretched beyond <i>max</i>.</dd> 
<dt>{<i> min max nom </i>}</dt> 
<dd>Specifies minimum and maximum size limits, but also specifies a nominal size <i>nom</i>. This overrides the calculated size of the window or partition.</dd>
</dl> <h2>MISCELLANEOUS</h2>
<p>Another feature is that you can put two widgets in the same cell of the table. This is useful when you want to add decorations around a widget.</p> <pre>
frame .frame -bd 1 -relief sunken
button .quit -text &quot;Quit&quot;
# Put both the frame and the button in the same cell.
table . \
    .quit  1,0 -padx 2 -pady 2 \
    .frame 1,0 -fill both</pre>  <h2>LIMITATIONS</h2>
<p>A long standing bug in Tk (circa 1993), there is no way to detect if a window is already a container of a different geometry manager. This is usually done by accident, such as the following where all three widgets are arranged in the same container &quot;.&quot;, but using different geometry managers.</p> <pre>
    table .f1
	...
    pack .f2
	...
    grid .f3</pre> <p>This leads to bizarre window resizing, as each geometry manager applies its own brand of layout policies. When the container is a top level window (such as &quot;.&quot;), your window manager may become locked as it responds to the never-ending stream of resize requests.</p> <h2>KEYWORDS</h2>
<p>frame, geometry manager, location, table, size</p>
