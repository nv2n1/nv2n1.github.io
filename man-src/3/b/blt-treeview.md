---
title: "blt::treeview(3)"
name: "blt-treeview"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-treeview/"
description: "treeview – Create and manipulate hierarchical table widgets"
---

<p>treeview – Create and manipulate hierarchical table widgets</p>
 <h2>SYNOPSIS</h2>
<pre><code>treeview pathName ?options?</code></pre><h2>DESCRIPTION</h2>
<p>The <b>treeview</b> widget displays a <b>tree</b> of data with styles, tags, and data sharing (via <i>tree data objects</i>).</p> <h2>INTRODUCTION</h2>
<p>The <b>treeview</b> widget manages a collection of entries where each entry contains a <b>tree</b> node plus added style and attribute information.</p>
<p>Entries are usually inserted into a treeview with a label-list to specify the unique hierarchical position relative to <b>root</b> (or the <b>-at</b> node); The tail of this label-list is unique within its hierarchical level. If no label is given, the generated node-id is used as the label. Labels provide a convenient way to index entries using the <b>-&gt;</b> notation. eg.</p>
 <pre>
 treeview .t
 .t insert end
 .t insert end X
 .t insert end A {A a} {A b} B C
 .t insert end a b c {c i} {c ii}   -at root-&gt;B
 set id [.t index root-&gt;B-&gt;c-&gt;i]
 puts [.t get $id];        # outputs i
 puts [.t get -full $id];  # outputs {B c i}
 pack .t</pre>  <h2>COLUMN DATA</h2>
<p>Column data can be stored within an entry using the <b>-data</b> option or <b>entry</b> sub-commands, eg.</p>
 <pre>
 treeview .t
 .t column insert end X Y Z
 .t insert end A -data {X 1 Y 2}
 .t insert end B -data {X 3 Y 4 Z 5}
 .t entry conf root-&gt;B -data {X 5 Y 4 Z 3}
 .t entry set  root-&gt;A Z 3
 .t entry incr root-&gt;B Y
 pack .t</pre> 
<p>Labels can be created with auto-generated sequence numbers using an empty string or a trailing <b>#auto</b>.</p>
 <pre>
 treeview .t
 .t column insert end X
 .t insert end {}       -data {X 0};   # Label is &quot;1&quot;
 .t insert end #auto    -data {X 1};   # Label is &quot;2&quot;
 .t insert end Foo#auto -data {X 2};   # Label is &quot;Foo1&quot;
 pack .t</pre>  <h2>TREE DATA OBJECT</h2>
<p>Node data in treeview is actually stored in a tree data object, which separates data storage from widget appearance. The <b>-tree</b> option can be used to explictly set a tree (externally created with the <b>tree</b> command) thus giving access to trees more extensive data manipulation facilities, eg.</p>
 <pre>
 set t [tree create]
 $t insert root -label A
 $t insert root-&gt;A -label B -data {X 1}
 treeview .t -tree $t
 .t column insert end X
 pack .t</pre> 
<p>A tree can also be attached to a treeview, eg.</p>
 <pre>
 set t [tree create]
 $t attach [.t cget -tree]
 set dump [$t dump root]
 tree destroy $t</pre> 
<p>Note that when inserting data via the <b>tree</b> sub-commands, unique label checking is not performed.</p> <h2>SYNTAX</h2> <pre><b>treeview </b><i>pathName </i>?<i>option value</i>?...</pre> <p>The <b>treeview</b> command creates a new window <i>pathName</i> and makes it into a <b>treeview</b> widget. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist. Additional options may be specified on the command line or in the option database to configure aspects of the widget such as its colors and font. See the <b>configure</b> operation below for the exact details about what <i>option</i> and <i>value</i> pairs are valid.</p>
<p>If successful, <b>treeview</b> returns the path name of the widget. It also creates a new Tcl command by the same name. You can use this command to invoke various operations that query or modify the widget. The operations available are described in the <small><b>TREEVIEW OPERATIONS</b></small> section.</p>
<p>Treeview displays nodes as row entries in the widget. Each entry has a text label and icon. When a node has children, its entry is drawn with a small button to the left of the label. Clicking the mouse over this button opens or closes the node. When a node is <i>open</i>, its children are exposed. When it is <i>closed</i>, the children and their descedants are hidden. The button is normally a <b>+</b> or <b>-</b> symbol (ala Windows Explorer), but can be replaced with a pair of Tk images (open and closed images).</p>
<p>If the node has data associated with it, they can be displayed in columns running vertically on either side the tree. You can control the color, font, etc of each entry. Any entry label or data field can be edited in-place.</p>
 <h2>IDS AND TAGS</h2>
<p>Nodes can be inserted into a tree using the <b>treeview</b> widget</p>
 <pre>
  blt::treeview .t
  set node [.t insert end &quot;one&quot;]</pre> 
<p>or <b>tree</b> command.</p>
 <pre>
 set tree [blt::tree create]
 set node [$tree insert root -label &quot;one&quot;]
 blt::treeview .t -tree $tree</pre> 
<p>In both cases, a number identifying the node is returned (the value of <b>$node</b>). This serial number or <i>id</i> uniquely identifies the node. Please note that you can't infer a location or position of a node from its id. The only exception is that the root node is always id <b>0</b>. Since nodes may have the same labels or be moved within the tree, ids provide an convenient way to identify nodes. If a tree is shared, the ids will be the same regardless if you are using by the <b>treeview</b> widget or the <b>tree</b> command. Ids are recycled only when all nodes are deleted.</p>
<p>A node may also have any number of <i>tags</i> associated with it. A tag is just a string of characters, and it may take any form except that of an integer. For example, &quot;<b>x123</b>&quot; is valid, but &quot;<b>123</b>&quot; isn't. The same tag may be associated with many different nodes. This is typically done to associate a group of nodes. Many operations in the <b>treeview</b> widget take either node ids or tag names as arguments. Using a tag means apply the operation to all nodes with that tag.</p>
<p>Commands that take a <i>tagnode</i> will also accept a list of zero or more integer node numbers (node-list). A node-list consist of space separated integers, without leading spaces. Node lists can simplify the use of iterating commands and are used widely in the <b>tree</b> command.</p>
<p>There are four built-in or psuedo tags:</p> <dl> 
<dt><b>all</b></dt> 
<dd>Applies to every node in the tree.</dd> 
<dt><b>nonroot</b></dt> 
<dd>Applies to every node in the tree except the root node.</dd> 
<dt><b>rootchildren</b></dt> 
<dd>Applies to every node in the tree whose parent is the root node.</dd> 
<dt><b>root</b></dt> 
<dd>Managed automatically by the tree object, <b>root</b> specifies the node that is currently set as the root node for the tree.</dd>
</dl> <p>Tags are shared between clients. This means for example that tags created by the <b>tree</b> command are available in the <b>treeview</b> widget.</p> <h2>SPECIAL NODE IDS</h2>
<p>There are several special non-numeric ids. Special ids differ from tags in that they are always translated to a single numeric node. They also take precedence over tags. For example, you can't use a tag name that is a special id. These ids are specific to the <b>treeview</b> widget.</p>
<dl> 
<dt><b>active</b></dt> 
<dd>The node where the mouse pointer is currently located. When a node is active, it is drawn using its active icon (see the <b>-activeicon</b> option). The <b>active</b> id is changed automatically by moving the mouse pointer over another node or by using the <b>entry activate</b> operation. Note that there can be only one active node at a time.</dd> 
<dt><b>anchor</b></dt> 
<dd>The node representing the fixed end of the current selection. The anchor is set by the <b>selection anchor</b> operation.</dd> 
<dt><b>bottom</b></dt> 
<dd>The last viewable node.</dd> 
<dt><b>current</b></dt> 
<dd>The node where the mouse pointer is currently located. But unlike <b>active</b>, this id changes while the selection is dragged. It is used to determine the current node during button drags.</dd> 
<dt><b>down</b></dt> 
<dd>The next open node from the current focus. The <b>down</b> of the last open node is the same.</dd> 
<dt><b>end</b></dt> 
<dd>The last node at depth 1 in tree.</dd> 
<dt><b>focus</b></dt> 
<dd>The node that currently has focus. When a node has focus, it receives key events. To indicate focus, the node is drawn with a dotted line around its label. You can change the focus using the <b>focus</b> operation.</dd> 
<dt><b>last</b></dt> 
<dd>Same as <b>tail</b>.</dd> 
<dt><b>mark</b></dt> 
<dd>The node representing the non-fixed end of the current selection. The mark is set by the <b>selection mark</b> operation.</dd> 
<dt><b>next</b></dt> 
<dd>The next open node from the current focus. But unlike <b>down</b>, when the focus is on last open node, <b>next</b> wraps around to the root node.</dd> 
<dt><b>nextsibling</b></dt> 
<dd>The next sibling from the node with the current focus. If the node is already the last sibling then it is the <b>nextsibling</b>.</dd> 
<dt><b>parent</b></dt> 
<dd>The parent of the node with the current focus. The <b>parent</b> of the root is also the root.</dd> 
<dt><b>prev</b></dt> 
<dd>The last open node from the current focus. But unlike <b>up</b>, when the focus is at root, <b>last</b> wraps around to the last open node in the tree.</dd> 
<dt><b>prevsibling</b></dt> 
<dd>The previous sibling from the node with the current focus. If the node is already the first sibling then it is the <b>prevsibling</b>.</dd> 
<dt><b>root</b></dt> 
<dd>The root node. You can also use id <b>0</b> to indicate the root.</dd> 
<dt><b>tail</b></dt> 
<dd>The last node in the tree, viewable or not.</dd> 
<dt><b>top</b></dt> 
<dd>The first node.</dd> 
<dt><b>up</b></dt> 
<dd>The last open node (in depth-first order) from the current focus. The <b>up</b> of the root node (i.e. the root has focus) is also the root.</dd> 
<dt><b>view.top</b></dt> 
<dd>First node that's current visible in the widget.</dd> 
<dt><b>view.bottom</b></dt> 
<dd>Last node that's current visible in the widget.</dd> 
<dt><b>@</b><i>x</i><b>,</b><i>y</i></dt> 
<dd>Indicates the node that covers the point in the treeview window specified by <i>x</i> and <i>y</i> (in pixel coordinates). If no part of the entryd covers that point, then the closest node to that point is used.</dd> 
<dt><b></b><i>ID</i><b>-&gt;</b><i>LABEL</i>-&gt;<i>LABEL</i>...</dt> 
<dd>Lookup via node labels, eg. <i>0-&gt;Main-&gt;Users</i>. Quotes can be used around labels that use reserved words or contain spaces, eg. <i>0-&gt;&quot;Main&quot;-&gt;'User Groups'</i>. See the <b>tree</b> man page for more details.</dd>
</dl>
<p>A node may be specified as an id or tag. If the specifier is an integer then it is assumed to refer to the single node with that id. If the specifier is not an integer, it's checked to see if it's a special id (such as focus). Otherwise, it's assumed to be tag. Some operations only operate on a single node at a time; if a tag refers to more than one node, then an error is generated.</p> <h2>DATA FIELDS</h2>
<p>Nodes in treeview can manage <i>data fields</i> associated with columns. Data is displayed in columns running on either side of the displayed tree. Any node that doesn't have a specific field will show as blank. Columns can (interactively) be resized, hidden, and, moved.</p>
<p>Nodes can contain disjoint data fields (they aren't required to set all fields). And data manipulated via the <b>tree</b> command does not require an associated treeview column at all.</p> <h2>ARRAY REFERENCES</h2>
<p>Like <b>tree</b>, <b>treeview</b> supports accessing data sub-fields with an <i>array notation</i>, eg.</p>
 <pre>
 treeview .t
 .t col insert end A
 .t insert end a -data {A &quot;x 1 y 2 z 3&quot;}
 .t entry incr  root-&gt;a A(x)
 .t entry set   root-&gt;a A(w) 0
 .t entry unset root-&gt;a A(z)</pre> 
<p>Only the following treeview commmands support the <i>array notation</i>: <b>entry get</b>, <b>entry set</b>, <b>entry incr</b>, <b>entry unset</b>, and <b>find -column</b>. See <b>tree</b> for more complete support.</p> <h2>ENTRY BINDINGS</h2>
<p>You can bind Tcl commands to be invoked when events occur on nodes (much like Tk canvas items). You can bind a node using its id or its <i>bindtags</i>. Bindtags are simply names that associate a binding with one or more nodes. There is a built-in tag <b>all</b> that all node entries automatically have.</p> <h2>TREEVIEW OPERATIONS</h2>
<p>The <b>treeview</b> operations are the invoked by specifying the widget's pathname, the operation, and any arguments that pertain to that operation. The general form is:</p>
 <pre>
<i>pathName operation </i>?<i>arg arg ...</i>?</pre> 
<p><i>Operation</i> and the <i>arg</i>s determine the exact behavior of the command. The following operation are available for <b>treeview</b> widgets:</p>
<dl> 
<dt><i>pathName </i><b>bbox</b> ?<b>-screen</b>? <i>tagOrId...</i></dt> 
<dd>Returns a list of 4 numbers, representing a bounding box of around the specified entries. The entries is given by one or more <i>tagOrId</i> arguments. If the <b>-screen</b> flag is given, then the x-y coordinates of the bounding box are returned as screen coordinates, not virtual coordinates. Virtual coordinates start from <b>0</b> from the root node and include the title. If the <b>-world</b> flag is given, then the y coordinate the title height is added in. The returned list contains the following values.</dd>
</dl> <dl> 
<dt><i>x</i></dt> 
<dd>X-coordinate of the upper-left corner of the bounding box.</dd> 
<dt><i>y</i></dt> 
<dd>Y-coordinate of the upper-left corner of the bounding box.</dd> 
<dt><i>width</i></dt> 
<dd>Width of the bounding box.</dd> 
<dt><i>height</i></dt> 
<dd>Height of the bounding box.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>bind</b> <i>tagName</i> ?<i>sequence command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for a node with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on <b>treeview</b> entries, rather than widgets. The <i>tagName</i> can be an entry or tag, or predefined tags such as <b>all</b>, <b>Entry</b> or <b>Button</b>. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>button </b><i>operation</i> ?<i>args</i>?</dt> 
<dd>This command is used to control the button selectors within a <b>treeview</b> widget. It has several forms, depending on <i>operation</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>button activate</b> <i>tagOrId</i></dt> 
<dd>Designates the node given by <i>tagOrId</i> as active. When a node is active it's entry is drawn using its active icon (see the <b>-activeicon</b> option). Note that there can be only one active entry at a time. The special id <b>active</b> indicates the currently active node.</dd> 
<dt><i>pathName </i><b>button bind</b> <i>tagName</i> ?<i>sequence command</i>?</dt> 
<dd>Associates <i>command</i> with <i>tagName</i> such that whenever the event sequence given by <i>sequence</i> occurs for an button of a node entry with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on <b>treeview</b> buttons, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it. <p>If all arguments are specified then a new binding is created, replacing any existing binding for the same <i>sequence</i> and <i>tagName</i>. If the first character of <i>command</i> is <b>+</b> then <i>command</i> augments an existing binding rather than replacing it. If no <i>command</i> argument is provided then the command currently associated with <i>tagName</i> and <i>sequence</i> (it's an error occurs if there's no such binding) is returned. If both <i>command</i> and <i>sequence</i> are missing then a list of all the event sequences for which bindings have been defined for <i>tagName</i>.</p> </dd> 
<dt><i>pathName </i><b>button cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>button configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described in the section <small><b>BUTTON OPTIONS</b></small> below.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>close </b>?<b>-recurse</b>? ?<b>-trees</b>? <i>tagOrId...</i></dt> 
<dd>Closes the node specified by <i>tagOrId</i>. In addition, if a Tcl script was specified by the <b>-closecommand</b> option, it is invoked. If the node is already closed, this command has no effect. If the <b>-recurse</b> flag is present, each child node is recursively closed. The <b>-trees</b> flag is like <b>-recurse</b> but operates only on nodes with children, excluding the <i>root</i>.</dd> 
<dt><i>pathName </i><b>column </b><i>operation</i> ?<i>args</i>?</dt> 
<dd>The following operations are available for treeview columns.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>column activate</b> <i>column</i></dt> 
<dd>Sets the active column to <i>column</i>. <i>Column</i> is the name of a column in the widget. When a column is active, it's drawn using its <b>-activetitlebackground</b> and <b>-activetitleforeground</b> options. If <i>column</i> is the <b>&quot;&quot;</b>, then no column will be active. If no column argument is provided, then the name of the currently active column is returned.</dd> 
<dt><i>pathName </i><b>column bbox</b> ?<b>-visible</b>? <i>column entry</i></dt> 
<dd>Returns a list of 4 numbers, representing a bounding box of around the specified entries cell. Giving an entry of <b>-1</b> matches the title row. If <b>-visible</b> is given, the width is constrained to not extend past the widgets display.</dd> 
<dt><i>pathName </i><b>column bind</b> <i>column</i> ?<i>sequence command</i>?</dt> 
<dd>These deal with the title part of columns. Associates <i>command</i> with <i>column</i> such that whenever the event sequence given by <i>sequence</i> occurs for a column node entry with this tag, <i>command</i> will be invoked. The syntax is similar to the <b>bind</b> command except that it operates on <b>treeview</b> colunns, rather than widgets. See the <b>bind</b> manual entry for complete details on <i>sequence</i> and the substitutions performed on <i>command</i> before invoking it.</dd> 
<dt><i>pathName </i><b>column cget</b> <i>name</i> <i>option</i></dt> 
<dd>Returns the current value of the column configuration option given by <i>option</i> for <i>name</i>. <i>Name</i> is the name of column that corresponds to a data field. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>column configure</b> <i>name</i> ?<i>name</i> ...? ?<i>option</i>? ?<i>value option value </i> ...?</dt> 
<dd>Query or modify the configuration options of one or more columns <i>name</i>. <i>Name</i> is the name of the column corresponding to a data field. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described in the section <small><b>COLUMN OPTIONS</b></small> below.</dd> 
<dt><i>pathName </i><b>column current</b></dt> 
<dd>Get column currently under the mouse.</dd> 
<dt><i>pathName </i><b>column delete</b> <i>field</i> ?<i>field</i>...?</dt> 
<dd>Deletes one of more columns designated by <i>field</i>. Requests to delete the tree column are silently ignored. Note that this does not delete the data fields themselves.</dd> 
<dt><i>pathName </i><b>column index</b> <i>index</i></dt> 
<dd>Return the integer for index. May use &quot;end&quot; or &quot;end-N&quot;.</dd> 
<dt><i>pathName </i><b>column insert</b> <i>position</i> <i>field</i> ?<i>field</i> ...? ?<i>options</i>...?</dt> 
<dd>Inserts one (or more) columns designated by <i>field</i>. A column displays each entry node's data field using this name. If the node doesn't define the given field, the cell is left blank. <i>Position</i> indicates where in the list of columns to add the new column. It may be either a name, a number or <b>end</b>. If multiple column <i>fields</i> are given, only the first can start with a dash. If <i>field</i> is the empty string or <b>#auto</b>, a name is generated prefixed by the string <b>Col</b> and a unique integer. If <i>field</i> ends with <b>#auto</b>, the generated name uses it's prefix instead. The returned values is the created column names. Note that the tree column <i>#0</i> is predefined and can not be deleted.</dd> 
<dt><i>pathName </i><b>column invoke</b> <i>field</i></dt> 
<dd>Invokes the Tcl command associated with the column <i>field</i>, if there is one (using the column's <b>-command</b> option). The command is ignored if the column's <b>-state</b> option set to <b>disabled</b>.</dd> 
<dt><i>pathName </i><b>column isset ?</b><i>startOrTag</i>? ?<i>end</i>?</dt> 
<dd>Returns list of data columns for elements in range actually having data values set in them. One possible use for this might be hiding columns which are empty. With no arguments, checks only entries on the visible screen. With one argument, checks all entries matching a tag or id. With two arguments, checks all entries between start and end range.</dd> 
<dt><i>pathName </i><b>column istree </b><i>field</i></dt> 
<dd>Return 1 if column is the tree column.</dd> 
<dt><i>pathName </i><b>column move </b><i>name</i> <i>dest</i></dt> 
<dd>Moves the column <i>name</i> to the destination position. <i>Dest</i> is the offset, name of another column or a screen position in the form <b>@</b><i>x</i><b>,</b><i>y</i>.</dd> 
<dt><i>pathName </i><b>column names ?</b><i>-visible</i>? ?<i>PATTERN</i>?</dt> 
<dd>Returns a list of the names of all columns in the widget. The list is ordered as the columns are drawn from left-to-right. If -visible, then display only columns where -hide is 0. A pattern may be specified to limit results.</dd> 
<dt><i>pathName </i><b>column nearest</b> <i>x</i> ?<i>y</i>?</dt> 
<dd>Returns the name of the column closest to the given X-Y screen coordinate. If you provide a <i>y</i> argument (it's optional), a name is returned only when if the point is over a column's title.</dd> 
<dt><i>pathName </i><b>column offsets</b></dt> 
<dd>Returns the starting offsets for each column.</dd> 
<dt><i>pathName </i><b>column resize op ...</b></dt> 
<dd>Operations for resize where op is one of activate, anchor, mark or set.</dd> 
<dt><i>pathName </i><b>column see</b> ?<b>-anchor</b> <i>anchor</i>? <i>field</i></dt> 
<dd>Adjusts the view so that the column given by <i>field</i> is visible in the widget window. The node's position on the screen can be set using the <b>-anchor</b> flag. Its value is a Tk anchor position: <b>w, c, e</b>.</dd> 
<dt><i>pathName </i><b>column values</b> ?<b>-visible</b>? ?<b>-default value</b>? <i>field</i> ?<i>start</i>? ?<i>end</i>?</dt> 
<dd>Returns a list of data values for a column. The -visible flag excludes the values that are hidden or inside closed subtrees. The root nodes does not get included when <i>-hideroot</i> is true. The -default option specifies a value to substitute for unset data column cells.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described in the section <small><b>TREEVIEW OPTIONS</b></small> below.</dd> 
<dt><i>pathName </i><b>curselection</b></dt> 
<dd>Returns a list containing the ids of all of the entries that are currently selected. If there are no entries selected, then the empty string is returned.</dd> 
<dt><i>pathName </i><b>delete </b><i>tagnode</i>...</dt> 
<dd>Deletes one or more entries given by <i>tagnode</i> and its children.</dd> 
<dt><i>pathName </i><b>edit ?</b><b>-test</b>? ?<b>-root</b>? ?<b>-noscroll</b>? ?<b>-scroll</b>? ?<i>X Y</i>?</dt> 
<dd>Handle cell editing. The x,y coordinates are usually required, except when using the scroll options.</dd>
</dl> <dl> 
<dt><b>-noscroll</b></dt> 
<dd>Disable scrolling. Useful when displaying an edit subwindow.</dd> 
<dt><b>-scroll</b></dt> 
<dd>Re-enable scrolling. Usually bound to a destroy event of an edit subwindow.</dd> 
<dt><b>-root</b></dt> 
<dd>Use root coordinates.</dd> 
<dt><b>-test</b></dt> 
<dd>Test if edit is complete.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>entry </b><i>operation</i> ?<i>args</i>?</dt> 
<dd>The following operations are available for treeview entries.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>entry activate</b> <i>tagOrId</i></dt> 
<dd>Sets the active entry to the one specified by <i>tagOrId</i>. When an entry is active it is drawn using its active icon (see the <b>-activeicon</b> and <b>-activeleaficon</b> options). The special id of the currently active node is <b>active</b>. Note that there can be only one active node at a time and currently icons must be the same size/shape as the backgrounds are not cleared. But <b>bind</b> can be used to overcome these limitations.</dd> 
<dt><i>pathName </i><b>entry cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>entry children</b> <i>tagOrId</i> ?<i>first</i>? ?<i>last</i>?</dt> 
<dd>Returns a list of ids for the given range of children of <i>tagOrId</i>. <i>TagOrId</i> is the id or tag of the node to be examined. If only a <i>first</i> argument is present, then the id of the that child at that numeric position is returned. If both <i>first</i> and <i>last</i> arguments are given, then the ids of all the children in that range are returned. Otherwise the ids of all children are returned.</dd> 
<dt><i>pathName </i><b>entry configure</b> <i>tagnode</i> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>tagnode</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described below:</dd> 
<dt><i>pathName </i><b>entry delete</b> <i>tagOrId</i> ?<i>first</i> ?<i>last</i>?</dt> 
<dd>Deletes the one or more children nodes of the parent <i>tagOrId</i>. If <i>first</i> and <i>last</i> arguments are present, they are positions designating a range of children nodes to be deleted.</dd> 
<dt><i>pathName </i><b>entry depth </b><i>tagOrId</i></dt> 
<dd>Return tree depth of node where root is 0.</dd> 
<dt><i>pathName </i><b>entry down </b><i>tagOrId</i></dt> 
<dd>The next open node from the given node. The <b>down</b> of the last open node is the same.</dd> 
<dt><i>pathName </i><b>entry exists </b><i>tagOrId</i></dt> 
<dd>Return 1 if entry exists.</dd> 
<dt><i>pathName </i><b>entry get</b> <i>tagOrId</i> ?<i>key</i>? ?<i>default</i>?</dt> 
<dd>Return a key-field value for an entry. When no <i>key</i> is given, returns the values of all visible columns. If the given <i>key</i> is undefined, return <i>default</i> if given, else throw an error. Unlike <b>entry set</b>, the tree is accessed directly so keys not having associated columns are supported.</dd> 
<dt><i>pathName </i><b>entry incr</b> <i>tagOrId key</i> ?<i>amount</i>?</dt> 
<dd>Increment value by 1 or given <i>amount</i> and return the value. The incr operation normally tries to use integers, but uses doubles when one of value or <i>amount</i> is a double. An array reference may also be used.</dd> 
<dt><i>pathName </i><b>entry isbefore </b><i>tagOrId1</i> <i>tagOrId2</i></dt> 
<dd>Returns 1 if <i>tagOrId1</i> is before <i>tagOrId2</i> and 0 otherwise.</dd> 
<dt><i>pathName </i><b>entry ishidden </b><i>tagOrId</i></dt> 
<dd>Returns 1 if the node is currently hidden and 0 otherwise. A node is also hidden if any of its ancestor nodes are closed or hidden.</dd> 
<dt><i>pathName </i><b>entry isleaf </b><i>tagOrId</i></dt> 
<dd>Returns 1 if the node is a leaf node.</dd> 
<dt><i>pathName </i><b>entry isopen </b><i>tagOrId</i></dt> 
<dd>Returns 1 if the node is currently open.</dd> 
<dt><i>pathName </i><b>entry isset </b> <i>tagOrId col</i></dt> 
<dd>Return true if the entry sets a column-field (has a value). The entry and column both must exist.</dd> 
<dt><i>pathName </i><b>entry isvisible </b><i>tagOrId</i></dt> 
<dd>Returns 1 if node is not hidden, inside a closed subtree.</dd> 
<dt><i>pathName </i><b>entry next </b><i>tagOrId</i></dt> 
<dd>The next open node from the given node. But unlike <b>down</b>, when the focus is on last open node, <b>next</b> wraps around to the root node.</dd> 
<dt><i>pathName </i><b>entry parent </b><i>tagOrId</i></dt> 
<dd>Returns parent of the given node.</dd> 
<dt><i>pathName </i><b>entry prev </b><i>tagOrId</i></dt> 
<dd>The last open node from the given node. But unlike <b>up</b>, when the focus is at root, <b>last</b> wraps around to the last open node in the tree.</dd> 
<dt><i>pathName </i><b>entry relabel </b><i>tagOrId newLabel</i></dt> 
<dd>Change the tree node label associated with an entry. This sets the tree node <i>label</i>; ie. the value returned by the <b>get</b> command. Note this is not the same thing as the treeview entries <b>-label</b> option. Also, the <b>-allowduplicates</b> option must be enabled to use this command as no duplicate checking will be performed.</dd> 
<dt><i>pathName </i><b>entry select </b><i>tagOrId</i></dt> 
<dd>Make the given node visible and give it the focus. When in single selectmode, select it (calls <i>::blt::tv::MoveFocus</i>)</dd> 
<dt><i>pathName </i><b>entry set </b> <i>tagOrId col</i> ?<i>value col value ...</i>?</dt> 
<dd>Get or set column-fields for an entry. Provides a simple way to read or update fields from the <i>-data</i> option of an entry. An array reference may also be used.</dd> 
<dt><i>pathName </i><b>entry sibling ?</b><b>-before</b>? <i>tagOrId</i></dt> 
<dd>The next/previous sibling from the given node. If the node is already the last/first sibling then nothing is returned.</dd> 
<dt><i>pathName </i><b>entry size</b> <b>-recurse</b> <i>tagOrId</i></dt> 
<dd>Returns the number of children for parent node <i>tagOrId</i>. If the <b>-recurse</b> flag is set, the number of all its descendants is returned. The node itself is not counted.</dd> 
<dt><i>pathName </i><b>entry unset </b> <i>tagOrId col</i></dt> 
<dd>Unset a column-field for an entry. An array reference may also be used.</dd> 
<dt><i>pathName </i><b>entry up </b><i>tagOrId</i></dt> 
<dd>The last open node (in depth-first order) from the given node. The <b>up</b> of the last node is itself.</dd> 
<dt><i>pathName </i><b>entry value </b> <i>tagOrId</i> ?<i>col</i>?</dt> 
<dd>Return the value for an entry column, or all visible columns if <i>col</i> not given. Unlike <b>entry set</b>, this gives access to the formatted value from <b>-formatcmd</b> (if there was one).</dd>
</dl> <dl> 
<dt><i>pathName </i><b>find </b>?<i>flags</i>? <i>first</i> <i>last</i></dt> 
<dd>Finds for all entries matching the criteria given by <i>flags</i>. A list of ids for all matching nodes is returned. <i>First</i> and <i>last</i> are ids designating the range of the search in depth-first order. If <i>last</i> is before <i>first</i>, then nodes are searched in reverse order. The valid flags are:</dd>
</dl> <dl> 
<dt><b>-addtag NAME</b></dt> 
<dd>Add tag to each matching entry. The tag will be created even if no nodes are tagged.</dd> 
<dt><b>-cmdargs</b> <i>columns</i></dt> 
<dd>Specify columns whose values are to be appended to <b>-command</b>.</dd> 
<dt><b>-command</b> <i>command</i></dt> 
<dd>Invoke <i>command</i> for each matching node. Before <i>command</i> is invoked, the id of the node is appended. If <i>command</i> generates an error, processing stops and the <b>find</b> operation returns an error. If <i>command</i> returns <b>return</b>, then the returned integer is used to indicate 1 for match or 0 for mismatch.</dd> 
<dt><b>-column</b><i> col</i></dt> 
<dd>Match name against value of given column. An array reference may also be used. This option must be used in conjunction with <i>-name</i> and may not be used with <i>-usepath</i>.</dd> 
<dt><b>-count</b></dt> 
<dd>Just return the number of matches.</dd> 
<dt><b>-depth</b> <i>number</i></dt> 
<dd>Entry must be at depth <i>number</i>.</dd> 
<dt><b>-exact</b></dt> 
<dd>Patterns must match exactly. The is the default.</dd> 
<dt><b>-exec</b><i> string</i></dt> 
<dd>Specifies a Tcl script to be evaluated for each matching node. If <b>-var</b> was also specified, that variable is set with the value of the node id before each evaluation. Otherwise, percent sustitutions are performed: note this is much less efficient than using either <b>-var</b> or <b>-command</b> <p>The result of each eval gets appended to the return list, unless the script issues a CONTINUE, in which case that node is skipped.</p> <p>The available percent substitutions on <i>string</i> are:</p> </dd>
</dl> <dl> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%V</b></dt> 
<dd>The current value (the node name, node label or column value).</dd> 
<dt><b>%F</b></dt> 
<dd>Like <b>%V</b>, but returns the on-screen value (from -formatcmd).</dd> 
<dt><b>%C</b></dt> 
<dd>The current column.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-glob</b></dt> 
<dd>Use global pattern matching. Matching is done in a fashion similar to that used by <b>string match</b>.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert the meaning of the pattern match for <b>-name</b>.</dd> 
<dt><b>-isclosed</b></dt> 
<dd>Include only entries that are closed.</dd> 
<dt><b>-isempty</b></dt> 
<dd>Only match nodes where the specified <b>-column</b> key value was unset.</dd> 
<dt><b>-ishidden</b></dt> 
<dd>Include only entries that are hidden, either because the entry has set -hide, or is has style that is hidden. The root node is not included.</dd> 
<dt><b>-isleaf</b></dt> 
<dd>Entry must not have child nodes.</dd> 
<dt><b>-ismapped</b></dt> 
<dd>Include only entries that are currently all or partly drawn on screen. The root node is not included.</dd> 
<dt><b>-isopen</b></dt> 
<dd>Include only entries that are opened.</dd> 
<dt><b>-istree</b></dt> 
<dd>Entry must have child nodes.</dd> 
<dt><b>-limit</b><i> number</i></dt> 
<dd>Stop searching after <i>number</i> matches.</dd> 
<dt><b>-maxdepth</b></dt> 
<dd>Entry must be at depth or lower.</dd> 
<dt><b>-mindepth</b></dt> 
<dd>Entry must be at depth or higher.</dd> 
<dt><b>-name</b><i> pattern</i></dt> 
<dd>Specifies pattern to match against node names.</dd> 
<dt><b>-nocase</b></dt> 
<dd>Comparisison is ignores case. For -regexp, the target string gets lower cased (but not the pattern).</dd> 
<dt><b>-notop</b></dt> 
<dd>Exclude the <b>-top</b> or starting node.</dd> 
<dt><b>-regexp</b></dt> 
<dd>Use regular expression pattern matching (i.e. the same as implemented by the <b>regexp</b> command).</dd> 
<dt><b>-reldepth</b></dt> 
<dd>Change the meaning of <b>-depth</b>, <b>-mindepth</b> and <b>-maxdepth</b> to be relative to the <b>-top</b> node.</dd> 
<dt><b>-return</b><i> col</i></dt> 
<dd>Instead of the node id, return data value of named column. If <i>col</i> starts with a %, performs percent substitution as per <b>-command</b>. Note that a percent substitution longer than 2 chars will append values as list elements.</dd> 
<dt><b>-top </b><i>node</i></dt> 
<dd>Search is only at <i>node</i> and it's descendants. The default is the root node.</dd> 
<dt><b>-useformat</b></dt> 
<dd>Compare pattern using <b>-formatcmd</b> value (if there is one) instead key data value.</dd> 
<dt><b>-uselabel</b></dt> 
<dd>Compare pattern using label (if there is one) instead last component of path.</dd> 
<dt><b>-usepath</b></dt> 
<dd>Compare pattern using the full path name.</dd> 
<dt><b>-userow</b></dt> 
<dd>Compare pattern using the node value plus the values of all keys in the row. If used with <b>-visible</b>, only the visible column keys are used.</dd> 
<dt><b>-visible</b></dt> 
<dd>Exclude values that are hidden or inside closed subtrees. eg. The root node is excluded if <i>-hideroot</i> is true.</dd> 
<dt><b>-withouttag NAME</b></dt> 
<dd>Match entries without tag.</dd> 
<dt><b>-withtag NAME</b></dt> 
<dd>Match entries with tag.</dd> 
<dt><b>-var </b><i>variable</i></dt> 
<dd>A variable to set with the node id before each iteration of the <b>-exec</b> script.</dd> 
<dt><b>-option</b> <i>name value</i></dt> 
<dd>Specifies an option name and value to match against the node entry's configuration option.</dd> 
<dt><b>--</b></dt> 
<dd>Indicates the end of flags.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>focus </b>?<i>tagOrId</i>?</dt> 
<dd>Get or set the focus to the node given by <i>tagOrId</i>. When a node has focus, it can receive keyboard events. The special id <b>focus</b> designates the node that currently has focus.</dd> 
<dt><i>pathName </i><b>get</b> ?<b>-full</b>? ?<b>-labels</b>? <i>tagnode</i> <i>tagnode</i>...</dt> 
<dd>Translates one or more ids to their node entry names. It returns a list of names for all the ids specified. If the <b>-full</b> flag is set, then the full pathnames are returned. If the <b>-labels</b> flag is set, then the full pathnames using labels are returned. <p>Note: Except when a called with a single node id (ie. an integer), the result will be a list (or list of lists when -separator isn't set).</p> </dd> 
<dt><i>pathName </i><b>hide </b>?<b>flags</b>? <i>tagOrId</i>...</dt> 
<dd>Hides all nodes matching the criteria given by <i>flags</i>. If no <i>tagOrId</i> are given, traverses entire tree. The valid flags are described below:</dd>
</dl> <dl> 
<dt><b>-column</b><i> col</i></dt> 
<dd>Match name against value of given column. Must be used with <i>-name</i> and can not use <i>-usepath</i>.</dd> 
<dt><b>-depth</b> <i>number</i></dt> 
<dd>Entry must be at depth <i>number</i>.</dd> 
<dt><b>-exact</b></dt> 
<dd>Match patterns exactly. The is the default.</dd> 
<dt><b>-glob</b></dt> 
<dd>Use global pattern matching. Matching is done in a fashion similar to that used by <b>string match</b>.</dd> 
<dt><b>-invert</b></dt> 
<dd>Invert the meaning of the pattern match for <b>-name</b> or <b>-option</b>.</dd> 
<dt><b>-maxdepth</b></dt> 
<dd>Entry must be at depth or lower.</dd> 
<dt><b>-mindepth</b></dt> 
<dd>Entry must be at depth or higher.</dd> 
<dt><b>-name</b><i> pattern</i></dt> 
<dd>Specifies pattern to match against node names.</dd> 
<dt><b>-nocase</b></dt> 
<dd>Ignore case in match.</dd> 
<dt><b>-option name value</b></dt> 
<dd>Specifies an option name and value to match against the node entry's configuration option.</dd> 
<dt><b>-regexp</b></dt> 
<dd>Use regular expression pattern matching (i.e. the same as implemented by the <b>regexp</b> command).</dd> 
<dt><b>-uselabel</b></dt> 
<dd>Specifies that the -name pattern is to match the label.</dd> 
<dt><b>-usepath</b></dt> 
<dd>Specifies that the -name pattern is to match the full path.</dd> 
<dt><b>-withouttag NAME</b></dt> 
<dd>Match entries with tag.</dd> 
<dt><b>-withtag NAME</b></dt> 
<dd>Match entries with tag.</dd> 
<dt><b>--</b></dt> 
<dd>Indicates the end of flags.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>index </b>?<b>-at</b> <i>tagOrId</i>? ?<b>-path</b>? ?<b>-quiet</b>? <i>string</i></dt> 
<dd>Returns the id of the node specified by <i>string</i>. <i>String</i> may be a tag or node id. Some special ids are normally relative to the node that has focus but the <b>-at</b> option can be used to change this. The <b>-path</b> flag does a lookup using <i>String</i> as a path relative the tree root (unless the <b>-at</b> option is given). The the <b>-quiet</b> flag is given, lookup failures quietly return the empty string.</dd> 
<dt><i>pathName </i><b>insert</b> <i>position</i> ?<i>path</i>? ?<i>path</i>? ... ?<i>options...</i>?</dt> 
<dd>Inserts one or more nodes at child <i>position</i> (a number or <b>end</b>) in the parent node. The parent node is either <b>root</b> or the value given by <b>-at</b>. The returned value is list of ids for the new entries. Only the first <i>path</i> may start with a dash. <p><i>Path</i> is the pathname of the new node. By default, pathnames are a Tcl list (each element is a path component) however the <b>-separator</b> option can be used to change this. Pathnames are normally relative to the root, but the <b>-at</b> switch lets you select a different parent node. If <i>path</i> is ommitted, it defaults to <i>#auto</i>. A <i>path</i> name of <i>#auto</i> will generate a name. This attempts to use the tree node name as the <i>path</i> name.</p> <p>If the last component of a <i>path</i> name ends in <i>#auto</i>, the path is generated using the string prefix (before #auto) followed by a sequential number unique within the parent, eg. <b>.t insert end {users u#auto}</b>.</p> <p>Note that all ancestors of the new node must already exist, unless the <b>-autocreate</b> option is set. It is also an error if a node already exists, unless the <b>-allowduplicates</b> option is set.</p> <p>For large flat trees setting <b>-allowduplicates</b> to true can greatly speedup loading #auto as it avoids checking overhead. This is the fastest way to bulk load large numbers of nodes (next to using <b>-tree</b>).</p> <p>The <i>option</i> arguments may be any of the values accepted by <b>entry configure</b> as described in the <small><b>ENTRY OPTIONS</b></small> section below, or any unabbreviated <b>insert-option</b>. Note that for multi-node inserts <b>insert-options</b> will apply to all following nodes, and only the first <i>path</i> can start with a dash.</p> <p>The valid <b>insert-options</b> are:</p> </dd>
</dl> <dl> 
<dt><b>-at</b> <i>nodeid</i></dt> 
<dd>Specify the parent node to insert entries into. The default is <b>root</b>.</dd> 
<dt><b>-node</b> <i>num</i></dt> 
<dd>The <b>-node</b> switch lets you specify a tree node number id directly instead of having one generating automatically. For multi-node inserts, the node number gets incremented.</dd> 
<dt><b>-styles</b> <i>list</i></dt> 
<dd>The <b>-styles</b> switch specifies a list of column/stylename pairs to set for entries having a <b>-data</b> option.</dd> 
<dt><b>-tags</b> <i>list</i></dt> 
<dd>The <b>-tags</b> switch specifies a list of tags to add to the new entries.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>move </b><i>tagnode</i> <i>how</i> <i>destId</i></dt> 
<dd>Moves the node(s) given by <i>tagnode</i> to the destination node. The node can not be an ancestor of the destination. <i>DestId</i> is the id of the destination node and can not be the root of the tree. In conjunction with <i>how</i>, it describes how the move is performed.</dd>
</dl> <dl> 
<dt><b>before</b></dt> 
<dd>Moves the node before the destination node.</dd> 
<dt><b>after</b></dt> 
<dd>Moves the node after the destination node.</dd> 
<dt><b>into</b></dt> 
<dd>Moves the node to the end of the destination's list of children.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>nearest</b> ?<b>-root</b>? ?<b>-strict</b>? <i>x y</i> ?<i>varName</i>?</dt> 
<dd>Returns the id of the node entry closest to the given X-Y screen coordinate. If the coordinate is not directly over any node, then the nearest node is returned. If the argument <i>varName</i> is present, this is a Tcl variable that is set to either <b>button</b>, <b>icon</b>, <b>label</b>, <b>title</b>, <b>titlelabel</b>, <b>titleicon</b>, <b>datalabel</b>, <b>dataicon</b>, or <b>&quot;&quot;</b> depending what part of the entry the coordinate lies. The -root option subtracts the windows root from the coordinates. The -strict option fails the match if not directly over a node, eg. in the title or past end of last row.</dd> 
<dt><i>pathName </i><b>open </b>?<b>-recurse</b>? ?<b>-parent</b>? ?<b>-trees</b>? <i>tagnode...</i></dt> 
<dd>Opens the one or more nodes specified by <i>tagnode</i>. If a node is not already open, the Tcl script specified by the <b>-opencommand</b> option is invoked. If the <b>-recurse</b> flag is present, then each descendant is recursively opened. The <b>-trees</b> flag is like <b>-recurse</b> but operates only on nodes with children. The <b>-parent</b> flag ensures visibility by opening all parent nodes.</dd> 
<dt><i>pathName </i><b>range</b> ?<b>-open</b>? <i>first last</i></dt> 
<dd>Returns the ids in depth-first order of the nodes between the <i>first</i> and <i>last</i> ids. If the <b>-open</b> flag is present, it indicates to consider only open nodes. If <i>last</i> is before <i>first</i>, then the ids are returned in reverse order.</dd> 
<dt><i>pathName </i><b>scan</b> <i>option args</i></dt> 
<dd>This command implements scanning. It has two forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>scan mark </b><i>x y</i></dt> 
<dd>Records <i>x</i> and <i>y</i> and the current view in the treeview window; used in conjunction with later <b>scan dragto</b> commands. Typically this command is associated with a mouse button press in the widget. It returns an empty string.</dd> 
<dt><i>pathName </i><b>scan dragto </b><i>x y</i>.</dt> 
<dd>Computes the difference between its <i>x</i> and <i>y</i> arguments and the <i>x</i> and <i>y</i> arguments to the last <b>scan mark</b> command for the widget. It then adjusts the view by 10 times the difference in coordinates. This command is typically associated with mouse motion events in the widget, to produce the effect of dragging the list at high speed through the window. The return value is an empty string.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>see</b> ?<b>-anchor </b><i>anchor</i>? <i>tagOrId</i></dt> 
<dd>Adjusts the view of entries so that the node given by <i>tagOrId</i> is visible in the widget window. It is an error if <b>tagOrId</b> is a tag that refers to more than one node. The node's position on the screen can be set using the <b>-anchor</b> flag. Its value is <b>w</b>, but can be any one of the Tk anchor positions.</dd> 
<dt><i>pathName </i><b>selection </b><i>option arg</i></dt> 
<dd>This command is used to adjust the selection within a <b>treeview</b> widget. It has several forms, depending on <i>option</i>:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>selection anchor ?</b><i>tagOrId</i>? ?<i>column</i>?</dt> 
<dd>Sets the selection anchor to the node given by <i>tagOrId</i>. If <i>tagOrId</i> refers to a non-existent node, then the closest node is used. The selection anchor is the end of the selection that is fixed while dragging out a selection with the mouse. The special id <b>anchor</b> may be used to refer to the anchor node. With no arguments, returns anchor entry and column if any.</dd> 
<dt><i>pathName </i><b>selection cells</b></dt> 
<dd>Returns pairs of nodes and columns for all selected cells. The -selectmode must be <i>cell</i> or <i>multicell</i>.</dd> 
<dt><i>pathName </i><b>selection clear </b><i>first </i>?<i>last</i>? ?<i>column</i>?</dt> 
<dd>Removes the entries between <i>first</i> and <i>last</i> (inclusive) from the selection. Both <i>first</i> and <i>last</i> are ids representing a range of entries. If <i>last</i> isn't given, then only <i>first</i> is deselected. Entries outside the selection are not affected.</dd> 
<dt><i>pathName </i><b>selection clearall</b></dt> 
<dd>Clears the entire selection.</dd> 
<dt><i>pathName </i><b>selection mark </b><i>tagOrId</i> ?<i>column</i>?</dt> 
<dd>Sets the selection mark to the node given by <i>tagOrId</i>. This causes the range of entries between the anchor and the mark to be temporarily added to the selection. The selection mark is the end of the selection that is fixed while dragging out a selection with the mouse. The special id <b>mark</b> may be used to refer to the current mark node. If <i>tagOrId</i> refers to a non-existent node, then the mark is ignored. Resetting the mark will unselect the previous range. Setting the anchor finalizes the range.</dd> 
<dt><i>pathName </i><b>selection includes </b><i>tagOrId</i> ?<i>column</i>?</dt> 
<dd>Returns 1 if the node given by <i>tagOrId</i> is currently selected, 0 if it isn't.</dd> 
<dt><i>pathName </i><b>selection present</b></dt> 
<dd>Returns 1 if any nodes are currently selected and 0 otherwise.</dd> 
<dt><i>pathName </i><b>selection set </b><i>first </i>?<i>last</i>? ?<i>column</i>?</dt> 
<dd>Selects all of the nodes in the range between <i>first</i> and <i>last</i>, inclusive, without affecting the selection state of nodes outside that range.</dd> 
<dt><i>pathName </i><b>selection toggle </b><i>first </i>?<i>last</i>? ?<i>column</i>?</dt> 
<dd>Selects/deselects nodes in the range between <i>first</i> and <i>last</i>, inclusive, from the selection. If a node is currently selected, it becomes deselected, and visa versa.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>show </b>?<b>flags</b>? <i>tagOrId</i>...</dt> 
<dd>Un-hide nodes matching the criteria given by <i>flags</i>. If no <i>tagOrId</i> are given, traverses entire tree. The <i>flags</i> are the same as for the <b>hide</b> command.</dd> 
<dt><i>pathName </i><b>sort</b> ?<i>operation</i>? <i>args...</i></dt> 

</dl> <dl> 
<dt><i>pathName </i><b>sort auto</b> ?<i>boolean</i></dt> 
<dd>Turns on/off automatic sorting of node entries. If <i>boolean</i> is true, entries will be automatically sorted as they are opened, closed, inserted, or deleted. If no <i>boolean</i> argument is provided, the current state is returned.</dd> 
<dt><i>pathName </i><b>sort cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>sort configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the sorting configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given sorting option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described below:</dd>
</dl> <dl> 
<dt><b>-column</b><i> string</i></dt> 
<dd>Specifies the column to sort. Entries in the widget are rearranged according to this column. If <i>column</i> is <b>&quot;&quot;</b> then no sort is performed.</dd> 
<dt><b>-command</b><i> string</i></dt> 
<dd>Specifies a Tcl procedure to be called when sorting nodes. The procedure is called with 6 arguments: the pathname of the widget, the node id of two entries, the column key being sorted and the label values of the two entries. The procedure returns 1 if the first node is greater than the second, -1 is the second is greater, and 0 if equal.</dd> 
<dt><b>-decreasing</b><i> boolean</i></dt> 
<dd>Indicates to sort in ascending/descending order. If <i>boolean</i> is true, then the entries as in descending order. The default is <b>no</b>.</dd> 
<dt><b>-mode</b><i> string</i></dt> 
<dd>Specifies how to compare entries when sorting. <i>String</i> may be one of the following:</dd> 
<dt><b>-setflat</b><i> bool</i></dt> 
<dd>Used by SortColumn to remember if tree was forced to flat by a sort.</dd>
</dl> <dl> 
<dt><b>ascii</b></dt> 
<dd>Use string comparison based upon the ASCII collation order.</dd> 
<dt><b>dictionary</b></dt> 
<dd>Use dictionary-style comparison. This is the same as <b>ascii</b> except (a) case is ignored except as a tie-breaker and (b) if two strings contain embedded numbers, the numbers compare as integers, not characters. For example, &quot;bigBoy&quot; sorts between &quot;bigbang&quot; and &quot;bigboy&quot;, and &quot;x10y&quot; sorts between &quot;x9y&quot; and &quot;x11y&quot;.</dd> 
<dt><b>integer</b></dt> 
<dd>Compares fields as integers.</dd> 
<dt><b>real</b></dt> 
<dd>Compares fields as floating point numbers.</dd> 
<dt><b>command</b></dt> 
<dd>Use the Tcl proc specified by the <b>-command</b> option to compare entries when sorting. If no command is specified, the sort reverts to <b>dictionary</b> sorting.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>sort once</b> ?<i>flags</i>? <i>tagOrId...</i></dt> 
<dd>Sorts the children for each entries specified by <i>tagOrId</i>. By default, entries are sorted by name, but you can specify a Tcl proc to do your own comparisons.</dd>
</dl> <dl> 
<dt><b>-recurse</b></dt> 
<dd>Recursively sort the entire branch, not just the children.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>style </b><i>operation</i> ?<i>args</i>?</dt> 
<dd>Styles control how data is to be rendered by the widget. They are created with the <b>create</b> subcommands (described below) A default style name <b>text</b> is builtin. It is of type <i>textbox</i> and is used as the default style for columns. Styles may also be applied to entries, individual cells or widget options. For example, the <b>-altstyle</b> option applies a style to every second visible row entry while the <b>-levelstyles</b> option can specify a different style for each node level. <p>The following operations are available for treeview styles.</p> </dd>
</dl> <dl> 
<dt><i>pathName </i><b>style activate</b> ?<i>entry</i>? ?<i>column</i>?</dt> 
<dd>Get or sets a particular cell as state to active. With two arguments sets the current cell to active. With no arguments returns the active cell. With one argument whose entry is 0, sets no cell to active.</dd> 
<dt><i>pathName </i><b>style cget</b> <i>stylename option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName </i><b>style configure</b> ?<i>stylename option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described below:</dd> 
<dt><i>pathName </i><b>style create</b> <i>...</i>?</dt> 
<dd>Create a named style. For a full list of style options, see the section <i>STYLE OPTIONS</i> below.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>style create barbox</b> <i>stylename</i> ?<i>option value option value ...</i>?</dt> 
<dd>A <b>barbox</b> displays numeric data plus a progressbar.</dd> 
<dt><i>pathName </i><b>style create checkbox</b> <i>stylename</i> ?<i>option value option value ...</i>?</dt> 
<dd>A <b>checkbox</b> style displays boolean or 2-valued data.</dd> 
<dt><i>pathName </i><b>style create combobox</b> <i>stylename</i> ?<i>option value option value ...</i>?</dt> 
<dd>A <b>combobox</b> style displays multi-valued data.</dd> 
<dt><i>pathName </i><b>style create textbox</b> <i>stylename</i> ?<i>option value option value ...</i>?</dt> 
<dd>A <b>textbox</b> style displays general text data.</dd> 
<dt><i>pathName </i><b>style create windowbox</b> ?<i>stylename</i>? ?<i>option value option value ...</i>?</dt> 
<dd>The special style <b>windowbox</b> suports embedding subwindows within data cells.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>style find</b> <i>stylename ?column? ?node? ...</i></dt> 
<dd>Get all entries with the given style for a given column in the given nodes. When no column is given, looks in entry and data columns. Duplicates are not eliminated. cell.</dd> 
<dt><i>pathName </i><b>style forget</b> <i>stylename ...</i></dt> 
<dd>Eliminates one or more style names whose reference count have reached zero (i.e. nothing is using it). Requests to delete styles that are still in use are quietly ignored. Note that the reference count of style <b>text</b> is always greater than zero.</dd> 
<dt><i>pathName </i><b>style get</b> <i>column tagorid</i></dt> 
<dd>Return the style(s) for column and nodes. cell.</dd> 
<dt><i>pathName </i><b>style highlight</b> <i>stylename ?on|off?</i></dt> 
<dd>Turns on/off highlighting for a particular style. Used primarily for columns.</dd> 
<dt><i>pathName </i><b>style names</b></dt> 
<dd>Lists the names of all the current styles in the treeview widget. %.TP %<i>pathName </i><b>style priority</b> <i>column node</i> %Get the priority style for the given cell.</dd> 
<dt><i>pathName </i><b>style set</b> <i>stylename column node ...</i></dt> 
<dd>Sets a style for a given column for all the ids given. If column is the tree, sets the entry style, otherwise sets the style in the data column, thus setting the style for a single cell in an entry. The style name may be an empty string to unset the style. Cells that do not have a value may not have a style set and so are silently ignored. The number of cells that actually get set with a style is returned.</dd> 
<dt><i>pathName </i><b>style slaves</b> ?<b>-col </b><i>col</i>? ?<b>-id </b><i>node</i>? ?<b>-style </b><i>styleName</i>? ?<b>-visible </b><i>bool</i>? ?<b>-info </b><i>path</i>?</dt> 
<dd>With no arguments, lists all embedded window slaves. The <i>-col</i> argument shows only windows in the given column. The <i>-id</i> argument shows only windows for the given entry. The <i>-style</i> argument shows only windows with the given style. The <i>-visible</i> argument shows only windows that are visible or invisible. The <i>-info</i> argument dumps all information for a single window.</dd> 
<dt><i>pathName </i><b>style type</b> ?<i>name</i>? ?<i>newtype</i>?</dt> 
<dd>With no arguments, return list of all available styles. With one argument, return the style type of <i>name</i>. With two arguments, change the style type of <i>name</i> to <i>newtype</i>, and reset all style options back to the defaults.</dd> 
<dt><i>pathName </i><b>style use</b> <i>stylename</i></dt> 
<dd>Return the use count for a style. Note: in order to remove a style with <b>style forget</b>, this count must be <b>0</b>.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>tag </b><i>operation args</i></dt> 
<dd>Tags are a general means of selecting and marking nodes in the tree. A tag is just a string of characters, and it may take any form except that of an integer. The same tag may be associated with many different nodes. <p>Both <i>operation</i> and its arguments determine the exact behavior of the command. The operations available for tags are listed below.</p> </dd>
</dl> <dl> 
<dt><i>pathName</i> <b>tag add</b> <i>string</i> ?<i>id</i>...?</dt> 
<dd>Adds the tag <i>string</i> to one of more entries. If no nodes are given, just creates the tag.</dd> 
<dt><i>pathName</i> <b>tag delete</b> <i>string</i> <i>tagnode</i>...</dt> 
<dd>Deletes the tag <i>string</i> from one or more entries.</dd> 
<dt><i>treeName</i> <b>tag exists</b> <i>string</i> ?<i>id</i>?</dt> 
<dd>If an <i>id</i> is given, return 1 (or 0) if entry has (or hasn't) the tag. Otherwise, returns 1 if at least one entry has tag <i>string</i>.</dd> 
<dt><i>pathName</i> <b>tag forget</b> <i>string</i></dt> 
<dd>Removes the tag <i>string</i> from all entries. It's not an error if no entries are tagged as <i>string</i>.</dd> 
<dt><i>pathName</i> <b>tag names</b> ?<i>id</i>?</dt> 
<dd>Returns a list of tags used. If an <i>id</i> argument is present, only those tags used by the node designated by <i>id</i> are returned.</dd> 
<dt><i>pathName</i> <b>tag nodes</b> <i>name</i> ?<i>name</i> ...?</dt> 
<dd>Returns a list of ids that have any of the <i>name</i> tags. If no node is tagged as <i>name</i>, then an empty list is returned.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>toggle </b><i>tagnode</i></dt> 
<dd>Opens or closes the node given by <i>tagOrId</i>. If the corresponding <b>-opencommand</b> or <b>-closecommand</b> option is set, then that command is also invoked.</dd> 
<dt><i>pathName </i><b>xview </b><i>args</i></dt> 
<dd>This command is used to query and change the horizontal position of the information in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>xview</b></dt> 
<dd>Returns a list containing two elements. Each element is a real fraction between 0 and 1; together they describe the horizontal span that is visible in the window. For example, if the first element is .2 and the second element is .6, 20% of the <b>treeview</b> widget's text is off-screen to the left, the middle 40% is visible in the window, and 40% of the text is off-screen to the right. These are the same values passed to scrollbars via the <b>-xscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>xview</b> <i>tagOrId</i></dt> 
<dd>Adjusts the view in the window so that the character position given by <i>tagOrId</i> is displayed at the left edge of the window. Character positions are defined by the width of the character <b>0</b>.</dd> 
<dt><i>pathName </i><b>xview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that <i>fraction</i> of the total width of the <b>treeview</b> widget's text is off-screen to the left. <i>fraction</i> must be a fraction between 0 and 1.</dd> 
<dt><i>pathName </i><b>xview scroll </b><i>number what</i></dt> 
<dd>This command shifts the view in the window left or right according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b> or an abbreviation of one of these. If <i>what</i> is <b>units</b>, the view adjusts left or right by <i>number</i> character units (the width of the <b>0</b> character) on the display; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then characters farther to the left become visible; if it is positive then characters farther to the right become visible.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview </b><i>?args</i>?</dt> 
<dd>This command is used to query and change the vertical position of the text in the widget's window. It can take any of the following forms:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>yview</b></dt> 
<dd>Returns a list containing two elements, both of which are real fractions between 0 and 1. The first element gives the position of the node at the top of the window, relative to the widget as a whole (0.5 means it is halfway through the treeview window, for example). The second element gives the position of the node just after the last one in the window, relative to the widget as a whole. These are the same values passed to scrollbars via the <b>-yscrollcommand</b> option.</dd> 
<dt><i>pathName </i><b>yview</b> <i>tagOrId</i></dt> 
<dd>Adjusts the view in the window so that the node given by <i>tagOrId</i> is displayed at the top of the window.</dd> 
<dt><i>pathName </i><b>yview moveto</b><i> fraction</i></dt> 
<dd>Adjusts the view in the window so that the node given by <i>fraction</i> appears at the top of the window. <i>Fraction</i> is a fraction between 0 and 1; 0 indicates the first node, 0.33 indicates the node one-third the way through the <b>treeview</b> widget, and so on.</dd> 
<dt><i>pathName </i><b>yview scroll </b><i>number what</i></dt> 
<dd>This command adjusts the view in the window up or down according to <i>number</i> and <i>what</i>. <i>Number</i> must be an integer. <i>What</i> must be either <b>units</b> or <b>pages</b>. If <i>what</i> is <b>units</b>, the view adjusts up or down by <i>number</i> lines; if it is <b>pages</b> then the view adjusts by <i>number</i> screenfuls. If <i>number</i> is negative then earlier nodes become visible; if it is positive then later nodes become visible.</dd>
</dl> <h2>TREEVIEW EDITING</h2>
<p>A column of data is editable when its <b>-edit</b> option is set to True For column 0, edit changes an entries <i>-label</i> option. For all other columns, edit will update the <i>-data</i> fields. Tree data traces can also be used for edit control. Most of the following applies to textbox styles. However, combobox and checkbox also generate &lt;&lt;TreeViewEditStart/End&gt;&gt; events while barbox and windowbox are not editable.</p>
<p>Text editing is aborted with &lt;Escape&gt; and finished with &lt;Return&gt;. A newline may be inserted with a &lt;Control-r&gt;. Native Tk widgets are now used for builtin editing, using the path <b>$w.edit</b>. By default an <b>entry</b> widget will be used, however, column editing options can be changed via <b>-editopts</b> and <b>-validatecmd</b>. Moreover, columns with a combobox style can provide popup list of options in a listbox using the following style options: <b>-choices, -choicecmd, -choicekey, -choiceicons</b> Two virtual events can be used to gain control the during edit: <i>&lt;&lt;TreeViewEditStart&gt;&gt;</i> and <i>&lt;&lt;TreeViewEditEnd&gt;&gt;</i>. The column index is passed in %x, and the entry-row index is passed in %y. eg.</p> <pre>
treeview .t
bind .t &lt;&lt;TreeViewEditStart&gt;&gt; {EditStart %W %x %y}
bind .t &lt;&lt;TreeViewEditEnd&gt;&gt; {EditEnd %W %x %y}</pre> <p>These gain control at the start and end of editing respectively, and are general alternatives to <i>-editopts</i> -startcmd and -endcmd. For further details see <i>blt::tv::EditCell</i> in <b>$blt_library/treeview.tcl</b>.</p> <h2>TREEVIEW OPTIONS</h2>
<p>In addition to the <b>configure</b> operation, widget configuration options may also be set by the Tk <b>option</b> command. The class resource name is <b>TreeView</b>.</p> <pre>
option add *TreeView.Foreground white
option add *TreeView.Background blue</pre> <p>The following widget options are available:</p>
<dl> 
<dt><b>-activeicons </b><i>images</i></dt> 
<dd>Specifies images to be displayed for an entry's icon when it is active. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-activeleaficons </b><i>images</i></dt> 
<dd>Specifies images to be displayed for an leaf entry's icon when it is active. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-allowduplicates </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, allow nodes with duplicate pathnames when inserting new nodes. Otherwise flag an error. The default is <b>no</b>.</dd> 
<dt><b>-altstyle </b><i>stylename</i></dt> 
<dd>Set a style to use on every other row. This provides a simple way to implement alternating row colors without explicitly setting entry options. Note <b>-altstyle</b> has limitations. Mostly it is used for setting the background, foreground and tile. Currently the font will not be used in height sizing, and the icon is ignored.</dd> 
<dt><b>-autocreate </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, automatically create missing ancestor nodes when inserting new nodes. Otherwise flag an error. The default is <b>no</b>.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background color of the widget. The default is <b>white</b>.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the outside edge of the widget. The <b>-relief</b> option determines if the border is to be drawn. The default is <b>2</b>.</dd> 
<dt><b>-button </b><i>string</i></dt> 
<dd>Indicates whether a entries should display button. If set to anything other than the default of <i>auto</i>, buttons will not be displayed.</dd> 
<dt><b>-closecommand </b><i>string</i></dt> 
<dd>Specifies a Tcl script to be invoked when a node is closed. You can overrider this for individual entries using the entry's <b>-closecommand</b> option. The default is <b>&quot;&quot;</b>. Percent substitutions are performed on <i>string</i> before it is executed. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-columnshowhighlight </b><i>bool</i></dt> 
<dd>Enable display highlight color when column activated. Default is false.</dd> 
<dt><b>-cursor </b><i>cursor</i></dt> 
<dd>Specifies the widget's cursor. The default cursor is <b>&quot;&quot;</b>.</dd> 
<dt><b>-dashes </b><i>number</i></dt> 
<dd>Sets the dash style of the horizontal and vertical lines drawn connecting entries. <i>Number</i> is the length in pixels of the dashes and gaps in the line. If <i>number</i> is <b>0</b>, solid lines will be drawn. The default is <b>1</b> (dotted).</dd> 
<dt><b>-emptystyle </b><i>stylename</i></dt> 
<dd>Set a style to be used for empty cells.</dd> 
<dt><b>-entryshowhighlight </b><i>bool</i></dt> 
<dd>Enable display highlight color when entry activated. Default is false.</dd> 
<dt><b>-exportselection </b><i>boolean</i></dt> 
<dd>Indicates if the selection is exported. If the widget is exporting its selection then it will observe the standard X11 protocols for handling the selection. Selections are available as type <b>STRING</b>; the value of the selection will be the label of the selected nodes, separated by newlines. The default is <b>no</b>.</dd> 
<dt><b>-fillnull </b><i>boolean</i></dt> 
<dd>Indicates that empty data columns are to be drawn anyways, and to apply the <i>-nullstyle</i> if defined. Turning this off will leave unsightly gaps where attributes (eg. background and underline) were normally expected to be displayed. The default is <b>yes</b>.</dd> 
<dt><b>-flat </b><i>boolean</i></dt> 
<dd>Indicates whether to display the tree as a flattened list. If <i>boolean</i> is true, then the hierarchy will be a list of full paths for the nodes. Hide and show are not supported in flat mode. This option also has affect on sorting. See the <small><b>sort command</b></small> for more information. The default is <b>no</b>.</dd> 
<dt><b>-focusdashes </b><i>dashList</i></dt> 
<dd>Sets the dash style of the outline rectangle drawn around the entry label of the node that current has focus. <i>Number</i> is the length in pixels of the dashes and gaps in the line. If <i>number</i> is <b>0</b>, a solid line will be drawn. The default is <b>1</b>.</dd> 
<dt><b>-focusforeground </b><i>color</i></dt> 
<dd>Sets the color of the focus rectangle. The default is <b>black</b>.</dd> 
<dt><b>-focusheight </b><i>value</i></dt> 
<dd>Set the height in pixels to reserve for focus highlighting above and below the line. The default is <b>1</b>, but setting this to 0 will result in a more compact display.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Specifies the font to use for text. The default is <b>TkDefaultFont</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Sets the text color of entry labels. You can override this for individual entries with the entry's <b>-foreground</b> configuration option. The default is <b>black</b>.</dd> 
<dt><b>-height </b><i>pixels</i></dt> 
<dd>Specifies the requested height of widget. The default is <b>400</b>.</dd> 
<dt><b>-formatcmd </b><i>scriptcmd</i></dt> 
<dd>Command called to format the displayed data value. Percent substitutions are performed on <i>scriptcmd</i> as per <i>find -exec</i>. The called command returns the value to be displayed. This may be overridden by column or style <b>-formatcmd</b>. For the tree column, has no effect when using -showfull with -flat.</dd> 
<dt><b>-hidedataicons </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, it indicates that data column icons (set via styles) should not be displayed. The default is <b>no</b>.</dd> 
<dt><b>-hidedatatext </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, it indicates that that data column text should not be displayed. The default is <b>no</b>.</dd> 
<dt><b>-hideicons </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, it indicates that tree column icons should not be displayed. The default is <b>no</b>.</dd> 
<dt><b>-hideleaves </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, it indicates that no leaves should be displayed. The default is <b>no</b>.</dd> 
<dt><b>-hideroot </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, it indicates that no entry for the root node should be displayed. The default is <b>no</b>.</dd> 
<dt><b>-highlightbackground </b><i>color</i></dt> 
<dd>Specifies the normal color of the traversal highlight region when the widget does not have the input focus.</dd> 
<dt><b>-highlightcolor </b><i>color</i></dt> 
<dd>Specifies the color of the traversal highlight rectangle when the widget has the input focus. The default is <b>black</b>.</dd> 
<dt><b>-highlightthickness </b><i>pixels</i></dt> 
<dd>Specifies the width of the highlight rectangle indicating when the widget has input focus. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. If the value is zero, no focus highlight will be displayed. The default is <b>2</b>.</dd> 
<dt><b>-icons </b><i>images</i></dt> 
<dd>Specifies images for the entry's icon. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-imagecmd </b><i>scriptcmd</i></dt> 
<dd>Specifies a command to call the first time an image is displayed for any image used in the <b>-images</b>, <b>-*icon</b>, and <b>-*icons</b> options. Percent substitutions is performed on <i>scriptcmd</i> as per <i>find -exec</i>, with the image name being used as the value (%V). The called command can either modify the image or set a new icon. <p>The main use of <b>-imagecmd</b> is to perform image loading on demand as they become visible for the first time. To use it, an icon option must be set with a placeholder image. When this becomes visible the first time, the callback will replaces it with a real image. The callback may also add tags, styles or even dynamically load data, eg.</p> </dd>
</dl> <pre>
  proc ICMD {w id col img} {
    $w entry conf $id -icon blt::tv::normalFile
    #$img conf -file [GetFile $id $col]
    $w tag add addimg $id
  }
  pack [treeview .t -imagecmd {ICMD %W %# %C %V}]
  foreach i {A B C} {
    .t insert end  $i -icons [image create photo]
  }</pre> 
<dl> 
<dt><b>-inlinedata </b><i>bool</i></dt> 
<dd>Enables that data column values that start with a <b>@</b> and are a list of length 2, are to be interpreted as an inline style or image name. If value is the name of an image, a style is created using the name of image with -icon set to that image. A style is applied to the cell in the manner of <b>style set</b>. Default is <i>true</i>.</dd> 
<dt><b>-insertfirst</b><i>num</i></dt> 
<dd>Upon inserts use forward search of tree label for num elements, then fall back to a reverse search. The default is 1, which provides for very fast insertions at the begining or near the end of really long trees. Set to -1 for forward search only, for example, if using <i>-allowduplicates</i>.</dd> 
<dt><b>-leaficons </b><i>images</i></dt> 
<dd>Specifies images for a leaf entry's icons. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-levelpad </b><i>pixels</i></dt> 
<dd>Indentation to add when displaying sub-tree levels.</dd> 
<dt><b>-levelstyles </b><i>stylenames</i></dt> 
<dd>Set a list of styles to use for entries at a given level. The first style is used for entries at level 1, the second for level 2, etc. This provides a simple way to specify colors for entries at a given level without explicitly setting entry options.</dd> 
<dt><b>-linecolor </b><i>color</i></dt> 
<dd>Sets the color of the connecting lines drawn between entries. The default is <b>black</b>.</dd> 
<dt><b>-linespacing </b><i>pixels</i></dt> 
<dd>Sets the number of pixels spacing between entries. The default is <b>0</b>.</dd> 
<dt><b>-linewidth </b><i>pixels</i></dt> 
<dd>Set the width of the lines drawn connecting entries. If <i>pixels</i> is <b>0</b>, no vertical or horizontal lines are drawn. The default is <b>1</b>.</dd> 
<dt><b>-minheight </b><i>pixels</i></dt> 
<dd>Set the minimum height for entries. Default is <i>0</i>.</dd> 
<dt><b>-nextauto</b><i>num</i></dt> 
<dd>For inserts at the root node, the start number for the next #auto insert. This is automatically incremented at each insert which speeds up bulk #auto inserts.</dd> 
<dt><b>-nextsubauto</b><i>num</i></dt> 
<dd>For inserts not into the root node, the number the next child #auto insert starts it's search from. The default is <b>1</b>.</dd> 
<dt><b>-newtags </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, when sharing a tree object (see the <b>-tree</b> option), don't share its tags too. The default is <b>0</b>.</dd> 
<dt><b>-noautocloseleaf </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, then opening a leaf node will leave it in open mode. The default is <b>false</b>, which automatically sets the mode of a leaf node back to closed without invoking <b>-closecommand</b>.</dd> 
<dt><b>-nofocusselectbackground </b><i>color</i></dt> 
<dd>Background select color when focus lost.</dd> 
<dt><b>-nofocusselectforeground </b><i>color</i></dt> 
<dd>Foreground select color when focus lost.</dd> 
<dt><b>-openanchor </b><i>string</i></dt> 
<dd>When a node with children is opened, defines the -anchor used to the see sub-command. Must be one of: <b>n c s</b>. The default is <b>c</b>.</dd> 
<dt><b>-opencommand </b><i>string</i></dt> 
<dd>Specifies a Tcl script to be invoked when a node is open. You can override this for individual entries with the entry's <b>-opencommand</b> configuration option. The default is <b>&quot;&quot;</b>. Percent substitutions are performed on <i>string</i> before it is executed. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-padx </b><i>pixels</i></dt> 
<dd>Set the padding on left and right of widget.</dd> 
<dt><b>-pady </b><i>pixels</i></dt> 
<dd>Set the padding on top and bottom of widget.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the widget. <i>Relief</i> specifies how the <b>treeview</b> widget should appear relative to widget it is packed into; for example, <b>raised</b> means the <b>treeview</b> widget should appear to protrude. The default is <b>sunken</b>.</dd> 
<dt><b>-resizecursor </b><i>string</i></dt> 
<dd>Cursor to use on resize.</dd> 
<dt><b>-rootnode </b><i>num</i></dt> 
<dd>Specifiy the node number that is to be the root. This allows a subtree to appear as the root. Multiple treeviews may share a tree with different root nodes, and thus supporting subviews. Default is 0.</dd> 
<dt><b>-scrollmode </b><i>mode</i></dt> 
<dd>Specifies the style of scrolling to be used. There are three different modes of scrolling: <b>listbox</b>, <b>canvas</b>, and <b>hierbox</b>. In <b>listbox</b> mode, the last entry can always be scrolled to the top of the widget. In <b>hierbox</b> mode, the last entry is always drawn at the bottom of the widget. The default is <b>hierbox</b>.</dd>
</dl> <dl> 
<dt><b>listbox</b></dt> 
<dd>Like the <b>listbox</b> widget, the last entry can always be scrolled to the top of the widget window. This allows the scrollbar thumb to shrink as the last entry is scrolled upward.</dd> 
<dt><b>hierbox</b></dt> 
<dd>Like the <b>hierbox</b> widget, the last entry can only be viewed at the bottom of the widget window. The scrollbar stays a constant size.</dd> 
<dt><b>canvas</b></dt> 
<dd>Like the <b>canvas</b> widget, the entries are bound within the scrolling area.</dd>
</dl> <dl> 
<dt><b>-scrolltile </b><i>bool</i></dt> 
<dd>Specifies if tiling should scroll with widget. The default is <b>false</b>.</dd> 
<dt><b>-selectbackground </b><i>color</i></dt> 
<dd>Sets the background color selected node entries. The default is <b>#ffffea</b>.</dd> 
<dt><b>-selectborderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the raised 3-D border drawn around the labels of selected entries. The default is <b>0</b>.</dd> 
<dt><b>-selectcommand </b><i>string</i></dt> 
<dd>Specifies a Tcl script to invoked when the set of selected nodes changes. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-selectforeground</b> <i>color</i><b></b></dt> 
<dd>Sets the color of the labels of selected node entries while the widget has focus. The default is <b>black</b>.</dd> 
<dt><b>-selectmode </b><i>mode</i></dt> 
<dd>Specifies the selection mode. If <i>mode</i> is <b>single</b>, only one node can be selected at a time. If <b>multiple</b> more than one node can be selected. If <b>none</b> no selection is displayed. If <i>cell</i> or <i>multicell</i> then selection is for cells rather than whole nodes (rows). The default is <b>single</b>.</dd> 
<dt><b>-selectrelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect of the selected text in the edit window. <i>Relief</i> indicates how the text should appear relative to the edit window; for example, <b>raised</b> means the text should appear to protrude. The default is <b>flat</b>.</dd> 
<dt><b>-selecttile </b><i>image</i></dt> 
<dd>Set a tile background image to use for selection.</dd> 
<dt><b>-separator </b><i>string</i></dt> 
<dd>Specifies the character sequence to use when splitting the path components. The separator may be several characters wide (such as &quot;::&quot;) Consecutive separators in a pathname are treated as one. If <i>string</i> is the empty string, the pathnames are Tcl lists. If <i>string</i> is the <b>none</b>, no splitting will is done. Each element is a path component. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-showfull </b><i>boolean</i></dt> 
<dd>Show full path name when in <b>-flat</b> mode. The default is <i>true</i>.</dd> 
<dt><b>-showtitles </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is false, column titles are not be displayed. The default is <b>yes</b>.</dd> 
<dt><b>-sortselection </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, nodes in the selection are ordered as they are currently displayed (depth-first or sorted), not in the order they were selected. The default is <b>no</b>.</dd> 
<dt><b>-stylecommand </b><i>string</i></dt> 
<dd>Specifies a Tcl command to handle references to unknown styles. The call performs the same substitutions as the <i>-exec</i> option in the <b>find</b> command, except <i>string</i> is used for <b>%V</b>. The called command is expected to create the style. The default values is <b>&quot;%W style create textbox %V&quot;</b>. <p>Dynamic creation is performed for any style used in the <b>configure</b> subcommands. It also handles inline data of the form for the image passed after the @ sign (see the <i>-inlinedata</i> option).</p> </dd> 
<dt><b>-substyle </b><i>stylename</i></dt> 
<dd>Set a style for use with the <b>-sublabel</b>. Note: you can hide all <i>sublabels</i> by using a style with the <b>-hide</b> option set.</dd> 
<dt><b>-takefocus</b> <i>focus</i></dt> 
<dd>Provides information used when moving the focus from window to window via keyboard traversal (e.g., Tab and Shift-Tab). If <i>focus</i> is <b>0</b>, this means that this window should be skipped entirely during keyboard traversal. <b>1</b> means that the this window should always receive the input focus. An empty value means that the traversal scripts make the decision whether to focus on the window. The default is <b>&quot;1&quot;</b>.</dd> 
<dt><b>-tile </b><i>image</i></dt> 
<dd>Set background tile image.</dd> 
<dt><b>-titlefont </b><i>font</i></dt> 
<dd>Font to use for titles.</dd> 
<dt><b>-titlepad </b><i>N</i></dt> 
<dd>Pad to add above and below title.</dd> 
<dt><b>-tree </b><i>tree</i></dt> 
<dd>Use an externally created data <i>tree</i> object. Using a <b>tree</b> command facilitates data access, tracing, and loading/saving. eg.</dd>
</dl> <pre>
  set t [tree create]
  set n 0
  while {[incr n]&lt;30000} {
     $t insert end -data {A 0 B 0}
  }
  pack [treeview .tv -tree $t]
  .tv column insert end A B</pre> 
<dl> 
<dt><b>-trim </b><i>string</i></dt> 
<dd>Specifies a string leading characters to trim from entry pathnames before parsing. This only makes sense if the <b>-separator</b> is also set. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-underline </b><i>height</i></dt> 
<dd>Draw an underline of the given height below each entry across its entire width. Use in conjunction with column reliefs this provides a grid like effect. The default height is 0.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Sets the requested width of the widget. If <i>pixels</i> is 0, then the with is computed from the contents of the <b>treeview</b> widget. The default is <b>200</b>.</dd> 
<dt><b>-xscrollcommand </b><i>string</i></dt> 
<dd>Specifies the prefix for a command used to communicate with horizontal scrollbars. Whenever the horizontal view in the widget's window changes, the widget will generate a Tcl command by concatenating the scroll command and two numbers. If this option is not specified, then no command will be executed.</dd> 
<dt><b>-xscrollincrement</b> <i>pixels</i></dt> 
<dd>Sets the horizontal scrolling distance. The default is 20 pixels.</dd> 
<dt><b>-yscrollcommand </b><i>string</i></dt> 
<dd>Specifies the prefix for a command used to communicate with vertical scrollbars. Whenever the vertical view in the widget's window changes, the widget will generate a Tcl command by concatenating the scroll command and two numbers. If this option is not specified, then no command will be executed.</dd> 
<dt><b>-yscrollincrement</b> <i>pixels</i></dt> 
<dd>Sets the vertical scrolling distance. The default is 20 pixels.</dd>
</dl> <h2>ENTRY OPTIONS</h2>
<p>Many widget configuration options have counterparts in entries. For example, there is a <b>-closecommand</b> configuration option for both widget itself and for individual entries. Options set at the widget level are global for all entries. If the entry configuration option is set, then it overrides the widget option. This is done to avoid wasting memory by replicated options. Most entries will have redundant options.</p>
<p>There is no resource class or name for entries.</p>
<dl> 
<dt><b>-activeicons </b><i>images</i></dt> 
<dd>Specifies images to be displayed as the entry's icon when it is active. This overrides the global <b>-activeicons</b> configuration option for the specific entry. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-bindtags </b><i>tagList</i></dt> 
<dd>Specifies the binding tags for nodes. <i>TagList</i> is a list of binding tag names. The tags and their order will determine how events are handled for nodes. Each tag in the list matching the current event sequence will have its Tcl command executed. The default value is <b>all</b>.</dd> 
<dt><b>-button </b><i>string</i></dt> 
<dd>Indicates whether a button should be displayed on the left side of the node entry. <i>String</i> can be <b>yes</b>, <b>no</b>, or <b>auto</b>. If <b>auto</b>, then a button is automatically displayed if the node has children. This is the default.</dd> 
<dt><b>-closecommand </b><i>string</i></dt> 
<dd>Specifies a Tcl script to be invoked when the node is closed. This overrides the global <b>-closecommand</b> option for this entry. The default is <b>&quot;&quot;</b>. Percent substitutions are performed on <i>string</i> before it is executed. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-data </b><i>list</i></dt> 
<dd>Initializes or change data fields for the node. <i>List</i> is a list of name-value pairs to be set. Note, this can not be used to unset or forget values for columns, meaning an empty list does nothing. For unsetting use <b>entry unset</b>. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Sets the font for entry row text. This overrides the widget's <b>-font</b> option for this node.</dd> 
<dt><b>-forcetree </b><i>bool</i></dt> 
<dd>Force node to be treated as a tree, even if it has no children. This differs from <i>-button</i> above in that all drawing and querying aspects of the node are treated as a tree. This option is useful primarily for deferring loading until a tree is opened. The default is <b>false</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Sets the text color of the entry label. This overrides the widget's <b>-foreground</b> configuration option. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-height </b><i>num</i></dt> 
<dd>Set height for entry.</dd> 
<dt><b>-hide </b><i>bool</i></dt> 
<dd>Hide the entry.</dd> 
<dt><b>-icons </b><i>images</i></dt> 
<dd>Specifies images to be displayed for the entry's icon. This overrides the global <b>-icons</b> configuration option. <i>Images</i> is a list of two Tk images: the first image is displayed when the node is open, the second when it is closed.</dd> 
<dt><b>-isopen</b> <i>bool</i></dt> 
<dd>Specify if the entries is in the open state. The default is <b>false</b>.</dd> 
<dt><b>-label </b><i>string</i></dt> 
<dd>Sets the text for the entry's displayed label. If set to <b>&quot;&quot;</b>, the label of the tree node is displayed The default is <b>&quot;&quot;</b> (see <b>entry relabel</b>).</dd> 
<dt><b>-opencommand </b><i>string</i></dt> 
<dd>Specifies a Tcl script to be invoked when the entry is opened. This overrides the widget's <b>-opencommand</b> option for this node. The default is <b>&quot;&quot;</b>. Percent substitutions are performed on <i>string</i> before it is executed. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-shadow </b><i>color</i></dt> 
<dd>Set shadow color for text.</dd> 
<dt><b>-state </b><i>value</i></dt> 
<dd>Set the state of the entry where <i>value</i> is one of: <b>normal</b>, <b>active</b>, <b>disabled</b>. The default state is <b>normal</b>. When the state is set to <b>disabled</b>, the text color displays using <b>-disabledforeground</b> and the node ignores any attempted <b>open</b> or <b>close</b>.</dd> 
<dt><b>-style </b><i>stylename</i></dt> 
<dd>Set the style to use for the entry. This will override the column style, just as <i>style set</i> will override an entry style. This is useful mostly for seting bg/fg/font for a row. Other options may or may not do nothing. Note, setting icon in a style will apply to all value columns, but not the tree column.</dd> 
<dt><b>-sublabel </b><i>string</i></dt> 
<dd>Sets the text for the entry's sub-label to be displayed to the right of the nodes <b>-label</b> value. This is rendered using the <b>-substyle</b> style.</dd> 
<dt><b>-underline </b><i>num</i></dt> 
<dd>Character to underline in an entries text label. Default is -1.</dd> 
<dt><b>-userdata </b><i>list</i></dt> 
<dd>Extra space available for storing user data.</dd>
</dl> <h2>BUTTON OPTIONS</h2>
<p>Button configuration options may also be set by the <b>option</b> command. The resource subclass is <b>Button</b>. The resource name is always <b>button</b>.</p> <pre>
option add *TreeView.Button.Foreground white
option add *TreeView.button.Background blue</pre> <p>The following are the configuration options available for buttons.</p>
<dl> 
<dt><b>-activebackground </b><i>color</i></dt> 
<dd>Sets the background color of active buttons. A button is made active when the mouse passes over it or by the <b>button activate</b> operation.</dd> 
<dt><b>-activeforeground </b><i>color</i></dt> 
<dd>Sets the foreground color of active buttons. A button is made active when the mouse passes over it or by the <b>button activate</b> operation.</dd> 
<dt><b>-activeimages </b><i>images</i></dt> 
<dd>Specify images to use for active buttons.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background of the button. The default is <b>white</b>.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the button. The <b>-relief</b> option determines if a border is to be drawn. The default is <b>1</b>.</dd> 
<dt><b>-closerelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect for the closed button. <i>Relief</i> indicates how the button should appear relative to the widget; for example, <b>raised</b> means the button should appear to protrude. The default is <b>solid</b>.</dd> 
<dt><b>-cursor </b><i>cursor</i></dt> 
<dd>Sets the widget's cursor. The default cursor is <b>&quot;&quot;</b>.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Sets the foreground color of buttons. The default is <b>black</b>.</dd> 
<dt><b>-images </b><i>images</i></dt> 
<dd>Specifies images to be displayed for the button. <i>Images</i> is a list of two Tk images: the first image is displayed when the button is open, the second when it is closed. If the <i>images</i> is the empty string, then a plus/minus gadget is drawn. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-openrelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect of the open button. <i>Relief</i> indicates how the button should appear relative to the widget; for example, <b>raised</b> means the button should appear to protrude. The default is <b>flat</b>.</dd> 
<dt><b>-size </b><i>pixels</i></dt> 
<dd>Sets the requested size of the button. The default is <b>0</b>.</dd>
</dl> <h2>STYLE OPTIONS</h2>
<p>Five style types are available: <b>textbox, combobox, checkbox, barbox, windowbox</b>. Autocreated styles are by default of type <b>textbox</b>. A <b>barbox</b> provides progressbars for numeric cell values. The special style <b>windowbox</b> supports embedded subwindows within data cells.</p>
<p>The resource subclass is the name of the style, titlized, ie.</p> <pre>
option add *TreeView.TextBoxStyle.tvBackground white
option add *TreeView.ComboBoxStyle.tvBackground green
option add *TreeView.CheckBoxStyle.tvBackground blue</pre> <p>A default textbox style <i>text</i> comes predefined and is set for each columns <i>-style</i> option. Styles may also be associated with entry-rows and/or cells, as follows:</p>
 <pre>
treeview .t -width 300 -height 200
pack .t -fill both -expand y
 .t col insert end Size Age Weight
 .t style create combobox MyStyle0 -bg red
 .t style create textbox MyStyle1 -bg blue
 .t style create textbox MyStyle2 -bg green
 .t style create textbox MyStyle3 -bg orange
 .t col conf Size -style MyStyle0
 foreach i {Able Baker Charlie} {
  .t insert end $i -data {Size 1 Age 2 Weight 3}
 }
 .t entry conf 2 -style MyStyle2
 .t style set MyStyle3 Weight 3
 .t insert end Empty
 .t conf -emptystyle MyStyle1</pre> 
<p>See also the widget options <i>-altstyle</i>, <i>-emptystyle</i> and <i>-levelstyles</i>. The following are available for all but the windowbox type. Note, some of these options are utilized only in particular contexts:</p>
<dl> 
<dt><b>-activebackground </b><i>color</i></dt> 
<dd>Specifies the active background color of a style. Alias is <b>-activebg</b>.</dd> 
<dt><b>-activeforeground </b><i>color</i></dt> 
<dd>Specifies the active foreground color of a style. Alias is <b>-activefg</b>.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Background color override. Default is empty.</dd> 
<dt><b>-cursor </b><i>cursorname</i></dt> 
<dd>Specifies the cursor of a style. This cursor for the widget when an element is activated.</dd> 
<dt><b>-editopts </b><i>values</i></dt> 
<dd>Cell option name/value pairs for the builtin text edit facilty. These are appended to the columns <b>-editopts</b>. See <b>column -editopts</b>.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd>Sets the font for a style.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Specifies the foreground color of a style. Alias is <b>-fg</b>.</dd> 
<dt><b>-gap </b><i>N</i></dt> 
<dd>Specifies the gap.</dd> 
<dt><b>-hide </b><i>bool</i></dt> 
<dd>Values or subtext having a style with hide on are to be hidden. Columns and entries are unaffected.</dd> 
<dt><b>-highlightbackground </b><i>color</i></dt> 
<dd>Specifies the highlight background color of a style. Alias is <b>-highlightbg</b>.</dd> 
<dt><b>-highlightforeground </b><i>color</i></dt> 
<dd>Specifies the highlight foreground color of a style. Alias is <b>-highlightfg</b>.</dd> 
<dt><b>-icon </b><i>name</i></dt> 
<dd>Specifies the icon.</dd> 
<dt><b>-priority</b> <i>N</i></dt> 
<dd>Specifies a priority for the style. Higher priorities are used for overriding bg/fg/font. The default 0.</dd> 
<dt><b>-readonly</b> <i>bool</i></dt> 
<dd>Disallow editing for a cell whose column has <b>-edit</b> set to true. The default is <b>False</b>.</dd> 
<dt><b>-shadow </b><i>shadow</i></dt> 
<dd>Set shadow.</dd> 
<dt><b>-tile </b><i>img</i></dt> 
<dd>Set tiling.</dd> 
<dt>The following additional configuration options are available for textbox:</dt> 
 
<dt><b>-formatcmd </b><i>scriptcmd</i></dt> 
<dd>Command called to format the displayed key-data value. Percent substitutions are performed on <i>scriptcmd</i> as per <i>find -exec</i>. The called command returns the value to be displayed.</dd> 
<dt><b>-iconside </b><i>N</i></dt> 
<dd>Specifies which side of the text the icon is placed. Default is left.</dd> 
<dt><b>-side </b><i>N</i></dt> 
<dd>Specifies which side of cell to anchor contents. Default is top.</dd> 
<dt>The following additional configuration options are available for combobox:</dt> 
 
<dt><b>-buttonicons </b><i>icons</i></dt> 
<dd>A pair of icons to use for the button icon. The second icon is drawn when <b>style activate</b> is used on a cell (managed automatically by the editing code).</dd> 
<dt><b>-borderwidth </b><i>pixel</i></dt> 
<dd>Size of border.</dd> 
<dt><b>-buttonborderwidth </b><i>pixel</i></dt> 
<dd>Size of buttons border</dd> 
<dt><b>-buttonrelief </b><i>relief</i></dt> 
<dd>Relief of button.</dd> 
<dt><b>-choicecmd </b><i>cmd</i></dt> 
<dd>Command called to get the list of choices for editing, after the following substitutions: <b>%X %Y %C %# %W %%</b>. Used by the library proc <i>blt::tv::EditCell</i> which implements builtin editing.</dd> 
<dt><b>-choicekey </b><i>key</i></dt> 
<dd>Key field to in the current node to get the list of choices from.</dd> 
<dt><b>-choices </b><i>lst</i></dt> 
<dd>A list of choices for editing.</dd> 
<dt>The following additional configuration options are available for checkbox:</dt> 
 
<dt><b>-boxcolor </b><i>color</i></dt> 
<dd>Color of box.</dd> 
<dt><b>-boxsize </b><i>num</i></dt> 
<dd>Size of box.</dd> 
<dt><b>-checkcolor </b><i>color</i></dt> 
<dd>Color of check.</dd> 
<dt><b>-checkicons </b><i>images</i></dt> 
<dd>A pair of icons to use to represent the on/off state instead of drawing a checkbox.</dd> 
<dt><b>-fillcolor </b><i>color</i></dt> 
<dd>Color of fill.</dd> 
<dt><b>-halo </b><i>num</i></dt> 
<dd>Halo around checkbox in which to accept a click. If <i>num</i> is less than zero, accept a click anywhere in the cell. The default is <b>0</b>.</dd> 
<dt><b>-linewidth </b><i>num</i></dt> 
<dd>Line size.</dd> 
<dt><b>-offvalue </b><i>val</i></dt> 
<dd>Value representing off.</dd> 
<dt><b>-onvalue </b><i>val</i></dt> 
<dd>Value representing on.</dd> 
<dt><b>-showvalue </b><i>bool</i></dt> 
<dd>Show value as well..</dd> 
<dt>The following additional configuration options are available for barbox:</dt> 
 
<dt><b>-barbg </b><i>color</i></dt> 
<dd>Color for the background of the bar. Default is the empty string.</dd> 
<dt><b>-boxcolor </b><i>color</i></dt> 
<dd>Color of box around bar.</dd> 
<dt><b>-barfg </b><i>color</i></dt> 
<dd>Color for the foreground of the bar. Default is green.</dd> 
<dt><b>-barheight </b><i>num</i></dt> 
<dd>Height of bar. Default 10.</dd> 
<dt><b>-barwidth </b><i>num</i></dt> 
<dd>Width of bar. Default 80.</dd> 
<dt><b>-filltile </b><i>tile</i></dt> 
<dd>Image to tile-fill bar with.</dd> 
<dt><b>-formatcmd </b><i>scriptcmd</i></dt> 
<dd>Command called to format the displayed value. Percent substitutions are performed on <i>scriptcmd</i> as per <i>find -exec</i>. The called command returns the value to be displayed.</dd> 
<dt><b>-linewidth </b><i>num</i></dt> 
<dd>Width of border around the bar. Default is 1.</dd> 
<dt><b>-maxvalue </b><i>val</i></dt> 
<dd>The maxiumum value. Default is 100.0.</dd> 
<dt><b>-minvalue </b><i>val</i></dt> 
<dd>The miniumum value. Default is 0.0.</dd> 
<dt><b>-showvalue </b><i>bool</i></dt> 
<dd>Show the numeric value.</dd> 
<dt>Only the following configuration options are available with windowbox:</dt> 
 
<dt><b>-minheight </b><i>num</i></dt> 
<dd>Minimum height of window. Window height will be taller if the the entry height is greater than num. Default is 0.</dd> 
<dt><b>-minwidth </b><i>num</i></dt> 
<dd>Minimum width of window. Window width will be wider if the the column width is greater than num. Default is 0.</dd> 
<dt><b>-sticky </b><i>val</i></dt> 
<dd>Stickiness of the window inside the cell, as defined by the <b>grid</b> command. The default value is <b>w</b>.</dd> 
<dt><b>-windowcmd </b><i>string</i></dt> 
<dd>Command invoked to return window path. Percent substitutions are performed on <i>string</i> before it is executed. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%p</b></dt> 
<dd>The name of the node.</dd> 
<dt><b>%P</b></dt> 
<dd>The full pathname of the node.</dd> 
<dt><b>%#</b></dt> 
<dd>The id of the node.</dd> 
<dt><b>%C</b></dt> 
<dd>The column identifier.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <h2>COLUMN OPTIONS</h2>
<p>Column configuration options may also be set by the <b>option</b> command. The resource subclass is <b>Column</b>. The resource name is the name of the column.</p> <pre>
option add *TreeView.Column.Foreground white
option add *TreeView.treeView.Background blue</pre> <p>The following configuration options are available for columns.</p>
<dl> 
<dt><b>-activetitlebackground </b><i>color</i></dt> 
<dd>Active title background color.</dd> 
<dt><b>-activetitleforeground </b><i>color</i></dt> 
<dd>Active title foreground color.</dd> 
<dt><b>-autowidth </b><i>value</i></dt> 
<dd>If the maximum width of a column exceeds the given value, then the column width uses this value instead <b>-width</b>. When value is zero or <b>-width</b> is non-zero, has no effect. Allows setting a default column width limit, while still permitting the user to manually resize larger (unlike <b>-max</b>). The default value is 0.</dd> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background color of the column. This overrides the widget's <b>-background</b> option. The default is <b>white</b>.</dd> 
<dt><b>-bindtags </b><i>string</i></dt> 
<dd>Set binding tags for column.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border of the column. The <b>-relief</b> option determines if a border is to be drawn. The default is <b>0</b>.</dd> 
<dt><b>-colorpattern </b><i>patcolors</i></dt> 
<dd>Alter foreground color based on a string match against the cell data value. Pattern/color pairs are specified in <i>patcolors</i>. If the pattern matches, then color becomes the foreground of the data cell. This provides a low-overhead way to display different colors depending only on the form of data.</dd> 
<dt><b>-colorregexp </b><i>patcolors</i></dt> 
<dd>Does the same thing as <b>-colorpattern</b>, except uses regexp instead, and has a lower priority.</dd> 
<dt><b>-command </b><i>string</i></dt> 
<dd>Set command for use by <b>invoke</b>. This is called everytime the column is selected. For example, sortable columns can be enabled by a setting this to <i>{blt::tv::SortColumn %W %C}</i>, or sort tree children of with <i>{blt::tv::SortTree %W %C}</i>. Note that SortColumn can temporarily change the treeview mode to -flat. The following substitutions are valid:</dd>
</dl> <dl> 
<dt><b>%W</b></dt> 
<dd>The pathname of the widget.</dd> 
<dt><b>%C</b></dt> 
<dd>The column identifier.</dd> 
<dt><b>%%</b></dt> 
<dd>Translates to a single percent.</dd>
</dl> <dl> 
<dt><b>-edit </b><i>num</i></dt> 
<dd>Indicates if the column's data fields can be edited via the builtin editing facility. If <i>num</i> is True the data fields in the column can be edited. The default is <b>False</b>.</dd> 
<dt><b>-editopts </b><i>values</i></dt> 
<dd>Sub-option pair settings for the builtin text edit facilty implemented by <i>::blt::tv::EditCol</i>. Note, these are used only for cells with a style type of <b>textbox</b> and <b>combobox</b>. Following is partial documentation of the fBtextbox (or see <i>::blt::tv::EditCol</i> <i>$blt_library/treeview.tcl</i>).</dd>
</dl> <dl> 
<dt><i>-allowtypes type</i></dt> 
<dd>List of types to allow text editing for, or <b>*</b> for all. The default is <b>textbox</b>.</dd> 
<dt><i>-autonl bool</i></dt> 
<dd>Automatically use either an entry, spinbox or text as appropriate. The default is to use an entry widget. Text containing newlines will use a text widget. A column with combobox style where -choices or -choicecmd is set will use a spinbox.</dd> 
<dt><i>-choices list</i></dt> 
<dd>List of choices for spinbox/combo.</dd> 
<dt><i>-conf values</i></dt> 
<dd>Options to pass directly to the widget.</dd> 
<dt><i>-embed bool</i></dt> 
<dd>When True the edit window is managed internally via an embedded windowbox style. When false <b>place</b> is used to manage the window. The default is <i>False</i>. An embedded window has advantages but will result in a re-layout at the begin and end of editing. Note: place is always used for the tree column.</dd> 
<dt><i>-endcmd cmd</i></dt> 
<dd>Command to call at end of edit, after the new value is set. If a percent is found, command substitution occurs, otherwise the call appends 5 arguments: <i>widget data olddata ind col</i>.</dd> 
<dt><i>-leafs bool</i></dt> 
<dd>Limit editing to leafs only. Default is <i>false</i>.</dd> 
<dt><i>-nlkeys opt</i></dt> 
<dd>Keys for inserting newline in multiline edits. The default value is: <b>&lt;Control-r&gt; &lt;Shift-Return&gt;</b>.</dd> 
<dt><i>-nottnull bool</i></dt> 
<dd>Do not edit empty fields that have not had data assigned to them. Default is <i>false</i>.</dd> 
<dt><i>-optscmd cmd</i></dt> 
<dd>Command called to get options. Called with 3 args: widget ind col. Returns name/value pairs which are additional options as accepted by <i>-editopts</i>. To indicate that a cell is non-editable, return <b>{-readonly True}</b>.</dd> 
<dt><i>-readonly bool</i></dt> 
<dd>Cell is readonly. Do not edit.</dd> 
<dt><i>-sel bool</i></dt> 
<dd>Value is initially selected in edit window. Default is <i>true</i>.</dd> 
<dt><i>-startcmd cmd</i></dt> 
<dd>Command to call at start of edit. If a percent is found, command substitution occurs, otherwise the 3 arguments are appended: widget ind col.</dd> 
<dt><i>-tab opts</i></dt> 
<dd>Setup a bind for Tab in the edit window (bool or args passed to TabMove).</dd> 
<dt><i>-titles bool</i></dt> 
<dd>Enable editing of the title label. Default is <i>false</i>.</dd> 
<dt><i>-treelabel bool</i></dt> 
<dd>Edit -tree cmd label rather than treeview label. Default is <b>true</b>.</dd> 
<dt><i>-type bool</i></dt> 
<dd>A basic wize type eg. bool, int, choice</dd> 
<dt><i>-typecol column</i></dt> 
<dd>Column/key to get -type from.</dd> 
<dt><i>-vcmd cmd</i></dt> 
<dd>Command to override the columns <b>-validatecmd</b>.</dd> 
<dt><i>-widget wid</i></dt> 
<dd>The widget to use. Builtin support types are: <i>spinbox, text, entry</i>. The default is <i>entry</i>.</dd> 
<dt><i>-withtag tag</i></dt> 
<dd>Edit only if has tag.</dd> 
<dt><i>-withouttag tag</i></dt> 
<dd>Edit only if does not have tag.</dd> 
<dt><i>-wrap value</i></dt> 
<dd>Setting for wrap mode when edit window is a text widget. Default is <i>none</i>.</dd>
</dl><p>For more generalized control of editing, bind to the &lt;&lt;TreeViewEditStart/End&gt;&gt; virtual events.</p><dl> 
<dt><b>-font </b><i>font</i></dt> 
<dd>Sets the font for the column. Currently, should not be mixed this with and a <b>-style</b> a font for the column.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd>Sets the text color the column.</dd> 
<dt><b>-fillcmd </b><i>scriptcmd</i></dt> 
<dd>Demand load data into unset values, just prior to display. The call occurs the first time each entry is displayed in the column. Only cells not having a value/label set are updated. Before calling, the id is appended. The new value should be returned. For tree columns the result is used to set the entry label, otherwise it sets a data cell value. If an error is raised, the value is set to the empty string. <p>Here is an example that loads a large tree. It demonstrates that only the first dozen or so are update initially, and more as you scroll. A practical example might load data from a database.</p> </dd>
</dl> <pre>
  set t [tree create]
  $t create -num 10000
  pack [treeview .t -tree $t]
  proc FillLabel {id} { puts &quot;L$id&quot;; return L$id }
  proc FillData {id} { return D$id }
  .t col conf #0 -fillcmd FillLabel
  .t col insert end A -fillcmd FillData</pre> 
<dl> 
<dt><b>-hide </b><i>boolean</i></dt> 
<dd>If <i>boolean</i> is true, the column is not displayed. The default is <b>no</b>.</dd> 
<dt><b>-justify </b><i>justify</i></dt> 
<dd>Specifies how the column data fields text should be justified within the column. This matters only when the column is wider than the data field to be display. <i>Justify</i> must be <b>left</b>, <b>right</b>, or <b>center</b>. The default is <b>center</b>.</dd> 
<dt><b>-max </b><i>size</i></dt> 
<dd>Maximum size for column.</dd> 
<dt><b>-min </b><i>size</i></dt> 
<dd>Minimum size for column.</dd> 
<dt><b>-pad </b><i>pad</i></dt> 
<dd>Specifies how much padding for the left and right sides of the column. <i>Pad</i> is a list of one or two screen distances. If <i>pad</i> has two elements, the left side of the column is padded by the first distance and the right side by the second. If <i>pad</i> has just one distance, both the left and right sides are padded evenly. The default is <b>2</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect of the column. <i>Relief</i> specifies how the column should appear relative to the widget; for example, <b>raised</b> means the column should appear to protrude. The default is <b>flat</b>.</dd> 
<dt><b>-ruledashes </b><i>value</i></dt> 
<dd>Set resize rule is dashed.</dd> 
<dt><b>-scrolltile </b><i>bool</i></dt> 
<dd>Tile image scrolls.</dd> 
<dt><b>-sortaltcolumns </b><i>list</i></dt> 
<dd>List of alternate columns sort can use when cell values are equal. It is an error to include the current or tree column.</dd> 
<dt><b>-sortcommand </b><i>script</i></dt> 
<dd>Command to actually compare entries during sort.</dd> 
<dt><b>-sortmode </b><i>mode</i></dt> 
<dd>Used by scripts to set -mode for sort command (eg. blt::tv::SortColumn).</dd> 
<dt><b>-state </b><i>state</i></dt> 
<dd>Sets the state of the column. If <i>state</i> is <b>disable</b> then the column title can not be activated nor invoked. The default is <b>normal</b>.</dd> 
<dt><b>-style </b><i>stylename</i></dt> 
<dd>Set the style to use for column.</dd> 
<dt><b>-tile </b><i>image</i></dt> 
<dd>Image to tile column with.</dd> 
<dt><b>-title </b><i>string</i></dt> 
<dd>Sets the title for the column. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-titlearrow </b><i>value</i></dt> 
<dd>Forces an arrow to be drawn in the title. The <i>value</i> is one of: <b>left right up down none</b> and defaults to <b>none</b>. This is used when implementing custom sorts as the indicator.</dd> 
<dt><b>-titlebackground </b><i>color</i></dt> 
<dd>Background for title.</dd> 
<dt><b>-titleborderwidth </b><i>size</i></dt> 
<dd>Border size.</dd> 
<dt><b>-titlefont </b><i>font</i></dt> 
<dd>Font for column title.</dd> 
<dt><b>-titlejustify </b><i>just</i></dt> 
<dd>Side to place title.</dd> 
<dt><b>-titleforeground </b><i>color</i></dt> 
<dd>Sets the foreground color of the column title. The default is <b>black</b>.</dd> 
<dt><b>-titlerelief </b><i>relief</i></dt> 
<dd>Relief for title.</dd> 
<dt><b>-titleshadow </b><i>color</i></dt> 
<dd>Sets the color of the drop shadow of the column title. The default is <b>&quot;&quot;</b>.</dd> 
<dt><b>-titlestyle </b><i>style</i></dt> 
<dd>A style to use for titles.</dd> 
<dt><b>-width </b><i>num</i></dt> 
<dd>The user requested width for the column.</dd> 
<dt><b>-underline </b><i>num</i></dt> 
<dd>Character to underline in column title text. Default is -1.</dd> 
<dt><b>-validatecmd </b><i>command</i></dt> 
<dd>This option provides a command for validating or post processing edits from the builtin column edit feature (enabled with <i>col conf -edit 1</i>). If a percent is found, command substitution occurs, otherwise 5 arguments are appended: <i>widget data olddata ind col</i>. The called command should return <i>newvalue</i>, possibly with modifications. To revert to the original value, just return <i>$oldvalue</i> To continue editing, use <b>return -code return</b></dd>
</dl><dl> 
<dt><b>-weight </b><i>float</i></dt> 
<dd>Weighting to apply extra space.</dd> 
<dt><b>-width </b><i>pixels</i></dt> 
<dd>Sets the requested width of the column. This overrides the computed with of the column. If <i>pixels</i> is 0, the width is computed as from the contents of the column. The default is <b>0</b>.</dd>
</dl> <h2>EMBEDDED WINDOWS</h2>
<p>Embedded windows is supported for columns or cells via the special style type <b>windowbox</b>. If <i>-windowcmd</i> is not being used, the cell data is assumed to contain the widget name, or tail part of a widget name. If the data does not provide a valid window it is silently ignored and nothing is displayed. If multiple cells try to display the same widget simultaneously, only the first one appears. The normal Tk slave window rules apply (ie. must be child of the parent).</p>
 <h2>OLD TEXT EDITING OPTIONS</h2>
<p><b>SECTION OBSOLETE</b>.</p>
<p>This section is obsolete and has been replaced with builtin editing using a Tk entry widget. See <b>TREEVIEW EDITING</b> above.</p>
<p>Text edit window configuration options may also be set by the Tk <b>option</b> command. The resource class is <b>TreeViewEditor</b>. The resource name is always <b>edit</b>.</p> <pre>
option add *TreeViewEditor.Foreground white
option add *edit.Background blue</pre> <p>The following are the configuration options available for the text editing window.</p>
<dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd>Sets the background of the text edit window. The default is <b>white</b>.</dd> 
<dt><b>-borderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the edit window. The <b>-relief</b> option determines if a border is to be drawn. The default is <b>1</b>.</dd> 
<dt><b>-exportselection </b><i>boolean</i></dt> 
<dd>Indicates if the text selection is exported. If the edit window is exporting its selection then it will observe the standard X11 protocols for handling the selection. Selections are available as type <b>STRING</b>. The default is <b>no</b>.</dd> 
<dt><b>-relief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect of the edit window. <i>Relief</i> indicates how the background should appear relative to the edit window; for example, <b>raised</b> means the background should appear to protrude. The default is <b>solid</b>.</dd> 
<dt><b>-selectbackground </b><i>color</i></dt> 
<dd>Sets the background of the selected text in the edit window. The default is <b>white</b>.</dd> 
<dt><b>-selectborderwidth </b><i>pixels</i></dt> 
<dd>Sets the width of the 3-D border around the selected text in the edit window. The <b>-selectrelief</b> option determines if a border is to be drawn. The default is <b>1</b>.</dd> 
<dt><b>-selectforeground </b><i>color</i></dt> 
<dd>Sets the foreground of the selected text in the edit window. The default is <b>white</b>.</dd> 
<dt><b>-selectrelief </b><i>relief</i></dt> 
<dd>Specifies the 3-D effect of the selected text in the edit window. <i>Relief</i> indicates how the text should appear relative to the edit window; for example, <b>raised</b> means the text should appear to protrude. The default is <b>flat</b>.</dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>Tk automatically creates class bindings for treeviews that give them Motif-like behavior. Much of the behavior of a <b>treeview</b> widget is determined by its <b>-selectmode</b> option, which selects one of two ways of dealing with the selection.</p>
<p>If the selection mode is <b>single</b>, only one node can be selected at a time. Clicking button 1 on an node selects it and deselects any other selected item.</p>
<p>If the selection mode is <b>multiple</b>, any number of entries may be selected at once, including discontiguous ranges. Clicking Control-Button-1 on a node entry toggles its selection state without affecting any other entries. Pressing Shift-Button-1 on a node entry selects it, extends the selection.</p>
<dl> 
<dt>[0]</dt> 
<dd>The virtual event &lt;&lt;TreeViewFocusEvent&gt;&gt; is generated for each keyboard and mouse initiated change in focus. It is up to the user to determine if the focus actually changed.</dd> 
<dt>[1]</dt> 
<dd>In <b>extended</b> mode, the selected range can be adjusted by pressing button 1 with the Shift key down: this modifies the selection to consist of the entries between the anchor and the entry under the mouse, inclusive. The un-anchored end of this new selection can also be dragged with the button down.</dd> 
<dt>[2]</dt> 
<dd>In <b>extended</b> mode, pressing button 1 with the Control key down starts a toggle operation: the anchor is set to the entry under the mouse, and its selection state is reversed. The selection state of other entries isn't changed. If the mouse is dragged with button 1 down, then the selection state of all entries between the anchor and the entry under the mouse is set to match that of the anchor entry; the selection state of all other entries remains what it was before the toggle operation began.</dd> 
<dt>[3]</dt> 
<dd>If the mouse leaves the treeview window with button 1 down, the window scrolls away from the mouse, making information visible that used to be off-screen on the side of the mouse. The scrolling continues until the mouse re-enters the window, the button is released, or the end of the hierarchy is reached.</dd> 
<dt>[4]</dt> 
<dd>Mouse button 2 may be used for scanning. If it is pressed and dragged over the <b>treeview</b> widget, the contents of the hierarchy drag at high speed in the direction the mouse moves.</dd> 
<dt>[5]</dt> 
<dd>If the Up or Down key is pressed, the location cursor (active entry) moves up or down one entry, as does Control-p and Control-n. If the selection mode is <b>browse</b> or <b>extended</b> then the new active entry is also selected and all other entries are deselected. In <b>extended</b> mode the new active entry becomes the selection anchor.</dd> 
<dt>[6]</dt> 
<dd>In <b>extended</b> mode, Shift-Up and Shift-Down move the location cursor (active entry) up or down one entry and also extend the selection to that entry in a fashion similar to dragging with mouse button 1.</dd> 
<dt>[7]</dt> 
<dd>The Left and Right keys scroll the <b>treeview</b> widget view left and right by the width of the character <b>0</b>. Control-Left and Control-Right scroll the <b>treeview</b> widget view left and right by the width of the window.</dd> 
<dt>[8]</dt> 
<dd>The Prior and Next keys scroll the <b>treeview</b> widget view up and down by one page (the height of the window), as does Control-u and Control-d.</dd> 
<dt>[9]</dt> 
<dd>The Home and End keys scroll the <b>treeview</b> widget horizontally to the left and right edges, respectively.</dd> 
<dt>[10]</dt> 
<dd>Control-Home sets the location cursor to the first entry, selects that entry, and deselects everything else in the widget.</dd> 
<dt>[11]</dt> 
<dd>Control-End sets the location cursor to the last entry, selects that entry, and deselects everything else in the widget.</dd> 
<dt>[12]</dt> 
<dd>In <b>extended</b> mode, Control-Shift-Home extends the selection to the first entry and Control-Shift-End extends the selection to the last entry.</dd> 
<dt>[13]</dt> 
<dd>In <b>multiple</b> mode, Control-Shift-Home moves the location cursor to the first entry and Control-Shift-End moves the location cursor to the last entry.</dd> 
<dt>[14]</dt> 
<dd>The space and Select keys make a selection at the location cursor (active entry) just as if mouse button 1 had been pressed over this entry.</dd> 
<dt>[15]</dt> 
<dd>In <b>extended</b> mode, Control-Shift-space and Shift-Select extend the selection to the active entry just as if button 1 had been pressed with the Shift key down.</dd> 
<dt>[16]</dt> 
<dd>In <b>extended</b> mode, the Escape key cancels the most recent selection and restores all the entries in the selected range to their previous selection state.</dd> 
<dt>[17]</dt> 
<dd>Control-slash selects everything in the widget, except in <b>single</b> and <b>browse</b> modes, in which case it selects the active entry and deselects everything else.</dd> 
<dt>[18]</dt> 
<dd>Control-backslash deselects everything in the widget, except in <b>browse</b> mode where it has no effect.</dd> 
<dt>[19]</dt> 
<dd>The F16 key (labelled Copy on many Sun workstations) or Meta-w copies the selection in the widget to the clipboard, if there is a selection.</dd>
</dl>
<p>The behavior of <b>treeview</b> widgets can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> <h3>WIDGET BINDINGS</h3>
<p>In addition to the above behavior, the following additional behavior is defined by the default widget class (TreeView) bindings.</p>
<dl> 
<dt><b>&lt;ButtonPress-2&gt;</b></dt> 
<dd>Starts scanning.</dd> 
<dt><b>&lt;B2-Motion&gt;</b></dt> 
<dd>Adjusts the scan.</dd> 
<dt><b>&lt;ButtonRelease-2&gt;</b></dt> 
<dd>Stops scanning.</dd> 
<dt><b>&lt;B1-Leave&gt;</b></dt> 
<dd>Starts auto-scrolling.</dd> 
<dt><b>&lt;B1-Enter&gt;</b></dt> 
<dd>Starts auto-scrolling</dd> 
<dt><b>&lt;KeyPress-Up&gt;</b></dt> 
<dd>Moves the focus to the previous entry.</dd> 
<dt><b>&lt;KeyPress-Down&gt;</b></dt> 
<dd>Moves the focus to the next entry.</dd> 
<dt><b>&lt;Shift-KeyPress-Up&gt;</b></dt> 
<dd>Moves the focus to the previous sibling.</dd> 
<dt><b>&lt;Shift-KeyPress-Down&gt;</b></dt> 
<dd>Moves the focus to the next sibling.</dd> 
<dt><b>&lt;KeyPress-Prior&gt;</b></dt> 
<dd>Moves the focus to first entry. Closed or hidden entries are ignored.</dd> 
<dt><b>&lt;KeyPress-Next&gt;</b></dt> 
<dd>Move the focus to the last entry. Closed or hidden entries are ignored.</dd> 
<dt><b>&lt;KeyPress-Left&gt;</b></dt> 
<dd>Closes the entry. It is not an error if the entry has no children.</dd> 
<dt><b>&lt;KeyPress-Right&gt;</b></dt> 
<dd>Opens the entry, displaying its children. It is not an error if the entry has no children.</dd> 
<dt><b>&lt;KeyPress-space&gt;</b></dt> 
<dd>In &quot;single&quot; select mode this selects the entry. In &quot;multiple&quot; mode, it toggles the entry (if it was previous selected, it is not deselected).</dd> 
<dt><b>&lt;KeyRelease-space&gt;</b></dt> 
<dd>Turns off select mode.</dd> 
<dt><b>&lt;KeyPress-Return&gt;</b></dt> 
<dd>Sets the focus to the current entry.</dd> 
<dt><b>&lt;KeyRelease-Return&gt;</b></dt> 
<dd>Turns off select mode.</dd> 
<dt><b>&lt;KeyPress&gt;</b></dt> 
<dd>Moves to the next entry whose label starts with the letter typed.</dd> 
<dt><b>&lt;KeyPress-Home&gt;</b></dt> 
<dd>Moves the focus to first entry. Closed or hidden entries are ignored.</dd> 
<dt><b>&lt;KeyPress-End&gt;</b></dt> 
<dd>Move the focus to the last entry. Closed or hidden entries are ignored.</dd> 
<dt><b>&lt;Control-a&gt;</b></dt> 
<dd>Move to parent of current entry.</dd> 
<dt><b>&lt;Control-o&gt;</b></dt> 
<dd>Open current entry.</dd> 
<dt><b>&lt;Control-Shift-O&gt;</b></dt> 
<dd>Open current entry recursively.</dd> 
<dt><b>&lt;Double-ButtonRelease-1&gt;</b></dt> 
<dd>Edit cell.</dd> 
<dt><b>&lt;Alt-Double-ButtonRelease-1&gt;</b></dt> 
<dd>Edit cell.</dd> 
<dt><b>&lt;Control-KeyPress-minus&gt;</b></dt> 
<dd>Close parent of current entry.</dd> 
<dt><b>&lt;Control-F1&gt;</b></dt> 
<dd>Opens all tree nodes.</dd> 
<dt><b>&lt;Control-F2&gt;</b></dt> 
<dd>Closes all tree nodes (except root).</dd> 
<dt><b>&lt;Control-F3&gt;</b></dt> 
<dd>Toggle flat mode.</dd> 
<dt><b>&lt;Control-F4&gt;</b></dt> 
<dd>Reset all column widths back to 0 allowing autosizing.</dd> 
<dt><b>&lt;Control-Shift-O&gt;</b></dt> 
<dd>Open focus tree node recursively.</dd> 
<dt><b>&lt;Control-Shift-C&gt;</b></dt> 
<dd>Close focus tree node recursively.</dd>
</dl> <h3>BUTTON BINDINGS</h3>
<p>Buttons have bindings. There are associated with the &quot;all&quot; bindtag (see the entry's -bindtag option). You can use the <b>bind</b> operation to change them.</p>
<dl> 
<dt><b>&lt;Enter&gt;</b></dt> 
<dd>Highlights the button of the current entry.</dd> 
<dt><b>&lt;Leave&gt;</b></dt> 
<dd>Returns the button back to its normal state.</dd> 
<dt><b>&lt;ButtonRelease-1&gt;</b></dt> 
<dd>Adjust the view so that the current entry is visible.</dd>
</dl> <h3>ENTRY BINDINGS</h3>
<p>Entries have default bindings. There are associated with the &quot;all&quot; bindtag (see the entry's -bindtag option). You can use the <b>bind</b> operation to modify them.</p>
<dl> 
<dt><b>&lt;Enter&gt;</b></dt> 
<dd>Highlights the current entry.</dd> 
<dt><b>&lt;Leave&gt;</b></dt> 
<dd>Returns the entry back to its normal state.</dd> 
<dt><b>&lt;ButtonPress-1&gt;</b></dt> 
<dd>Sets the selection anchor the current entry.</dd> 
<dt><b>&lt;Double-ButtonPress-1&gt;</b></dt> 
<dd>Toggles the selection of the current entry.</dd> 
<dt><b>&lt;B1-Motion&gt;</b></dt> 
<dd>For &quot;multiple&quot; mode only. Saves the current location of the pointer for auto-scrolling. Resets the selection mark.</dd> 
<dt><b>&lt;ButtonRelease-1&gt;</b></dt> 
<dd>For &quot;multiple&quot; mode only. Sets the selection anchor to the current entry.</dd> 
<dt><b>&lt;Shift-ButtonPress-1&gt;</b></dt> 
<dd>For &quot;multiple&quot; mode only. Extends the selection.</dd> 
<dt><b>&lt;Shift-Double-ButtonPress-1&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd> 
<dt><b>&lt;Shift-B1-Motion&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd> 
<dt><b>&lt;Shift-ButtonRelease-1&gt;</b></dt> 
<dd>Stop auto-scrolling.</dd> 
<dt><b>&lt;Control-ButtonPress-1&gt;</b></dt> 
<dd>For &quot;multiple&quot; mode only. Toggles and extends the selection.</dd> 
<dt><b>&lt;Control-Double-ButtonPress-1&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd> 
<dt><b>&lt;Control-B1-Motion&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd> 
<dt><b>&lt;Control-ButtonRelease-1&gt;</b></dt> 
<dd>Stops auto-scrolling.</dd> 
<dt><b>&lt;Control-Shift-ButtonPress-1&gt;</b></dt> 
<dd>???</dd> 
<dt><b>&lt;Control-Shift-Double-ButtonPress-1&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd> 
<dt><b>&lt;Control-Shift-B1-Motion&gt;</b></dt> 
<dd>Place holder. Does nothing.</dd>
</dl> <h3>COLUMN BINDINGS</h3>
<p>Columns have bindings too. They are associated with the column's &quot;all&quot; bindtag (see the column -bindtag option). You can use the <b>column bind</b> operation to change them.</p>
<dl> 
<dt><b>&lt;Enter&gt;</b></dt> 
<dd>Highlights the current column title.</dd> 
<dt><b>&lt;Leave&gt;</b></dt> 
<dd>Returns the column back to its normal state.</dd> 
<dt><b>&lt;ButtonRelease-1&gt;</b></dt> 
<dd>Invokes the command (see the column's -command option) if one if specified.</dd>
</dl> <h3>COLUMN RULE BINDINGS</h3>
<p>These are bindings associated with the tag <b>Rule</b>.</p>
<dl> 
<dt><b>&lt;Enter&gt;</b></dt> 
<dd>Highlights the current and activates the ruler.</dd> 
<dt><b>&lt;Leave&gt;</b></dt> 
<dd>Returns the column back to its normal state. Deactivates the ruler.</dd> 
<dt><b>&lt;ButtonPress-1&gt;</b></dt> 
<dd>Sets the resize anchor for the column.</dd> 
<dt><b>&lt;B1-Motion&gt;</b></dt> 
<dd>Sets the resize mark for the column.</dd> 
<dt><b>&lt;ButtonRelease-1&gt;</b></dt> 
<dd>Adjust the size of the column, based upon the resize anchor and mark positions.</dd>
</dl> <h2>QUICKSTART</h2>
<p>TreeFill is a utility function to simplify tree data loading from a human-readable string. The string uses line indentation to indicate tree depth. The indentation is in multiples of 4 spaces, relative to the first line. eg.</p> <pre>
 pack [treeview .t]
 .t column insert end X Y Z
 blt::tv::TreeFill .t {
     A 1 2 3
     B 4 5 6
         x 7 8 9
         y 10 11 12
             a 1 2 &quot;Level a&quot;
             b 1 2 &quot;Level b&quot;
     C 1 2 3
 }
 .t open -trees all
 .t entry conf 0-&gt;B-&gt;y-&gt;a -state disabled</pre> <p>Any column names not defined are generated. To load a table instead of a tree, simply set the -flat option first. eg.</p> <pre>
 pack [treeview .t -flat 1]
 .t column conf #0 -hide 1
 .t column insert end Name Age Sex
 blt::tv::TreeFill .t {
     &quot;Tom Brown&quot; 9 M
     &quot;Mike Small&quot; 8 M
     &quot;Tina Baker&quot; 7 F
 }</pre>  <h2>EXAMPLE</h2>
<p>The <b>treeview</b> command creates a new widget.</p> <pre>
treeview .t -bg white</pre> <p>A new Tcl command <b>.t</b> is also created. This command can be used to query and modify the <b>treeview</b> widget. For example, to change the background color of the table to &quot;green&quot;, you use the new command and the widget's <b>configure</b> operation.</p> <pre>
# Change the background color.
.t configure -background &quot;green&quot;</pre> <p>By default, the <b>treeview</b> widget will automatically create a new tree object to contain the data. The name of the new tree is the pathname of the widget. Above, the new tree object name is &quot;.t&quot;. But you can use the <b>-tree</b> option to specify the name of another tree.</p> <pre>
# View the tree &quot;myTree&quot;.
.t configure -tree &quot;myTree&quot;</pre> <p>When a new tree is created, it contains only a root node. The node is automatically opened. The id of the root node is always <b>0</b> (you can use also use the special id <b>root</b>). The <b>insert</b> operation lets you insert one or more new entries into the tree. The last argument is the node's <i>pathname</i>.</p> <pre>
# Create a new entry named &quot;myEntry&quot;
set id [.t insert end &quot;myEntry&quot;]</pre> <p>This appends a new node named &quot;myEntry&quot;. It will positioned as the last child of the root of the tree (using the position &quot;end&quot;). You can supply another position to order the node within its siblings.</p> <pre>
# Prepend &quot;fred&quot;.
set id [.t insert 0 &quot;fred&quot;]</pre> <p>Entry names do not need to be unique. By default, the node's label is its name. To supply a different text label, add the <b>-label</b> option.</p> <pre>
# Create a new node named &quot;fred&quot;
set id [.t insert end &quot;fred&quot; -label &quot;Fred Flintstone&quot;]</pre> <p>The <b>insert</b> operation returns the id of the new node. You can also use the <b>index</b> operation to get this information.</p> <pre>
# Get the id of &quot;fred&quot;
.t index &quot;fred&quot;</pre> <p>To insert a node somewhere other than root, use the <b>-at</b> switch. It takes the id of the node where the new child will be added.</p> <pre>
# Create a new node &quot;barney&quot; in &quot;fred&quot;.
.t insert end &quot;barney&quot; -at $id</pre> <p>A pathname describes the path to an entry in the hierarchy. It's a list of entry names that compose the path in the tree. Therefore, you can also add &quot;barney&quot; to &quot;fred&quot; as follows.</p> <pre>
# Create a new sub-entry of &quot;fred&quot;
.t insert end &quot;fred barney&quot; </pre> <p>Every name in the list is ancestor of the next. All ancestors must already exist. That means that an entry &quot;fred&quot; is an ancestor of &quot;barney&quot; and must already exist. But you can use the <b>-autocreate</b> configuration option to force the creation of ancestor nodes.</p> <pre>
# Force the creation of ancestors.
.t configure -autocreate yes 
.t insert end &quot;fred barney wilma betty&quot; </pre> <p>Sometimes the pathname is already separated by a character sequence rather than formed as a list. A file name is a good example of this. You can use the <b>-separator</b> option to specify a separator string to split the path into its components. Each pathname inserted is automatically split using the separator string as a separator. Multiple separators are treated as one.</p> <pre>
.t configure -separator /
.t insert end &quot;/usr/local/tcl/bin&quot; </pre> <p>If the path is prefixed by extraneous characters, you can automatically trim it off using the <b>-trim</b> option. It removed the string from the path before it is parsed.</p> <pre>
.t configure -trim C:/windows -separator /
.t insert end &quot;C:/window/system&quot; </pre> 
<p>You can delete entries with the <b>delete</b> operation. It takes one or more tags of ids as its argument. It deletes the entry and all its children.</p> <pre>
.t delete $id</pre> <p>Entries have several configuration options. They control the appearance of the entry's icon and label. We have already seen the <b>-label</b> option that sets the entry's text label. The <b>entry configure</b> operation lets you set or modify an entry's configuration options.</p> <pre>
.t entry configure $id -color red -font fixed</pre> <p>You can hide an entry and its children using the <b>-hide</b> option.</p> <pre>
.t entry configure $id -hide yes</pre> <p>More that one entry can be configured at once. All entries specified are configured with the same options.</p> <pre>
.t entry configure $i1 $i2 $i3 $i4 -color brown 
# or ...
.t entry configure [list $i1 $i2 $i3 $i4] -color brown </pre> <p>An icon is displayed for each entry. It's a Tk image drawn to the left of the label. You can set the icon with the entry's <b>-icons</b> option. It takes a list of two image names: one to represent the open entry, another when it is closed.</p> <pre>
set im1 [image create photo -file openfolder.gif]
set im2 [image create photo -file closefolder.gif]
.t entry configure $id -icons &quot;$im1 $im2&quot;</pre> <p>If <b>-icons</b> is set to the empty string, no icons are display.</p>
<p>If an entry has children, a button is displayed to the left of the icon. Clicking the mouse on this button opens or closes the sub-hierarchy. The button is normally a <b>+</b> or <b>-</b> symbol, but can be configured in a variety of ways using the <b>button</b> <b>configure</b> operation. For example, the <b>+</b> and <b>-</b> symbols can be replaced with Tk images.</p> <pre>
set im1 [image create photo -file closefolder.gif]
set im2 [image create photo -file downarrow.gif]
.t button configure $id -images &quot;$im1 $im2&quot; \
    -openrelief raised -closerelief raised</pre> <p>Entries can contain an arbitrary number of <i>data fields</i>. Data fields are name-value pairs. Both the value and name are strings. The entry's <b>-data</b> option lets you set data fields.</p> <pre>
.t entry configure $id -data {mode 0666 group users}</pre> <p>The <b>-data</b> takes a list of name-value pairs.</p>
<p>You can display these data fields as <i>columns</i> in the <b>treeview</b> widget. You can create and configure columns with the <b>column</b> operation. For example, to add a new column to the widget, use the <b>column insert</b> operation. The last argument is the name of the data field that you want to display.</p> <pre>
.t column insert end &quot;mode&quot;</pre> <p>The column title is displayed at the top of the column. By default, it's is the field name. You can override this using the column's <b>-title</b> option.</p> <pre>
.t column insert end &quot;mode&quot; -title &quot;File Permissions&quot;</pre> <p>Columns have several configuration options. The <b>column</b> <b>configure</b> operation lets you query or modify column options.</p> <pre>
.t column configure &quot;mode&quot; -justify left</pre> <p>The <b>-justify</b> option says how the data is justified within in the column. The <b>-hide</b> option indicates whether the column is displayed.</p> <pre>
.t column configure &quot;mode&quot; -hide yes</pre> <p>Entries can be selected by clicking on the mouse. Selected entries are drawn using the colors specified by the <b>-selectforeground</b> and <b>-selectbackground</b> configuration options. The selection itself is managed by the <b>selection</b> operation.</p> <pre>
# Clear all selections
.t selection clear 0 end
# Select the root node
.t selection set 0 </pre> <p>The <b>curselection</b> operation returns a list of ids of all the selected entries.</p> <pre>
set ids [.t curselection]</pre> <p>You can use the <b>get</b> operation to convert the ids to their pathnames.</p> <pre>
set names [eval .t get -full $ids]</pre> <p>If a treeview is exporting its selection (using the <b>-exportselection</b> option), then it will observe the standard X11 protocols for handling the selection. Treeview selections are available as type <b>STRING</b>; the value of the selection will be the pathnames of the selected entries, separated by newlines.</p>
<p>The <b>treeview</b> supports two modes of selection: <b>single</b> and <b>multiple</b>. In single select mode, only one entry can be selected at a time, while multiple select mode allows several entries to be selected. The mode is set by the widget's <b>-selectmode</b> option.</p> <pre>
.t configure -selectmode &quot;multiple&quot;</pre> <p>You can be notified when the list of selected entries changes. The widget's <b>-selectcommand</b> specifies a Tcl procedure that is called whenever the selection changes.</p> <pre>
proc SelectNotify { widget } {
   set ids [$widget curselection]
}
.t configure -selectcommand &quot;SelectNotify .t&quot;</pre> <p>The widget supports the standard Tk scrolling and scanning operations. The <b>treeview</b> can be both horizontally and vertically. You can attach scrollbars to the <b>treeview</b> the same way as the listbox or canvas widgets.</p> <pre>
scrollbar .xbar -orient horizontal -command &quot;.t xview&quot;
scrollbar .ybar -orient vertical -command &quot;.t yview&quot;
.t configure -xscrollcommand &quot;.xbar set&quot; \
    -yscrollcommand &quot;.ybar set&quot;</pre> <p>Entries can be programmatically opened or closed using the <b>open</b> and <b>close</b> operations respectively.</p> <pre>
.t open $id
.t close $id</pre> <p>When an entry is opened, a Tcl procedure can be automatically invoked. The <b>-opencommand</b> option specifies this procedure. This procedure can lazily insert entries as needed.</p> <pre>
proc AddEntries { dir } {
   eval .t insert end [glob -nocomplain $dir/*] 
}
.t configure -opencommand &quot;AddEntries %P&quot;</pre> <p>Now when an entry is opened, the procedure <b>AddEntries</b> is called and adds children to the entry. Before the command is invoked, special &quot;%&quot; substitutions (like <b>bind</b>) are performed. Above, <b>%P</b> is translated to the pathname of the entry.</p>
<p>The same feature exists when an entry is closed. The <b>-closecommand</b> option specifies the procedure.</p> <pre>
proc DeleteEntries { id } {
   .t entry delete $id 0 end
}
.t configure -closecommand &quot;DeleteEntries %#&quot;</pre> <p>When an entry is closed, the procedure <b>DeleteEntries</b> is called and deletes the entry's children using the <b>entry delete</b> operation (<b>%#</b> is the id of entry).</p> <h2>OLD TREEVIEW EDITS</h2>
<p><b>NOTE: This section is OBSOLETE. Native Tk widgets are now used for editing.</b>.</p>
<dl> 
<dt>When editing the subwidget .edit is available.</dt> 
 
<dt><i>pathName.</i><b>edit </b><i>operation</i> ?<i>args</i>?</dt> 
<dd>This operation is used to provide text editing for cells (data fields in a column) or entry labels. It has several forms, depending on <i>operation</i>:</dd>
</dl> <dl> 
<dt><i>pathName.</i><b>edit apply</b></dt> 
<dd>Applies the edited buffer, replacing the entry label or data field. The edit window is hidden.</dd> 
<dt><i>pathName.</i><b>edit cancel</b></dt> 
<dd>Cancels the editing operation, reverting the entry label or data value back to the previous value. The edit window is hidden.</dd> 
<dt><i>pathName.</i><b>edit cget</b><i> value</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>configure</b> operation described below.</dd> 
<dt><i>pathName.</i><b>edit configure</b> ?<i>option value</i>?</dt> 
<dd>Query or modify the configuration options of the edit window. If no <i>option</i> is specified, returns a list describing all of the available options (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> and <i>value</i> are described in the section <small><b>TEXT EDITING OPTIONS</b></small> below.</dd>
</dl> <dl> 
<dt><i>pathName.</i><b>edit delete</b><i> first last</i></dt> 
<dd>Deletes the characters in the edit buffer between the two given character positions.</dd> 
<dt><i>pathName.</i><b>edit get</b> ?<i>-root</i>? <i>x y</i></dt> 
 
<dt><i>pathName.</i><b>edit icursor</b><i> index</i></dt> 
 
<dt><i>pathName.</i><b>edit index</b><i> index</i></dt> 
<dd>Returns the text index of given <i>index</i>.</dd> 
<dt><i>pathName.</i><b>edit insert</b><i> index string</i></dt> 
<dd>Insert the text string <i>string</i> into the edit buffer at the index <i>index</i>. For example, the index 0 will prepend the buffer.</dd> 
<dt><i>pathName.</i><b>edit selection</b><i> args</i></dt> 
<dd>This operation controls the selection of the editing window. Note that this differs from the selection of entries. It has the following forms:</dd>
</dl> <dl> 
<dt><i>pathName.</i><b>edit selection adjust</b><i> index</i></dt> 
<dd>Adjusts either the first or last index of the selection.</dd> 
<dt><i>pathName.</i><b>edit selection clear</b></dt> 
<dd>Clears the selection.</dd> 
<dt><i>pathName.</i><b>edit selection from</b><i> index</i></dt> 
<dd>Sets the anchor of the selection.</dd> 
<dt><i>pathName.</i><b>edit selection present</b></dt> 
<dd>Indicates if a selection is present.</dd> 
<dt><i>pathName.</i><b>edit selection range</b><i> start end</i></dt> 
<dd>Sets both the anchor and mark of the selection.</dd> 
<dt><i>pathName.</i><b>edit selection to</b><i> index</i></dt> 
<dd>Sets the unanchored end (mark) of the selection.</dd>
</dl> <h2>LABEL ISSUES</h2>
<p>Entries take a <b>-label</b> option that can be used to specify the text to display. This is not the same thing as the node label.</p>
<p>By default labels are checked for duplicates by <b>insert</b>, which can slow down large (10k+) inserts. Setting <b>-allowduplicates</b> to 1 disables this checking.</p>
<p>An entries label can be changed either by by setting <b>-allowduplicates</b> to 1 and using treeviews <b>entry relabel</b> or by using trees <b>label</b> command.</p>
<p>Instead of lists, a separator can be specified with <b>-separator</b>. Thus for managing files we might use:</p>
 <pre>
 treeview .t -separator / -autocreate 1
 .t insert end  mann/text.n mann/canvas.n
 .t insert end  Help Search Close -at root-&gt;mann-&gt;text.n
 pack .t</pre> <h2>NOTES</h2>
<p>Text cells in display height can be at most 64K pixels high per row.</p> <h2>KEYWORDS</h2>
<p>treeview, widget</p>
