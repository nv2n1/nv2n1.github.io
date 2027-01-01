---
title: "Tk::TableMatrix(3)"
name: "tk-tablematrix"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tablematrix/"
description: "TableMatrix – Create and manipulate tables"
---

<p>TableMatrix – Create and manipulate tables</p> <h2>Synopsis</h2>
<pre><code>$table = $parent-&gt;TableMatrix(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-anchor -background -cursor</b> <br/> <b> -exportselection -font -foreground -highlightbackground -highlightcolor</b> <br/> <b> -highlightthickness -insertbackground -insertborderwidth -insertofftime</b> <br/> <b> -insertontime -insertwidth -invertselected -relief -takefocus</b> <br/> <b> -xscrollcommand -yscrollcommand</b></p> <h2>Widget-specific Options</h2>
<dl> 
<dt>Switch: <b>-autoclear</b></dt> 
 
<dt>Name: <b>autoClear</b></dt> 
 
<dt>Class: <b>AutoClear</b></dt> 
<dd>A boolean value which specifies whether the first keypress in a cell will delete whatever text was previously there. Defaults to 0.</dd> 
<dt>Switch: <b>-bordercursor</b></dt> 
 
<dt>Name: <b>borderCursor</b></dt> 
 
<dt>Class: <b>Cursor</b></dt> 
<dd>Specifies the name of the cursor to show when over borders, a visual indication that interactive resizing is allowed (it is thus affect by the value of -resizeborders). Defaults to <i>crosshair</i>.</dd> 
<dt>Switch: <b>-borderwidth or -bd</b></dt> 
 
<dt>Name: <b>borderWidth</b></dt> 
 
<dt>Class: <b>BorderWidth</b></dt> 
<dd>Specifies a non-negative pixel value or list of values indicating the width of the 3-D border to draw on interior table cells (if such a border is being drawn; the &lt;Brelief&gt; option typically determines this). If one value is specified, a rectangle of this width will be drawn. If two values are specified, then only the left and right edges of the cell will have borders. If four values are specified, then the values correspond to the {left right top bottom} edges. This can be overridden by the a tag's borderwidth option. It can also be affected by the defined <b>-drawmode</b> for the table. Each value in the list must have one of the forms acceptable to <b>Tk_GetPixels</b>.</dd> 
<dt>Switch: <b>-browsecommand or -browsecmd</b></dt> 
 
<dt>Name: <b>browseCommand</b></dt> 
 
<dt>Class: <b>BrowseCommand</b></dt> 
<dd>Specifies a command (callback) which will be evaluated anytime the active cell changes. The Previous Index and the Current index is passed to this command as arguments.</dd> 
<dt>Switch: <b>-cache</b></dt> 
 
<dt>Name: <b>cache</b></dt> 
 
<dt>Class: <b>Cache</b></dt> 
<dd>A boolean value that specifies whether an internal cache of the table contents should be kept. This greatly enhances speed performance when used with <b>-command</b> but uses extra memory. Can maintain state when both <b>-command</b> and <b>-variable</b> are empty. The cache is automatically flushed whenever the value of <b>-cache</b> or <b>-variable</b> changes, otherwise you have to explicitly call <b>clear</b> on it. Defaults to off.</dd> 
<dt>Switch: <b>-colorigin</b></dt> 
 
<dt>Name: <b>colOrigin</b></dt> 
 
<dt>Class: <b>Origin</b></dt> 
<dd>Specifies what column index to interpret as the leftmost column in the table. This value is used for user indices in the table. Defaults to 0.</dd> 
<dt>Switch: <b>-cols</b></dt> 
 
<dt>Name: <b>cols</b></dt> 
 
<dt>Class: <b>Cols</b></dt> 
<dd>Number of cols in the table. Defaults to 10.</dd> 
<dt>Switch: <b>-colseparator</b></dt> 
 
<dt>Name: <b>colSeparator</b></dt> 
 
<dt>Class: <b>Separator</b></dt> 
<dd>Specifies a separator character that will be interpreted as the column separator when cutting or pasting data in a table. By default, columns are separated as elements of a tcl list.</dd> 
<dt>Switch: <b>-colstretchmode</b></dt> 
 
<dt>Name: <b>colStretchMode</b></dt> 
 
<dt>Class: <b>StretchMode</b></dt> 
<dd>Specifies one of the following stretch modes for columns to fill extra allocated window space:</dd> 
<dt><b>none</b></dt> 
<dd>Columns will not stretch to fill the assigned window space. If the columns are too narrow, there will be a blank space at the right of the table. This is the default.</dd> 
<dt><b>unset</b></dt> 
<dd>Only columns that do not have a specific width set will be stretched.</dd> 
<dt><b>all</b></dt> 
<dd>All columns will be stretched by the same number of pixels to fill the window space allocated to the table. This mode can interfere with interactive border resizing which tries to force column width.</dd> 
<dt><b>last</b></dt> 
<dd>The last column will be stretched to fill the window space allocated to the table.</dd> 
<dt><b>fill</b></dt> 
<dd>(only valid for <b>-rowstretch</b> currently) <p>The table will get more or less columns according to the window space allocated to the table. This mode has numerous quirks and may disappear in the future.</p> </dd> 
<dt>Switch: <b>-coltagcommand</b></dt> 
 
<dt>Name: <b>colTagCommand</b></dt> 
 
<dt>Class: <b>TagCommand</b></dt> 
<dd>Provides the name of a procedure that will be evaluated by the widget to determine the tag to be used for a given column. When displaying a cell, the table widget will first check to see if a tag has been defined using the <b>tag col</b> widget method. If no tag is found, it will evaluate the named procedure passing the column number in question as the sole argument. The procedure is expected to return the name of a tag to use, or a null string. Errors occurring during the evaluation of the procedure, or the return of an invalid tag name are silently ignored. <p>The Current column number is passed as an argument to the col command.</p> </dd> 
<dt>Switch: <b>-colwidth</b></dt> 
 
<dt>Name: <b>colWidth</b></dt> 
 
<dt>Class: <b>ColWidth</b></dt> 
<dd>Default column width, interpreted as characters in the default font when the number is positive, or pixels if it is negative. Defaults to 10.</dd> 
<dt>Switch: <b>-command</b></dt> 
 
<dt>Name: <b>command</b></dt> 
 
<dt>Class: <b>Command</b></dt> 
<dd>Specified a command to use as a procedural interface to cell values. If <b>-usecommand</b> is true, this command will be used instead of any reference to the <b>-variable</b> array. When retrieving cell values, the return value of the command is used as the value for the cell. <p>Args passed to this callback: The Set Flag (=1 if setting, else retrieving), the current row, the current col, the cell value (if setting).</p> </dd> 
<dt>Switch: <b>-drawmode</b></dt> 
 
<dt>Name: <b>drawMode</b></dt> 
 
<dt>Class: <b>DrawMode</b></dt> 
<dd>Sets the table drawing mode to one of the following options:</dd> 
<dt><b>slow</b></dt> 
<dd>The table is drawn to an offscreen pixmap using the Tk bordering functions (double-buffering). This means there will be no flashing, but this mode is slow for larger tables.</dd> 
<dt><b>compatible</b></dt> 
<dd>The table is drawn directly to the screen using the Tk border functions. It is faster, but the screen may flash on update. This is the default.</dd> 
<dt><b>fast</b></dt> 
<dd>The table is drawn directly to the screen and the borders are done with fast X calls, so they are always one pixel wide only. As a side effect, it restricts <b>-borderwidth</b> to a range of 0 or 1. This mode provides best performance for large tables, but can flash on redraw and is not 100% Tk compatible on the border mode.</dd> 
<dt><b>single</b></dt> 
<dd>The table is drawn to the screen as in fast mode, but only single pixel lines are drawn (not square borders).</dd> 
<dt>Switch: <b>-flashmode</b></dt> 
 
<dt>Name: <b>flashMode</b></dt> 
 
<dt>Class: <b>FlashMode</b></dt> 
<dd>A boolean value which specifies whether cells should flash when their value changes. The table tag <b>flash</b> will be applied to these cells for the duration specified by <b>-flashtime</b>. Defaults to 0.</dd> 
<dt>Switch: <b>-flashtime</b></dt> 
 
<dt>Name: <b>flashTime</b></dt> 
 
<dt>Class: <b>FlashTime</b></dt> 
<dd>The amount of time, in 1/4 second increments, for which a cell should flash when its value has changed. <b>-flashmode</b> must be on. Defaults to 2.</dd> 
<dt>Switch: <b>-height</b></dt> 
 
<dt>Name: <b>height</b></dt> 
 
<dt>Class: <b>Height</b></dt> 
<dd>Specifies the desired height for the window, in rows. If zero or less, then the desired height for the window is made just large enough to hold all the rows in the table. The height can be further limited by <b>-maxheight</b> <b></b>.</dd> 
<dt>Switch: <b>-invertselected</b></dt> 
 
<dt>Name: <b>invertSelected</b></dt> 
 
<dt>Class: <b>InvertSelected</b></dt> 
<dd>Specifies whether the foreground and background of an item should simply have their values swapped instead of merging the <i>sel</i> tag options when the cell is selected. Defaults to 0 (merge <i>sel</i> tag).</dd> 
<dt>Switch: <b>-ipadx</b></dt> 
 
<dt>Name: <b>ipadX</b></dt> 
 
<dt>Class: <b>Pad</b></dt> 
<dd>A pixel value specifying the internal offset X padding for text in a cell. This value does not grow the size of the cell, it just causes the text to be drawn further from the cell border. It only affects one side (depending on anchor). Defaults to 0. See <b>-padx</b> for an alternate padding style.</dd> 
<dt>Switch: <b>-ipady</b></dt> 
 
<dt>Name: <b>ipadY</b></dt> 
 
<dt>Class: <b>Pad</b></dt> 
<dd>A pixel value specifying the internal offset Y padding for text in a cell. This value does not grow the size of the cell, it just causes the text to be drawn further from the cell border. It only affects one side (depending on anchor). Defaults to 0. See <b>-pady</b> for an alternate padding style.</dd> 
<dt>Switch: <b>-justify</b></dt> 
 
<dt>Name: <b>justify</b></dt> 
 
<dt>Class: <b>Justify</b></dt> 
<dd>How to justify multi-line text in a cell. It must be one of <b>left</b>, <b>right</b>, or <b>center</b>. Defaults to left.</dd> 
<dt>Switch: <b>-maxheight</b></dt> 
 
<dt>Name: <b>maxHeight</b></dt> 
 
<dt>Class: <b>MaxHeight</b></dt> 
<dd>The max height in pixels that the window will request. Defaults to 600.</dd> 
<dt>Switch: <b>-maxwidth</b></dt> 
 
<dt>Name: <b>maxWidth</b></dt> 
 
<dt>Class: <b>MaxWidth</b></dt> 
<dd>The max width in pixels that the window will request. Defaults to 800.</dd> 
<dt>Switch: <b>-multiline</b></dt> 
 
<dt>Name: <b>multiline</b></dt> 
 
<dt>Class: <b>Multiline</b></dt> 
<dd>Specifies the default setting for the multiline tag option. Defaults to 1.</dd> 
<dt>Switch: <b>-pady</b></dt> 
 
<dt>Name: <b>padX</b></dt> 
 
<dt>Class: <b>Pad</b></dt> 
<dd>A pixel value specifying the offset X padding for a cell. This value causes the default size of the cell to increase by two times the value (one for each side), unless a specific pixel size is chosen for the cell with the <b>width</b> command. This will force an empty area on the left and right of each cell edge. This padding affects all types of data in the cell. Defaults to 0. See <b>-ipadx</b> for an alternate padding style.</dd> 
<dt>Switch: <b>-pady</b></dt> 
 
<dt>Name: <b>padY</b></dt> 
 
<dt>Class: <b>Pad</b></dt> 
<dd>A pixel value specifying the offset Y padding for a cell. This value causes the default size of the cell to increase by two times the value (one for each side), unless a specific pixel size is chosen for the cell with the <b>height</b> command. This will force an empty area on the top and bottom of each cell edge. This padding affects all types of data in the cell. Defaults to 0. See <b>-ipadx</b> for an alternate padding style.</dd> 
<dt>Switch: <b>-resizeborders</b></dt> 
 
<dt>Name: <b>resizeBorders</b></dt> 
 
<dt>Class: <b>ResizeBorders</b></dt> 
<dd>Specifies what kind of interactive border resizing to allow, must be one of row, col, both (default) or none.</dd> 
<dt>Switch: <b>-rowheight</b></dt> 
 
<dt>Name: <b>rowHeight</b></dt> 
 
<dt>Class:</dt> 
<dd><b>RowHeight</b> Default row height, interpreted as lines in the default font when the number is positive, or pixels if it is negative. Defaults to 1.</dd> 
<dt>Switch: <b>-roworigin</b></dt> 
 
<dt>Name: <b>rowOrigin</b></dt> 
 
<dt>Class: <b>Origin</b></dt> 
<dd>Specifies what row index to interpret as the topmost row in the table. This value is used for user indices in the table. Defaults to 0.</dd> 
<dt>Switch: <b>-rows</b></dt> 
 
<dt>Name: <b>rows</b></dt> 
 
<dt>Class: <b>Rows</b></dt> 
<dd>Number of rows in the table. Defaults to 10.</dd> 
<dt>Switch: <b>-rowseparator</b></dt> 
 
<dt>Name: <b>rowSeparator</b></dt> 
 
<dt>Class: <b>Separator</b></dt> 
<dd>Specifies a separator character that will be interpreted as the row separator when cutting or pasting data in a table. By default, rows are separated as tcl lists.</dd> 
<dt>Switch: <b>-rowstretchmode</b></dt> 
 
<dt>Name: <b>rowStretchMode</b></dt> 
 
<dt>Class: <b>StretchMode</b></dt> 
<dd>Specifies the stretch modes for rows to fill extra allocated window space. See <b>-colstretchmode</b> for valid options.</dd> 
<dt>Switch: <b>-rowtagcommand</b></dt> 
 
<dt>Name: <b>rowTagCommand</b></dt> 
 
<dt>Class: <b>TagCommand</b></dt> 
<dd>Provides the name of a procedure that can evaluated by the widget to determine the tag to be used for a given row. The procedure must be defined by the user to accept a single argument (the row number), and return a tag name or null string. This operates in a similar manner as <b>-coltagcommand</b>, except that it applies to row tags. <p>The Current row number is passed as an argument to the row command.</p> </dd> 
<dt>Switch: <b>-selectioncommand or -selcmd</b></dt> 
 
<dt>Name: <b>selectionCommand</b></dt> 
 
<dt>Class: <b>SelectionCommand</b></dt> 
<dd>Specifies a command (callback) to evaluate when the selection is retrieved from a table via the selection mechanism (ie: evaluating &quot;<b>selection get</b>&quot;). The return value from this command will become the string passed on by the selection mechanism. The following arguments are passed to this callback: The number of rows in the selection, number of columns in the selection, the selection string, the number of cell in the selection.</dd> 
<dt>Switch: <b>-selectmode</b></dt> 
 
<dt>Name: <b>selectMode</b></dt> 
 
<dt>Class: <b>SelectMode</b></dt> 
<dd>Specifies one of several styles for manipulating the selection. The value of the option may be arbitrary, but the default bindings expect it to be either <b>single</b>, <b>browse</b>, <b>multiple</b>, or <b>extended</b>; the default value is <b>browse</b>. These styles are like those for the Tk listbox, except expanded for 2 dimensions.</dd> 
<dt>Switch: <b>-selecttitle</b></dt> 
 
<dt>Name: <b>selectTitles</b></dt> 
 
<dt>Class: <b>SelectTitles</b></dt> 
<dd>Specifies whether title cells should be allowed in the selection. Defaults to 0 (disallowed).</dd> 
<dt>Switch: <b>-selecttype</b></dt> 
 
<dt>Name: <b>selectType</b></dt> 
 
<dt>Class: <b>SelectType</b></dt> 
<dd>Specifies one of several types of selection for the table. The value of the option may be one of <b>row</b>, <b>col</b>, <b>cell</b>, or <b>both</b> (meaning <b>row &amp;&amp;</b> <b>col</b>); the default value is <b>cell</b>. These types define whether an entire row/col is affected when a cell's selection is changed (set or clear).</dd> 
<dt>Switch: <b>-sparsearray</b></dt> 
 
<dt>Name: <b>sparseArray</b></dt> 
 
<dt>Class: <b>SparseArray</b></dt> 
<dd>A boolean value that specifies whether an associated Tcl array should be kept as a sparse array (1, the default) or as a full array (0). If true, then cell values that are empty will be deleted from the array (taking less memory). If false, then all values in the array will be maintained.</dd> 
<dt>Switch: <b>-state</b></dt> 
 
<dt>Name: <b>state</b></dt> 
 
<dt>Class: <b>State</b></dt> 
<dd>Specifies one of two states for the entry: <b>normal</b> or <b>disabled</b>. If the table is disabled then the value may not be changed using widget commands and no insertion cursor will be displayed, even if the input focus is in the widget. Also, all insert or delete methods will be ignored. Defaults to <b>normal</b>.</dd> 
<dt>Switch: <b>-titlecols</b></dt> 
 
<dt>Name: <b>titleCols</b></dt> 
 
<dt>Class: <b>TitleCols</b></dt> 
<dd>Number of columns to use as a title area. Defaults to 0.</dd> 
<dt>Switch: <b>-titlerows</b></dt> 
 
<dt>Name: <b>titleRows</b></dt> 
 
<dt>Class: <b>TitleRows</b></dt> 
<dd>Number of rows to use as a title area. Defaults to 0.</dd> 
<dt>Switch: <b>-usecommand</b></dt> 
 
<dt>Name: <b>useCommand</b></dt> 
 
<dt>Class: <b>UseCommand</b></dt> 
<dd>A boolean value which specifies whether to use the <b>command</b> option. This value sets itself to zero if <b>command</b> is used and returns an error. Defaults to 1 (will use <b>command</b> if specified).</dd> 
<dt>Switch: <b>-validate</b></dt> 
 
<dt>Name: <b>validate</b></dt> 
 
<dt>Class: <b>Validate</b></dt> 
<dd>A boolean specifying whether validation should occur for the active buffer. Defaults to 0.</dd> 
<dt>Switch: <b>-validatecommand or -vcmd</b></dt> 
 
<dt>Name: <b>validateCommand</b></dt> 
 
<dt>Class: <b>ValidateCommand</b></dt> 
<dd>Specifies a command (callback) to execute when the active cell is edited. This command is expected to return a 1 or 0. If it returns 1, then it is assumed the new value is OK, otherwise the new value is rejected (the edition will not take place). Errors in this command are handled in the background. The following arguments are supplied to the callback: row, col, oldContents of cell, potential new contents of cell, Current Index in the cell.</dd> 
<dt>Switch: <b>-variable</b></dt> 
 
<dt>Name: <b>variable</b></dt> 
 
<dt>Class: <b>Variable</b></dt> 
<dd>Global Tcl array variable to attach to the table's C array. It will be created if it doesn't already exist or is a simple variable. Keys used by the table in the array are of the form <i>row</i>,<i>col</i> for cells and the special key <i>active</i> which contains the value of the active cell buffer. The Tcl array is managed as a sparse array (the table doesn't require all valid indices have values). No stored value for an index is equivalent to the empty string, and clearing a cell will remove that index from the Tcl array, unless the <b>-sparsearray</b> options is set to 0.</dd> 
<dt>Switch: <b>-width</b></dt> 
 
<dt>Name: <b>width</b></dt> 
 
<dt>Class: <b>Width</b></dt> 
<dd>Specifies the desired width for the window, in columns. If zero or less, then the desired width for the window is made just large enough to hold all the columns in the table. The width can be further limited by <b>-maxwidth</b>.</dd> 
<dt>Switch: <b>-wrap</b></dt> 
 
<dt>Name: <b>wrap</b></dt> 
 
<dt>Class: <b>Wrap</b></dt> 
<dd>Specifies the default wrap value for tags. Defaults to 0.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>TableMatrix</b> command creates a 2-dimensional grid of cells. The table can use a Tcl array variable or Tcl command for data storage and retrieval. The widget has an active cell, the contents of which can be edited (when the state is normal). The widget supports a default style for the cells and also multiple <i>tags</i>, which can be used to change the style of a row, column or cell (see TAGS for details). A cell <i>flash</i> can be set up so that changed cells will change color for a specified amount of time (&quot;blink&quot;). <br/> Cells can have embedded images or windows, as described in Tags and &quot;Embedded Windows&quot; respectively.</p>
<p>One or more cells may be selected as described below. <br/> If a table is exporting its selection (see <b>-exportselection</b> option), then it will observe the standard X11 protocols for handling the selection. <br/> See &quot;the Selection&quot; for details. It is not necessary for all the cells to be displayed in the table window at once; commands described below may be used to change the view in the window. Tables allow scrolling in both directions using the standard <b>-xscrollcommand</b> and <b>-yscrollcommand</b> options. <br/> They also support scanning, as described below.</p>
<p>In order to obtain good performance, the table widget supports multiple drawing modes, two of which are fully Tk compatible.</p> <h2>Indices</h2>
<p>Many of the widget commands for tables take one or more indices as arguments. An index specifies a particular cell of the table, in any of the following ways:</p>
<dl> 
<dt><i>number,number</i></dt> 
<dd>Specifies the cell as a numerical index of row,col which corresponds to the index of the associated Perl Hash, where <b>-roworigin,-colorigin</b> corresponds to the first cell in the table (0,0 by default). The values for row and column will be constrained to actual values in the table, which means a valid cell is always found.</dd> 
<dt><b>active</b></dt> 
<dd>Indicates the cell that has the location cursor. It is specified with the <b>activate</b> widget command.</dd> 
<dt><b>anchor</b></dt> 
<dd>Indicates the anchor point for the selection, which is set with the <b>selection anchor</b> widget command.</dd> 
<dt><b>bottomright</b></dt> 
<dd>Indicates the bottom-rightmost cell visible in the table.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the bottom right cell of the table.</dd> 
<dt><b>origin</b></dt> 
<dd>Indicates the top-leftmost editable cell of the table, not necessarily in the display. This takes into account the user specified origin and title area.</dd> 
<dt><b>topleft</b></dt> 
<dd>Indicates the top-leftmost editable cell visible in the table (this excludes title cells).</dd> 
<dt><b>@x</b><b>,y</b></dt> 
<dd>Indicates the cell that covers the point in the table window specified by <i>x</i> and <i>y</i> (in pixel coordinates). If no cell covers that point, then the closest cell to that point is used. In the widget command descriptions below, arguments named <i>index</i>, <i>first</i>, and <i>last</i> always contain text indices in one of the above forms.</dd>
</dl> <h2>Tags</h2>
<p>A tag is a textual string that is associated with zero or more rows, columns or cells in a table. Tags may contain arbitrary characters, but it is probably best to avoid using names which look like indices to reduce coding confusion. There may be any number of tags in a table, but each row, column or cell can only have one tag associated with it at a time. There are several permanent tags in each table that can be configured by the user and will determine the attributes for special cells:</p>
<dl> 
<dt><b>active</b></dt> 
<dd>This tag is given to the <i>active</i> cell</dd> 
<dt><b>flash</b></dt> 
<dd>If flash mode is on, this tag is given to any recently edited cells.</dd> 
<dt><b>sel</b></dt> 
<dd>This tag is given to any selected cells.</dd> 
<dt><b>title</b></dt> 
<dd>This tag is given to any cells in the title rows and columns. This tag has <b>-state</b> <i>disabled</i> by default.</dd>
</dl>
<p>Tags control the way cells are displayed on the screen. Where appropriate, the default for displaying cells is determined by the options for the table widget. However, display options may be associated with individual tags using the tagConfigure method. If a cell, row or column has been tagged, then the display options associated with the tag override the default display style. The following options are currently supported for tags:</p>
<dl> 
<dt><b>-anchor</b> <i>anchor</i></dt> 
<dd>Anchor for item in the cell space.</dd> 
<dt><b>-background</b> or <b>-bg</b> <i>color</i></dt> 
<dd>Background color of the cell.</dd> 
<dt><b>-borderwidth</b> or <b>-bd</b> <i>pixel</i></dt> 
<dd>Borderwidth of the cell, of the same format for the table, but may also be empty to inherit the default table borderwidth value (the default).</dd> 
<dt><b>-font</b> <i>fontName</i></dt> 
<dd>Font for text in the cell.</dd> 
<dt><b>-foreground</b> or <b>-fg</b> <i>color</i></dt> 
<dd>Foreground color of the cell.</dd> 
<dt><b>-justify</b> <i>justify</i></dt> 
<dd>How to justify multi-line text in a cell. It must be one of <b>left</b>, <b>right</b>, or <b>center</b>.</dd> 
<dt><b>-image</b> <i>imageName</i></dt> 
<dd>An image to display in the cell instead of text.</dd> 
<dt><b>-multiline</b> <i>boolean</i></dt> 
<dd>Whether to display text with newlines on multiple lines.</dd> 
<dt><b>-relief</b></dt> 
<dd>The relief for the cell. May be the empty string to cause this tag to not disturb the value.</dd> 
<dt><b>-showtext</b> <i>boolean</i></dt> 
<dd>Whether to show the text over an image.</dd> 
<dt><b>-state</b> <i>state</i></dt> 
<dd>The state of the cell, to allow for certain cells to be disabled. This prevents the cell from being edited by the <i>insert</i> <i></i> or <i>delete</i> methods, but a direct <i>set</i> will not be prevented.</dd> 
<dt><b>-wrap</b> <i>boolean</i></dt> 
<dd>Whether characters should wrap in a cell that is not wide enough.</dd>
</dl>
<p>A priority order is defined among tags based on creation order (first created tag has highest default priority), and this order is used in implementing some of the tag-related functions described below. When a cell is displayed, its properties are determined by the tags which are assigned to it. The priority of a tag can be modified by the <i>tagLower</i> and the <i>tagRaise</i> methods.</p>
<p>If a cell has several tags associated with it that define the same display options (eg - a <b>title</b> cell with specific <b>row</b> and <b>cell</b> tags), then the options of the highest priority tag are used. If a particular display option hasn't been specified for a particular tag, or if it is specified as an empty string, then that option will not be used; the next-highest-priority tag's option will be used instead. If no tag specifies a particular display option, then the default style for the widget will be used.</p>
<p>Images are used for display purposes only. Editing in that cell will still be enabled and any querying of the cell will show the text value of the cell, regardless of the value of <b>-showtext</b>.</p>
<p>Note: There can be only one tag for a given tag type. ( Tag types = <b>flash</b>, <b>active</b>, <b>sel</b>, <b>title</b>, <b>celltag</b> <b>rowtag</b>, <b>coltag</b>.) For example, you can't apply two cell tags to a single cell (or two row tags to a single row, etc) and expect the tag's properties to be merged. The last tag-type applied will be the one that is used.</p> <h2>Embedded Windows</h2>
<p>There may be any number of embedded windows in a table widget (one per cell), and any widget may be used as an embedded window (subject to the usual rules for geometry management, which require the table window to be the parent of the embedded window or a descendant of its parent). The embedded window's position on the screen will be updated as the table is modified or scrolled, and it will be mapped and unmapped as it moves into and out of the visible area of the table widget. Each embedded window occupies one cell's worth of space in the table widget, and it is referred to by the index of the cell in the table. Windows associated with the table widget are destroyed when the table widget is destroyed.</p>
<p>Windows are used for display purposes only. A value still exists for that cell, but will not be shown unless the window is deleted in some way. If the window is destroyed or lost by the table widget to another geometry manager, then any data associated with it is lost (the cell it occupied will no longer appear in <b>window names</b>).</p>
<p>When an embedded window is added to a table widget with the window configure widget command, several configuration options may be associated with it. These options may be modified with later calls to the window configure widget command. The following options are currently supported:</p>
<dl> 
<dt><b>-create</b> <i>callback</i></dt> 
<dd>NOT CURRENTLY SUPPORTED. Specifies a Tcl script that may be evaluated to create the window for the annotation. <br/> If no -window option has been specified for this cell then this script will be evaluated when the cell is about to be displayed on the screen. <br/> Script must create a window for the cell and return the name of that window as its result. If the cell's window should ever be deleted, the script will be evaluated again the next time the cell is displayed.</dd> 
<dt><b>-background</b> or <b>-bg</b> <i>color</i></dt> 
<dd>Background color of the cell. If not specified, it uses the table's default background.</dd> 
<dt><b>-borderwidth</b> or <b>-bd</b> <i>pixelList</i></dt> 
<dd>Borderwidth of the cell, of the same format for the table, but may also be empty to inherit the default table borderwidth value (the default).</dd> 
<dt><b>-padx</b> <i>pixels</i></dt> 
<dd>As defined in the Tk options man page.</dd> 
<dt><b>-pady</b> <i>pixels</i></dt> 
<dd>As defined in the Tk options man page.</dd> 
<dt><b>-relief</b> <i>relief</i></dt> 
<dd>The relief to use for the cell in which the window lies. If not specified, it uses the table's default relief.</dd> 
<dt><b>-sticky</b> <i>sticky</i></dt> 
<dd>Stickiness of the window inside the cell, as defined by the <b>grid</b> command.</dd> 
<dt><b>-window</b> <i>$widget</i><i></i></dt> 
<dd>Specifies the a window to display in the annotation. It must exist before being specified here.</dd>
</dl> <h2>the Selection</h2>
<p>Table selections are available as type STRING. By default, the value of the selection will be the values of the selected cells in nested Tcl list form where each row is a list and each column is an element of a row list. You can change the way this value is interpreted by setting the <b>-rowseparator</b> and <b>-colseparator</b> options. <br/> For example, default Excel format would be to set <b>-rowseparator</b> to &quot;\n&quot; and <b>-colseparator</b> to &quot;\t&quot;. Changing these values affects both how the table sends out the selection and reads in pasted data, ensuring that the table should always be able to cut and paste to itself. It is possible to change how pastes are handled by editing the table library procedure <b>tk_tablePasteHandler</b> <b></b>. This might be necessary if <b>-selectioncommand</b> is set.</p> <h2>Row/Col Spanning</h2>
<p>Individual cells can span multiple rows and/or columns. This is done via the <b>spans</b> command (see below for exact arguments). Cells in the title area that span are not permitted to span beyond the title area, and will be constrained accordingly. If the title area shrinks during a configure, sanity checking will occur to ensure the above. You may set spans on regular cells that extend beyond the defined row/col area. These spans will not be constrained, so that when the defined row/col area expands, the span will expand with it.</p>
<p>When setting a span, checks are made as to whether the span would overlap an already spanning or hidden cell. This is an error and it not allowed. Spans can affect the overall speed of table drawing, although not significantly. If spans are not used, then there is no performance loss.</p>
<p>Cells <i>hidden</i> by spanning cells still have valid data. This will be seen during cut and paste operations that involve hidden cells, or through direct access by a command like <b>get</b> or <b>set</b>.</p>
<p>The drawing properties of spanning cells apply to only the visual area of the cell. For example, if a cell is center justified over 5 columns, then when viewing any portion of those columns, it will appear centered in the visible area. The non-visible column area will not be considered in the centering calculations.</p> <h2>Command Substitution</h2>
<p>The various option based commands that the table supports all support the familiar Tk %-substitution model (see Tk::bind for more details). The following %-sequences are recognized and substituted by the table widget:</p>
<dl> 
<dt><b>%c</b><b></b></dt> 
<dd>For <b>SelectionCommand</b>, it is the maximum number of columns in any row in the selection. Otherwise it is the column of the triggered cell.</dd> 
<dt><b>%C</b><b></b></dt> 
<dd>A convenience substitution for <i>%r</i><i></i>,<i></i><i>%c</i><i></i>.</dd> 
<dt><b>%i</b><b></b></dt> 
<dd>For <b>SelectionCommand</b>, it is the total number of cells in the selection. For <b>Command</b>, it is 0 for a read (get) and 1 for a write (set). Otherwise it is the current cursor position in the cell.</dd> 
<dt><b>%r</b><b></b></dt> 
<dd>For <b>SelectionCommand</b>, it is the number of rows in the selection. Otherwise it is the row of the triggered cell.</dd> 
<dt><b>%s</b><b></b></dt> 
<dd>For <b>ValidateCommand</b>, it is the current value of the cell being validated. For <b>SelectionCommand</b>, it is the default value of the selection. For <b>BrowseCommand</b> <b></b>, it is the index of the last active cell. For <b>Command</b>, it is empty for reads (get) and the current value of the cell for writes (set).</dd> 
<dt><b>%S</b><b></b></dt> 
<dd>For <b>ValidateCommand</b>, it is the potential new value of the cell being validated. For <b>BrowseCommand</b>, it is the index of the new active cell.</dd> 
<dt><b>%W</b><b></b></dt> 
<dd>The pathname to the window for which the command was generated.</dd>
</dl> <h2>Widget Methods</h2>
<p>The <b>$window</b><b>-</b>&gt;<b>TableMatrix</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for scale widgets:</p>
<dl> 
<dt><i>$table</i><i></i>-&gt;<b>activate</b>(<i>index</i>)</dt> 
<dd>Sets the active cell to the one indicated by <i>index</i>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>bbox</b>(<i>first</i>, ?<i>last</i>?)</dt> 
<dd>It returns the bounding box for the specified cell (range) as a 4-tuple of x, y, width and height in pixels. It clips the box to the visible portion, if any, otherwise an empty string is returned.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>border</b>(<i>option, args</i>)</dt> 
<dd>This command is a voodoo hack to implement border sizing for tables. This is normally called through bindings, with the following as valid options:</dd> 
<dt><i>$table</i><i></i>-&gt;<b>borderMark</b>(<i>x, y</i>, ?<i>row|col</i>?)</dt> 
<dd>Records <i>x</i> and <i>y</i> and the row and/or column border under that point in the table window, if any; used in conjunction with later <b>border dragto</b> commands. Typically this command is associated with a mouse button press in the widget. If <i>row</i> or <i>col</i> is not specified, it returns a tuple of both border indices (an empty item means no border). Otherwise, just the specified item is returned.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>borderDragto</b>(<i>x, y</i>)</dt> 
<dd>This command computes the difference between its <i>x</i> and <i>y</i> arguments and the <i>x</i> and <i>y</i> arguments to the last <b>border mark</b> command for the widget. It then adjusts the previously marked border by the difference. This command is typically associated with mouse motion events in the widget, to produce the effect of interactive border resizing.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>cget</b>(<i>option</i>)</dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>table</b> command.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>clear</b>(<i>option</i>, ?<i>first</i>?, ?<i>last</i>?)</dt> 
<dd>This command is a convenience routine to clear certain state information managed by the table. <i>first</i> and <i>last</i> represent valid table indices. If neither are specified, then the command operates on the whole table. The following options are recognized:</dd> 
<dt><i>$table</i><i></i>-&gt;<b>clearCache</b>(?<i>first</i>?, ?<i>last</i>?)</dt> 
<dd>Clears the specified section of the cache, if the table has been keeping one.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>clearSizes</b>(?<i>first</i>?, ?<i>last</i>?)</dt> 
<dd>Clears the specified row and column areas of specific height/width dimensions. When just one index is specified, for example <b>2,0</b>, that is interpreted as row 2 <b>and</b> column 0.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>clearTags</b>(?<i>first</i>?, ?<i>last</i>?)</dt> 
<dd>Clears the specified area of tags (all row, column and cell tags).</dd> 
<dt><i>$table</i><i></i>-&gt;<b>clearAll</b>(?<i>first</i>?, ?<i>last</i>?)</dt> 
<dd>Performs all of the above clear functions on the specified area.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>colWidth</b>(?<i>col</i>?, ?<i>value, col, value, ...</i>?)</dt> 
<dd>If no <i>col</i> is specified, returns a list describing all cols for which a width has been set. If <b>col</b> is specified with no value, it prints out the width of that col in characters (positive number) or pixels (negative number). If one or more <i>col-value</i> pairs are specified, then it sets each col to be that width in characters (positive number) or pixels (negative number). If <i>value</i> is <i>default</i>, then the col uses the default width, specified by <b>-colwidth</b>.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>configure</b>(?<i>option</i>?, ?<i>value, option, value, ...</i>?)</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>table</b> command.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>curselection</b>(?<i>value</i>?)</dt> 
<dd>With no arguments, it returns the sorted indices of the currently selected cells. Otherwise it sets all the selected cells to the given value. The set has no effect if there is no associated Tcl array or the state is disabled.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>curvalue</b>(?<i>value</i>?)</dt> 
<dd>If no value is given, the value of the cell being edited (indexed by <b>active</b>) is returned, else it is set to the given value.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>delete</b>(<i>option, arg</i>, ?<i>arg</i>?)</dt> 
<dd>This command is used to delete various things in a table. It has several forms, depending on the <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>deleteActive</b>(<i>index</i>, ?<i>index</i>?)</dt> 
<dd>Deletes text from the active cell. If only one index is given, it deletes the character after that index, otherwise it deletes from the first index to the second. <i>index</i> can be a number, <b>insert</b> or <b>end</b>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>deleteCols</b>(?<i>switches</i>?, <i>index</i>, ?<i>count</i>?)</dt> 
<dd>Deletes <i>count</i> cols starting at (and including) col <i>index</i>. The <i>index</i> will be constrained to the limits of the tables. If <i>count</i> is negative, it deletes cols to the left. Otherwise it deletes cols to the right. <i>count</i> defaults to 1 (meaning just the column specified). The selection will be cleared. At the moment, spans are not adjusted with this action. Optional switches are:</dd>
</dl> <dl> 
<dt><b>-holddimensions</b></dt> 
<dd>Causes the table cols to be unaffected by the deletion (empty cols may appear). <br/> By default the dimensions are adjusted by <b>count</b>.</dd> 
<dt><b>-holdtags</b></dt> 
<dd>Causes the tags specified by the <i>tag</i> method to not move along with the data. Also prevents specific widths set by the <i>width</i> method from being adjusted. <br/> By default, these tags are properly adjusted.</dd> 
<dt><b>-holdwindows</b></dt> 
<dd>Causes the embedded windows created with the <i>window</i> method to not move along with the data. By default, these windows are properly adjusted.</dd> 
<dt><b>-keeptitles</b></dt> 
<dd>Prevents title area cells from being changed. Otherwise they are treated just like regular cells and will move as specified.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>deleteRows</b>(?<i>switches</i>?, <i>index</i>, ?<i>count</i>?)</dt> 
<dd>Deletes <b>count</b> rows starting at (and including) row <b>index</b>. If <b>count</b> is negative, it deletes rows going up. Otherwise it deletes rows going down. The selection will be cleared. The switches are the same as those for column deletion.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>get</b>(<i>first</i>, ?<i>last</i>?)</dt> 
<dd>Returns the value of the cells specified by the table indices <i>first</i> and (optionally) <i>last</i> in a list.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>hidden</b>(?<i>index</i>?, ?<i>index, ...</i>?)</dt> 
<dd>When called without args, it returns all the <i>hidden</i> cells (those cells covered by a spanning cell). If one index is specified, it returns the spanning cell covering that index, if any. If multiple indices are specified, it returns 1 if all indices are hidden cells, 0 otherwise.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>icursor</b>(?<i>arg</i>?)</dt> 
<dd>With no arguments, prints out the location of the insertion cursor in the active cell. With one argument, sets the cursor to that point in the string. 0 is before the first character, you can also use <b>insert</b> or <b>end</b> for the current insertion point or the end of the text. If there is no active cell, or the cell or table is disabled, this will return -1.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>index</b>(<i>index</i>, ?<i>row|col</i>?)</dt> 
<dd>Returns the integer cell coordinate that corresponds to <i>index</i> in the form row,col. If <b>row</b> <b></b> or <b>col</b> is specified, then only the row or column index is returned.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>insert</b>(<i>option, arg, arg</i>)</dt> 
<dd>This command is used to into various things into a table. It has several forms, depending on the <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>insertActive</b>(<i>index, value</i>)</dt> 
<dd>The <i>value</i> is a text string which is inserted at the <i>index</i> position of the active cell. The cursor is then positioned after the new text. <i>index</i> can be a number, <b>insert</b> or <b>end</b>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>insertCols</b>(?<i>switches</i>?, <i>index</i>, ?<i>count</i>?)</dt> 
<dd>Inserts <b>count</b> cols starting at col <b>index</b>. If <b>count</b> is negative, it inserts before the specified col. Otherwise it inserts after the specified col. The selection will be cleared. The switches are the same as those for column deletion.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>insertRows</b>(?<i>switches</i>?, <i>index</i>, ?<i>count</i>?)</dt> 
<dd>Inserts <b>count</b> rows starting at row <b>index</b>. If <b>count</b> is negative, it inserts before the specified row. Otherwise it inserts after the specified row. The selection will be cleared. The switches are the same as those for column deletion.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>reread</b>()</dt> 
<dd>Rereads the old contents of the cell back into the editing buffer. Useful for a key binding when &lt;Escape&gt; is pressed to abort the edit (a default binding).</dd> 
<dt><i>$table</i><i></i>-&gt;<b>rowHeight</b>(?<i>row</i>?, ?<i>value, row, value, ...</i>?)</dt> 
<dd>If no <i>row</i> is specified, returns a list describing all rows for which a height has been set. If <b>row</b> is specified with no value, it prints out the height of that row in characters (positive number) or pixels (negative number). If one or more <i>row-value</i> pairs are specified, then it sets each row to be that height in lines (positive number) or pixels (negative number). If <i>value</i> is <i>default</i>, then the row uses the default height, specified by <b>-rowheight</b>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>scan</b>(<i>option, args</i>)</dt> 
<dd>This command is used to implement scanning on tables. It has two forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>scanMark</b>(<i>x, y</i>)</dt> 
<dd>Records <i>x</i> and <i>y</i> and the current view in the table window; <br/> used in conjunction with later <b>scan dragto</b> commands. Typically this command is associated with a mouse button press in the widget. It returns an empty string.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>scanDragto</b>(<i>x, y</i>.)</dt> 
<dd>This command computes the difference between its <i>x</i> and <i>y</i> arguments and the <i>x</i> and <i>y</i> arguments to the last <b>scan mark</b> command for the widget. It then adjusts the view by 5 times the difference in coordinates. This command is typically associated with mouse motion events in the widget, to produce the effect of dragging the list at high speed through the window. The return value is an empty string.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>see</b>(<i>index</i>)</dt> 
<dd>Adjust the view in the table so that the cell given by <i>index</i> is positioned as the cell one off from top left (excluding title rows and columns) if the cell is not currently visible on the screen. The actual cell may be different to keep the screen full.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>selection</b>(<i>option, arg</i>)</dt> 
<dd>This command is used to adjust the selection within a table. <br/> It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>selectionAnchor</b>(<i>index</i>)</dt> 
<dd>Sets the selection anchor to the cell given by <i>index</i>. The selection anchor is the end of the selection that is fixed while dragging out a selection with the mouse. The index <b>anchor</b> may be used to refer to the anchor cell.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>selectionClear</b>(<i>first</i>?<i>last</i>?)</dt> 
<dd>If any of the cells between <i>first</i> and <i>last</i> (inclusive) are selected, they are deselected. <br/> The selection state is not changed for cells outside this range. <i>first</i> may be specified as <b>all</b> to remove the selection from all cells.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>selectionIncludes</b>(<i>index</i>)</dt> 
<dd>Returns 1 if the cell indicated by <i>index</i> is currently selected, 0 if it isn't.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>selectionSet</b>(<i>first</i>, ?<i>last</i>?)</dt> 
<dd>Selects all of the cells in the range between <i>first</i> and <i>last</i>, inclusive, without affecting the selection state of cells outside that range.</dd>
</dl> <p>perltk note this needs to be perlized</p>
<dl> 
<dt><i>$table</i><i></i>-&gt;<b>set</b>(?<i>row|col</i>?, <i>index</i>, ?<i>value</i>?, ?<i>index, value, ...</i>?)</dt> 
<dd>Sets the specified index to the associated value. Table validation will not be triggered via this method. If <b>row</b> or <b>col</b> precedes the list of index/value pairs, then the value is assumed to be a Tcl list whose values will be split and set into the subsequent columns (if <b>row</b> is specified) or rows (for <b>col</b>). For example, <b> set row 2,3 {2,3 2,4 2,5}</b> will set 3 cells, from 2,3 to 2,5. The setting of cells is silently bounded by the known table dimensions.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>spans</b>(?<i>index</i>?, ?<i>rows,cols, index, rows,cols, ...</i>?)</dt> 
<dd>This command is used to manipulate row/col spans. When called with no arguments, all known spans are returned as a list of tuples of the form {index span}. When called with only the <i>index</i>, the span for that <i>index</i> only is returned, if any. Otherwise an even number of <i>index rows,cols</i> pairs are used to set spans. A span starts at the <i>index</i> and continues for the specified number of rows and cols. Negative spans are not supported. A span of 0,0 unsets any span on that cell. See EXAMPLES for more info.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tag</b>(option, ?<i>arg, arg, ...</i>?)</dt> 
<dd>This command is used to manipulate tags. The exact behavior of the command depends on the <i>option</i> argument that follows the <b>tag</b> argument. <i>cget</i>, <i>cell</i>, and <i>row|col</i> complain about unknown tag names. The following forms of the command are currently supported:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>tagCell</b>(<i>tagName, ?index, ...?</i>)</dt> 
<dd>With no arguments, prints out the list of cells that use the <i>tag</i>. Otherwise it sets the specified cells to use the named tag, replacing any tag that may have been set using this method before. If <i>tagName</i> is '', the cells are reset to the default <i>tag</i>. Tags added during -*tagcommand evaluation do not register here. If <i>tagName</i> does not exist, it will be created with the default options.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagCget</b>(<i>tagName, option</i>)</dt> 
<dd>This command returns the current value of the option named <i>option</i> associated with the tag given by <i>tagName</i>. <i>Option</i> may have any of the values accepted by the <b>tag configure</b> widget command.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagCol</b>(<i>tagName, ?col, ...?</i>)</dt> 
<dd>With no arguments, prints out the list of cols that use the <i>tag</i>. Otherwise it sets the specified columns to use the named tag, replacing any tag that may have been set using this method before. If &lt;tagName&gt; is '', the cols are reset to the default <i>tag</i>. Tags added during -coltagcommand evaluation do not register here. If <i>tagName</i> does not exist, it will be created with the default options.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagConfigure</b>(<i>tagName</i>, ?<i>option</i>?, ?<i>value</i>?, ?<i>option, value, ...</i>?)</dt> 
<dd>This command is similar to the <b>configure</b> widget command except that it modifies options associated with the tag given by <i>tagName</i> instead of modifying options for the overall table widget. If no <i>option</i> is specified, the command returns a list describing all of the available options for <i>tagName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s) in <i>tagName</i>; in this case the command returns an empty string. See TAGS above for details on the options available for tags.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagDelete</b>(<i>tagName</i>)</dt> 
<dd>Deletes a tag. No error if the tag does not exist.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagExists</b>(<i>tagName</i>)</dt> 
<dd>Returns 1 if the named tag exists, 0 otherwise.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagIncludes</b>(<i>tagName, index</i>)</dt> 
<dd>Returns 1 if the specified index has the named tag, 0 otherwise.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagLower</b>(<i>tagName, ?belowThis?</i>)</dt> 
<dd>Lower the priority of the named tag. If <i>belowThis</i> is not specified, then the tag's priority is lowered to the bottom, otherwise it is lowered to one below <i>belowThis</i>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagNames</b>(?<i>pattern</i>?)</dt> 
<dd>If no pattern is specified, shows the names of all defined tags. Otherwise the <i>pattern</i> is used as a glob pattern to show only tags matching that pattern. Tag names are returned in priority order (highest priority tag first).</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagRaise</b>(<i>tagName, ?aboveThis?</i>)</dt> 
<dd>Raise the priority of the named tag. If <i>aboveThis</i> is not specified, then the tag's priority is raised to the top, otherwise it is raised to one above <i>aboveThis</i>.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>tagRow</b>(<i>tagName, ?row, ...?</i>)</dt> 
<dd>With no arguments, prints out the list of rows that use the <i>tag</i>. Otherwise it sets the specified columns to use the named tag, replacing any tag that may have been set using this method before. If <i>tagName</i> is '', the rows are reset to use the default tag. Tags added during -rowtagcommand evaluation do not register here. If <i>tagName</i> does not exist, it will be created with the default options.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>validate</b>(<i>index</i>)</dt> 
<dd>Explicitly validates the specified index based on the current <b>-validatecommand</b> and returns 0 or 1 based on whether the cell was validated.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>window</b>(option, ?<i>arg, arg, ...</i>?)</dt> 
<dd>This command is used to manipulate embedded windows. The exact behavior of the command depends on the <i>option</i> argument that follows the <b>window</b> argument. The following forms of the command are currently supported:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>windowCget</b>(<i>index, option</i>)</dt> 
<dd>This command returns the current value of the option named <i>option</i> associated with the window given by <i>index</i>. <i>Option</i> may have any of the values accepted by the <b>window configure</b> widget command.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>windowConfigure</b>(<i>index</i>, ?<i>option</i>?, ?<i>value</i>?, ?<i>option, value, ...</i>?)</dt> 
<dd>This command is similar to the <b>configure</b> widget command except that it modifies options associated with the embedded window given by <i>index</i> instead of modifying options for the overall table widget. If no <i>option</i> is specified, the command returns a list describing all of the available options for <i>index</i> <i></i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s) in <i>index</i>; in this case the command returns an empty string. See EMBEDDED WINDOWS above for details on the options available for windows.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>windowDelete</b>(<i>index</i>, ?<i>index, ...</i>?)</dt> 
<dd>Deletes an embedded window from the table. The associated window will also be deleted.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>windowMove</b>(<i>indexFrom, indexTo</i>)</dt> 
<dd>Moves an embedded window from one cell to another. If a window already exists in the target cell, it will be deleted.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>windowNames</b>(?<i>pattern</i>?)</dt> 
<dd>If no pattern is specified, shows the cells of all embedded windows. Otherwise the <i>pattern</i> is used as a glob pattern to show only cells matching that pattern.</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>xview</b>(<i>args</i>)</dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd> 
<dt><i>$table</i><i></i>-&gt;<b>xview</b>()</dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the table's text is off-screen to the left, the middle 40% is visible in the window, and 40% of the text is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>xview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the column given by <i>index</i> is displayed at the left edge of the window.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>xviewMoveto</b>(<i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the table text is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>xviewScroll</b>(<i>number, what</i>)</dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> cells on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then cells farther to the left become visible; if it is positive then cells farther to the right become visible.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>yview</b>(<i>?args</i>?)</dt> 
<dd>This command is used to query and change the vertical position of the text in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>$table</i><i></i>-&gt;<b>yview</b>()</dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the table element at the top of the window, relative to the table as a whole (0.5 means it is halfway through the table, for example). The second element gives the position of the table element just after the last one in the window, relative to the table as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>yview</b>(<i>index</i>)</dt> 
<dd>Adjusts the view in the window so that the row given by <i>index</i> is displayed at the top of the window.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>yviewMoveto</b>(<i>fraction</i>)</dt> 
<dd>Adjusts the view in the window so that the element given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first element in the table, 0.33 indicates the element one-third the way through the table, and so on.</dd> 
<dt><i>$table</i><i></i>-&gt;<b>yviewscroll</b>(<i>number, what</i>)</dt> 
<dd>This command adjusts the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> cells; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier elements become visible; if it is positive then later elements become visible.</dd>
</dl>  <h2>Default Bindings</h2>
<p>The initialization creates class bindings that give the following default behaviour:</p>
<dl> 
<dt>[1]</dt> 
<dd>Clicking Button-1 in a cell activates that cell. Clicking into an already active cell moves the insertion cursor to the character nearest the mouse.</dd> 
<dt>[2]</dt> 
<dd>Moving the mouse while Button-1 is pressed will stroke out a selection area. Exiting while Button-1 is pressed causing scanning to occur on the table along with selection.</dd> 
<dt>[3]</dt> 
<dd>Moving the mouse while Button-2 is pressed causes scanning to occur without any selection.</dd> 
<dt>[4]</dt> 
<dd>Home moves the table to have the origin in view.</dd> 
<dt>[5]</dt> 
<dd>End moves the table to have the <b>end</b> cell in view.</dd> 
<dt>[6]</dt> 
<dd>Control-Home moves the table to the origin and activates that cell.</dd> 
<dt>[7]</dt> 
<dd>Control-End moves the table to the end and activates that cell.</dd> 
<dt>[8]</dt> 
<dd>Shift-Control-Home extends the selection to the origin.</dd> 
<dt>[9]</dt> 
<dd>Shift-Control-End extends the selection to the end.</dd> 
<dt>[10]</dt> 
<dd>The left, right, up and down arrows move the active cell.</dd> 
<dt>[11]</dt> 
<dd>Shift-&lt;arrow&gt; extends the selection in that direction.</dd> 
<dt>[12]</dt> 
<dd>Control-leftarrow and Control-rightarrow move the insertion cursor within the cell.</dd> 
<dt>[13]</dt> 
<dd>Control-slash selects all the cells.</dd> 
<dt>[14]</dt> 
<dd>Control-backslash clears selection from all the cells.</dd> 
<dt>[15]</dt> 
<dd>Backspace deletes the character before the insertion cursor in the active cell.</dd> 
<dt>[16]</dt> 
<dd>Delete deletes the character after the insertion cursor in the active cell.</dd> 
<dt>[17]</dt> 
<dd>Escape rereads the value of the active cell from the specified data source, discarding any edits that have may been performed on the cell.</dd> 
<dt>[18]</dt> 
<dd>Control-a moves the insertion cursor to the beginning of the active cell.</dd> 
<dt>[19]</dt> 
<dd>Control-e moves the insertion cursor to the end of the active cell.</dd> 
<dt>[20]</dt> 
<dd>Control-minus and Control-equals decrease and increase the width of the column with the active cell in it.</dd> 
<dt>[21]</dt> 
<dd>Moving the mouse while Button-3 (the right button on Windows) is pressed while you are over a border will cause interactive resizing of that row and/or column to occur, based on the value of <b>-resizeborders</b>. Some bindings may have slightly different behavior dependent on the <b>-selectionmode</b> of the widget. If the widget is disabled using the <b>-state</b> option, then its view can still be adjusted and cells can still be selected, but no insertion cursor will be displayed and no cell modifications will take place. The behavior of tables can be changed by defining new bindings for individual widgets or by redefining the class bindings. The default bindings are either compiled in the TableMatrix.pm file</dd>
</dl> <h2>Performance Issues</h2>
<p>The number of rows and columns or a table widget should not significantly affect the speed of redraw. Recalculation and redraw of table parameters and cells is restricted as much as possible. The display cell with the insert cursor is redrawn each time the cursor blinks, which causes a steady stream of graphics traffic. Set the <b>-insertofftime</b> option to 0 avoid this. The use of a <b>-command</b> with the table without a cache can cause significant slow-down, as the command is called once for each request of a cell value.</p> <h2>Examples</h2>
<p>Set the topleft title area to be one spanning cell. This overestimates both row and column span by one, but the command does all the constraining for us. <b>$table</b><b> span [$table cget -roworigin],[$table cget -colorigin] [$table</b> <b>cget -titlerows],[$table cget -titlecols]</b> Force a table window refresh (useful for the slight chance that a bug in the table is not causing proper refresh): <b></b><b>$table</b><b> configure -padx [$table cget -padx]</b></p> <h2>Keywords</h2>
<p>table, widget, extension</p>
