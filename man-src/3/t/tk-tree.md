---
title: "Tk::Tree(3)"
name: "tk-tree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tree/"
description: "Tk::Tree – Create and manipulate Tree widgets"
---

<p>Tk::Tree – Create and manipulate Tree widgets</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::Tree;
$tree = $parent-&gt;Tree(?options?);</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>Tree</b> class is derived from the HList class and inherits all the methods, options and subwidgets of its super-class. A <b>Tree</b> widget is not scrolled by default.</p> <h2>STANDARD OPTIONS</h2>
<p><b>Tree</b> supports all the standard options of an HList widget. See Tk::options for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:		<b>browseCmd</b></dt> 
 
<dt>Class:		<b>BrowseCmd</b></dt> 
 
<dt>Switch:		<b>-browsecmd</b></dt> 
<dd>Specifies a callback to call whenever the user browses on an entry (usually by single-clicking on the entry). The callback is called with one argument, the pathname of the entry.</dd> 
<dt>Name:		<b>closeCmd</b></dt> 
 
<dt>Class:		<b>CloseCmd</b></dt> 
 
<dt>Switch:		<b>-closecmd</b></dt> 
<dd>Specifies a callback to call whenever an entry needs to be closed (See &quot;BINDINGS&quot; below). This method is called with one argument, the pathname of the entry. This method should perform appropriate actions to close the specified entry. If the <b>-closecmd</b> option is not specified, the default closing action is to hide all child entries of the specified entry.</dd> 
<dt>Name:		<b>command</b></dt> 
 
<dt>Class:		<b>Command</b></dt> 
 
<dt>Switch:		<b>-command</b></dt> 
<dd>Specifies a callback to call whenever the user activates an entry (usually by double-clicking on the entry). The callback is called with one argument, the pathname of the entry.</dd> 
<dt>Name:		<b>ignoreInvoke</b></dt> 
 
<dt>Class:		<b>IgnoreInvoke</b></dt> 
 
<dt>Switch:		<b>-ignoreinvoke</b></dt> 
<dd>A Boolean value that specifies when a branch should be opened or closed. A branch will always be opened or closed when the user presses the (+) and (-) indicators. However, when the user invokes a branch (by doublc-clicking or pressing &lt;Return&gt;), the branch will be opened or closed only if <b>-ignoreinvoke</b> is set to false (the default setting).</dd> 
<dt>Name:		<b>openCmd</b></dt> 
 
<dt>Class:		<b>OpenCmd</b></dt> 
 
<dt>Switch:		<b>-opencmd</b></dt> 
<dd>Specifies a callback to call whenever an entry needs to be opened (See &quot;BINDINGS&quot; below). This method is called with one argument, the pathname of the entry. This method should perform appropriate actions to open the specified entry. If the <b>-opencmd</b> option is not specified, the default opening action is to show all the child entries of the specified entry.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Tree</b> method creates a new window and makes it into a Tree widget and return a reference to it. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the Tree widget such as its cursor and relief.</p>
<p>The Tree widget can be used to display hierarchical data in a tree form. The user can adjust the view of the tree by opening or closing parts of the tree.</p>
<p>To display a static tree structure, you can add the entries into the Tree widget and hide any entries as desired. Then you can call the <b>autosetmode</b> method. This will set up the Tree widget so that it handles all the <i>open</i> and <i>close</i> events automatically. the demonstration program <i>Tixish/examples/perl-tix-tree</i>).</p>
<p>The above method is not applicable if you want to maintain a dynamic tree structure, i.e, you do not know all the entries in the tree and you need to add or delete entries subsequently. To do this, you should first create the entries in the Tree widget. Then, use the <b>setmode</b> method to indicate the entries that can be opened or closed, and use the <b>-opencmd</b> and <b>-closecmd</b> options to handle the opening and closing events. (Please see the demonstration program <i>Tixish/examples/perl-tix-dyntree</i>).</p>
<p>Use either</p>
<p>    <i>$parent</i><i></i>-&gt;<b>Scrolled</b>(<b>'Tree'</b>, ... );</p>
<p>or</p>
<p>    <i>$parent</i><i></i>-&gt;<b>ScrlTree</b>( ... );</p>
<p>to create a scrolled <b>Tree</b>. See Tk::Scrolled for details.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Tree</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for Tree widgets:</p>
<dl> 
<dt><i>$tree</i><i>-&gt;</i><b>add_pathimage</b>(<i>treeRegExp [, openImg, closeImg]</i>)</dt> 
<dd>This method defines images for a given path (images must be in xpm format). The path can be determined by a simplified regular expression. There are just three metasymbols:</dd>
</dl> <dl> 
<dt>^</dt> 
<dd>at the beginning of the &quot;treeRegExp&quot; same as in Perl regular expressions</dd>
</dl>
<dl> 
<dt>*</dt> 
<dd>anything</dd>
</dl>
<dl> 
<dt>$</dt> 
<dd>at the end of the &quot;TreeRegExp&quot;, the same as in Perl regular expressions</dd>
</dl> <p>Examples:</p>

<pre>  $tree-&gt;add_pathimage('^root','openfolder','folder');
</pre>
<p>matches &quot;root&quot;, &quot;root.foo&quot;, &quot;root.bar&quot;, but not &quot;foo.root&quot;</p>

<pre>  $tree-&gt;add_pathimage('root.*.class','openfolder','folder');
</pre>
<p>matches all paths containing &quot;root.&lt;anything&gt;.class&quot;, but not &quot;root.&lt;anything&gt;.&lt;anything&gt;.class&quot; &quot;*&quot; is one part of the path. If you want to use a wildcard for two steps, you have to use &quot;*.*&quot;.</p>

<pre>  $tree-&gt;add_pathimage('class$','openfolder','folder');
</pre>
<p>This matches all path with &quot;class&quot; at the end.</p> <dl> 
<dt><i>$tree</i><i></i>-&gt;<b>autosetmode</b></dt> 
<dd>This method calls the <b>setmode</b> method for all the entries in this Tree widget: if an entry has no child entries, its mode is set to <b>none</b>. Otherwise, if the entry has any hidden child entries, its mode is set to <b>open</b>; otherwise its mode is set to <b>close</b>.</dd> 
<dt><i>$tree</i><i>-&gt;</i><b>child_entries</b>([$path][,$depth])</dt> 
<dd>This method returns in list context an array that contains all pathnames of subentries within the given path. In scalar context it returns the number of subentries in the given path.  <pre>  Example:
    root
     | foo
     | bar
     |  | bar1
     |  | bar2
  my @childentries = $tree-&gt;child_entries('root.bar');
  # returns (root.bar.bar1, root.bar.bar2)
  my $nr_of_subentries = $tree-&gt;child_entries('root',2);
  # returns 4
    </pre> <p>If $path is omitted, all it is assumed, that the entry above 'root' is meant. $depth defines the numbers of levels.</p> </dd> 
<dt><i>$tree</i><i></i>-&gt;<b>close</b>(<i>entryPath</i>)</dt> 
<dd>Close the entry given by <i>entryPath</i> if its <i>mode</i> is <b>close</b>.</dd> 
<dt><i>$tree</i><i></i>-&gt;<b>getmode</b>(<i>entryPath</i>)</dt> 
<dd>Returns the current <i>mode</i> of the entry given by <i>entryPath</i>.</dd> 
<dt><i>$tree</i><i></i>-&gt;<b>open</b>(<i>entryPath</i>)</dt> 
<dd>Open the entry given by <i>entryPath</i> if its <i>mode</i> is <b>open</b>.</dd> 
<dt><i>$tree</i><i></i>-&gt;<b>setmode</b>(<i>entryPath, mode</i>)</dt> 
<dd>This method is used to indicate whether the entry given by <i>entryPath</i> has children entries and whether the children are visible. <i>mode</i> must be one of <b>open</b>, <b>close</b> or <b>none</b>. If <i>mode</i> is set to <b>open</b>, a (+) indicator is drawn next to the entry. If <i>mode</i> is set to <b>close</b>, a (-) indicator is drawn next to the entry. If <i>mode</i> is set to <b>none</b>, no indicators will be drawn for this entry. The default <i>mode</i> is none. The <b>open</b> mode indicates the entry has hidden children and this entry can be opened by the user. The <b>close</b> mode indicates that all the children of the entry are now visible and the entry can be closed by the user.</dd>
</dl> <h2>BINDINGS</h2>
<p>The basic mouse and keyboard bindings of the Tree widget are the same as the bindings of the HList widget. In addition, the entries can be opened or closed under the following conditions:</p>
<dl> 
<dt>[1]</dt> 
<dd>If the <i>mode</i> of the entry is <b>open</b>, it can be opened by clicking on its (+) indicator.</dd> 
<dt>[2]</dt> 
<dd>If the <i>mode</i> of the entry is <b>close</b>, it can be closed by clicking on its (-) indicator.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::HList</p> <h2>AUTHOR</h2>
<p>Perl/TK version by Chris Dean &lt;ctdean@cogit.com&gt;. Original Tcl/Tix version by Ioi Kim Lam.</p>
<p>Additions by Renee Baecker &lt;module@renee-baecker.de&gt;</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Thanks to Achim Bohnet &lt;ach@mpe.mpg.de&gt; for all his help.</p>
