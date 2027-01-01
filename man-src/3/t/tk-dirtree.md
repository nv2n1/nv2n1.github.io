---
title: "Tk::DirTree(3)"
name: "tk-dirtree"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-dirtree/"
description: "Tk::DirTree – Create and manipulate DirTree widgets"
---

<p>Tk::DirTree – Create and manipulate DirTree widgets</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::DirTree;
$dirtree = $parent-&gt;DirTree(?options?);</code></pre><h2>SUPER-CLASS</h2>
<p>The <b>DirTree</b> class is derived from the Tree class and inherits all the methods, options and subwidgets of its super-class.</p> <h2>STANDARD OPTIONS</h2>
<p><b>Tree</b> supports all the standard options of a Tree widget. See Tk::options for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:		<b>browseCmd</b></dt> 
 
<dt>Class:		<b>BrowseCmd</b></dt> 
 
<dt>Switch:		<b>-browsecmd</b></dt> 
<dd>Specifies a callback to call whenever the user browses on a directory (usually by single-clicking on the name of the directory). The callback is called with one argument, the complete pathname of the directory.</dd> 
<dt>Name:		<b>command</b></dt> 
 
<dt>Class:		<b>Command</b></dt> 
 
<dt>Switch:		<b>-command</b></dt> 
<dd>Specifies the callback to be called when the user activates on a directory (usually by double-clicking on the name of the directory). The callback is called with one argument, the complete pathname of the directory.</dd> 
<dt>Name:		<b>dircmd</b></dt> 
 
<dt>Class:		<b>DirCmd</b></dt> 
 
<dt>Switch:		<b>-dircmd</b></dt> 
<dd>Specifies the callback to be called when a directory listing is needed for a particular directory. If this option is not specified, by default the DirTree widget will attempt to read the directory as a Unix directory. On special occasions, the application programmer may want to supply a special method for reading directories: for example, when he needs to list remote directories. In this case, the <b>-dircmd</b> option can be used. The specified callback accepts two arguments: the first is the name of the directory to be listed; the second is a Boolean value indicating whether hidden sub-directories should be listed. This callback returns a list of names of the sub-directories of this directory. For example:  <pre>    sub read_dir {
        my( $dir, $showhidden ) = @_;
        return( qw/DOS NORTON WINDOWS/ ) if $dir eq &quot;C:\\&quot;;
        return();
    }
    </pre> </dd> 
<dt>Name:		<b>showHidden</b></dt> 
 
<dt>Class:		<b>ShowHidden</b></dt> 
 
<dt>Switch:		<b>-showhidden</b></dt> 
<dd>Specifies whether hidden directories should be shown. By default, a directory name starting with a period &quot;.&quot; is considered as a hidden directory. This rule can be overridden by supplying an alternative <b>-dircmd</b> option.</dd> 
<dt>Name:		<b>directory</b></dt> 
 
<dt>Class:		<b>Directory</b></dt> 
 
<dt>Switch:		<b>-directory</b></dt> 
 
<dt>Alias:		<b>-value</b></dt> 
<dd>Specifies the name of the current directory to be displayed in the DirTree widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>DirTree</b> constructor method creates a new window (given by the $dirtree argument) and makes it into a DirTree widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the DirTree such as its cursor and relief. The DirTree widget displays a list view of a directory, its previous directories and its sub-directories. The user can choose one of the directories displayed in the list or change to another directory.</p> <h2>WIDGET METHODS</h2>
<p>The <b>DirTree</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for DirTree widgets:</p>
<dl> 
<dt><i>$dirtree</i><i></i>-&gt;<b>chdir</b>(<i>dir</i>)</dt> 
<dd>Change the current directory to <i>dir</i>.</dd>
</dl> <h2>OTHER METHODS</h2>
<p>These methods have to be documented or made private:</p>
<dl> 
<dt>OpenCmd</dt> 
 
<dt>Populate</dt> 
 
<dt>add_to_tree</dt> 
 
<dt>dirnames</dt> 
 
<dt>fullpath</dt> 
 
<dt>has_subdir</dt> 
 
<dt>opencmd</dt> 
 
<dt>set_dir</dt> 

</dl> <h2>BINDINGS</h2>
<p>The mouse and keyboard bindings of the DirTree widget are the same as the bindings of the Tree widget.</p> <h2>KEYWORDS</h2>
<p>directory, tree, tix</p> <h2>SEE ALSO</h2>
<p>Tk::Tree Tk::HList</p> <h2>AUTHOR</h2>
<p>Perl/TK version by Chris Dean &lt;ctdean@cogit.com&gt;. Original Tcl/Tix version by Ioi Kim Lam.</p>
