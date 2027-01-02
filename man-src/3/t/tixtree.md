---
title: "tixTree(3)"
name: "tixtree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixtree/"
description: "tixTree – Create and manipulate tixTree widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixTree - Create and manipulate tixTree widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixTree pathName ?options?</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>TixTree</b> class is derived from the <b>TixScrolledHList</b> class and inherits all the commands, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>TixTree</b> supports all the standard options of a frame widget. See the <b>options(n)</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-browsecmd</b> <i>browseCmd</i>] Specifies a command to call whenever the user browses on an entry (usually by single-clicking on the entry). The command is called with one argument, the pathname of the entry. [<b>-closecmd</b> <i>closeCmd</i>] Specifies a command to call whenever an entry needs to be closed (See the BINDINGS section below). This command is called with one argument, the pathname of the entry. This command should perform appropriate actions to close the specified entry. If the <b>-closecmd</b> option is not specified, the default closing action is to hide all child entries of the specified entry. [<b>-command</b> <i>command</i>] Specifies a command to call whenever the user activates an entry (usually by double-clicking on the entry). The command is called with one argument, the pathname of the entry. [<b>-ignoreinvoke</b> <i>ignoreInvoke</i>] A Boolean value that specifies when a branch should be opened or closed. A branch will always be opened or closed when the user presses the (+) and (-) indicators. However, when the user invokes a branch (by doublc-clicking or pressing &lt;Return&gt;), the branch will be opened or closed only if <b>-ignoreinvoke</b> is set to false (the default setting).</p>
<p>[<b>-opencmd</b> <i>openCmd</i>] Specifies a command to call whenever an entry needs to be opened (See the BINDINGS section below). This command is called with one argument, the pathname of the entry. This command should perform appropriate actions to open the specified entry. If the <b>-opencmd</b> option is not specified, the default opening action is to show all the child entries of the specified entry.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>hlist</b>
Class:		<b>TixHList</b></pre>
<dl> 
 
<dd>The hierarchical listbox that displays the tree.</dd>
</dl>

<pre>Name:		<b>hsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The horizontal scrollbar subwidget.</dd>
</dl>

<pre>Name:		<b>vsb</b>
Class:		<b>Scrollbar</b></pre>
<dl> 
 
<dd>The vertical scrollbar subwidget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>tixTree</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a Tree widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Tree widget such as its cursor and relief.</p>
<p>The Tree widget can be used to display hierarchical data in a tree form. The user can adjust the view of the tree by opening or closing parts of the tree.</p>
<p>To display a static tree structure, you can add the entries into the <b>hlist</b> subwidget and hide any entries as desired. Then you can call the <b>autosetmode</b> method. This will set up the Tree widget so that it handles all the <i>open</i> and <i>close</i> events automatically.</p>
<p>The above method is not applicable if you want to maintain a dynamic tree structure, i.e, you do not know all the entries in the tree and you need to add or delete entries subsequently. To do this, you should first create the entries in the <b>hlist</b> subwidget. Then, use the setmode method to indicate the entries that can be opened or closed, and use the <b>-opencmd</b> and <b> -closecmd</b> options to handle the opening and closing events.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixTree</b> command creates a new Tcl command whose name is the same as the path name of the Tree's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the Tree widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for Tree widgets:</p><dl> 
<dt><i>pathName </i><b>autosetmode</b></dt> 
<dd>This command calls the <b>setmode</b> method for all the entries in this Tree widget: if an entry has no child entries, its mode is set to <b>none</b>. Otherwise, if the entry has any hidden child entries, its mode is set to <b>open</b>; otherwise its mode is set to <b>close</b>.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>tixTree</b> command.</dd> 
<dt><i>pathName </i><b>close </b><i>entryPath</i></dt> 
<dd>Close the entry given by <i>entryPath</i> if its <i>mode</i> is <b>close</b>.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixTree</b> command.</dd> 
<dt><i>pathName </i><b>getmode </b><i>entryPath</i></dt> 
<dd>Returns the current <i>mode</i> of the entry given by <i>entryPath</i>.</dd> 
<dt><i>pathName </i><b>open </b><i>entryPath</i></dt> 
<dd>Open the entry givaen by <i>entryPath</i> if its <i>mode</i> is <b>open</b>.</dd> 
<dt><i>pathName </i><b>setmode </b><i> entryPath mode</i></dt> 
<dd>This command is used to indicate whether the entry given by <i>entryPath</i> has children entries and whether the children are visible. <i>mode</i> must be one of <b>open</b>, <b>close</b> or <b>none</b>. If <i>mode</i> is set to <b>open</b>, a (+) indicator is drawn next the the entry. If <i>mode</i> is set to <b>close</b>, a (-) indicator is drawn next the the entry. If <i>mode</i> is set to <b>none</b>, no indicators will be drawn for this entry. The default <i>mode</i> is none. The <b>open</b> mode indicates the entry has hidden children and this entry can be opened by the user. The <b>close</b> mode indicates that all the children of the entry are now visible and the entry can be closed by the user.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>BINDINGS</h2>
<p>The basic mouse and keyboard bindings of the Tree widget are the same as the bindings of the HList widget.</p>
<p>In addition, the entries can be opened or closed under the following conditions:</p>
<dl> 
<dt>[1]</dt> 
<dd>If the <i>mode</i> of the entry is <b>open</b>, it can be opened by clicking on its (+) indicator or double-clicking on the entry.</dd> 
<dt>[2]</dt> 
<dd>If the <i>mode</i> of the entry is <b>close</b>, it can be closed by clicking on its (-) indicator or double-clicking on the entry.</dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n),tixHList(n)</p>
