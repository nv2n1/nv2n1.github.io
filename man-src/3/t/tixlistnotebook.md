---
title: "tixListNoteBook(3)"
name: "tixlistnotebook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixlistnotebook/"
description: "tixListNoteBook – Create and manipulate tixListNoteBook widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixListNoteBook - Create and manipulate tixListNoteBook widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixListNoteBook pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<p>The ListNoteBook widget supports all the standard options of a frame widget. See the options(n) manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-dynamicgeometry</b> <i>dynamicGeometry</i>] If set to false, the size of the ListNotebook will match the size of the largest page. If set to true, the size of the ListNotebook will match the size of the current page (therefore, the size may change when the user selects different pages). The default value is false. A setting of true is discouraged. [<b>-ipadx</b> <i>ipadX</i>] The amount of internal horizontal paddings around the sides of the page subwidgets. [<b>-ipady</b> <i>ipadY</i>] The amount of internal vertical paddings around the sides of the page subwidgets.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>hlist</b>
Class:		<b>TixHList</b></pre>
<dl> 
 
<dd>The HList widget that displays the names of the pages.</dd>
</dl>
<p>In addition, all the page subwidgets created as a result of the <b>add</b> command can be accessed by the <b>subwidget</b> command. They are identified by the <b>pageName</b> parameter to the <b>add</b> command.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixListNoteBook</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a ListNoteBook widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the ListNoteBook widget such as its cursor and relief.</p>
<p>The ListNoteBook widget is very similar to the TixNoteBook widget: it can be used to display many windows in a limited space using a &quot;notebook&quot; metaphore. The notebook is divided into a stack of pages (windows). At one time only one of these pages can be shown. The user can navigate through these pages by choosing the name of the desired page in the <b>hlist</b> subwidget.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixListNoteBook</b> command creates a new Tcl command whose name is the same as the path name of the ListNoteBook widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the ListNoteBook widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for ListNoteBook widgets:</p><dl> 
<dt><i>pathName </i><b>add</b><i> pageName </i>?<i>option value ...</i>?</dt> 
<dd>Adds a new ListNotebook page subwidget into the ListNoteBook widget. <i>pageName</i> must be the name of an existing entry of the <b>hlist</b> subwidget. You must create the entry before calling the <b>add</b> command. Please refer to the <b>tixHList(n)</b> manual entry for adding entries in an HList widget. Additional parameters may be supplied to configure this page subwidget. Possible options are:</dd>
</dl> <dl> 
<dt><b>-createcmd</b></dt> 
<dd>Specifies a TCL command to be called the first time a page is shown on the screen. This option can be used to delay the creation of the contents of a page until necessary. Therefore, it can be used to speed up interface creation process especially when there are a large number of pages in a ListNoteBook widget.</dd> 
<dt><b>-raisecmd</b></dt> 
<dd>Specifies a TCL command to be called whenever this page is raised by the user.</dd>
</dl><p>When successful, this command returns the pathname of the newly created page.</p><dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>.<i>Option</i> may have any of the values accepted by the <b>tixListNoteBook</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixListNoteBook</b> command.</dd> 
<dt><i>pathName </i><b>delete</b><i> pageName</i>?</dt> 
<dd>Deletes the page identified by <i>pageName</i>.</dd> 
<dt><i>pathName </i><b>pagecget</b> <i>pageName option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i> in the page given by <i>pageName</i>. <i>Option</i> may have any of the values accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>pageconfigure</b><i> pageName </i>?<i>option</i>? ?<i>value ...</i>?</dt> 
<dd>When no option is given, prints out the values of all options of this page. If <i>option</i> is specified with no <i>value</i>, then the command returns the current value of that option. If one or more <i>option-value</i> pairs are specified, then the command modifies the given page's option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may be any of options accepted by the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>pages</b></dt> 
<dd>Returns a list of the names of all the pages.</dd> 
<dt><i>pathName </i><b>raise </b><i>pageName</i></dt> 
<dd>Raise the page identified by <i>pageName</i>.</dd> 
<dt><i>pathName </i><b>raised</b></dt> 
<dd>Returns the name of the currently raised page.</dd> 
<dt><i>pathName </i><b>subwidget </b><i> name ?args?</i></dt> 
<dd>When no options are given, this command returns the pathname of the subwidget of the specified name. <p>When options are given, the widget command of the specified subwidget will be called with these options.</p> </dd>
</dl> <h2>EXAMPLE</h2>
<p>set n [tixListNoteBook .n]; pack $n $n subwidget hlist add page1 -text &quot;Page 1&quot; $n subwidget hlist add page2 -text &quot;Page 2&quot;</p>
<p>set page1 [$n add page1] set page2 [$n add page2]</p>
<p>button $page1.b -text &quot;On page1&quot; button $page2.b -text &quot;On page2&quot;</p>
<p>pack $page1.b pack $page2.b</p>
<p>$n raise page2</p> <h2>BINDINGS</h2>
<p>When the user activates an entry in the <b>hlist</b> subwidget, the page associated with that entry will be raised to the front. This can be done by using the mouse or keyboard. The <i>hlist</i> subwidget operates with its <b>-selectmode</b> option set to single. See the event bindings of the HList widget for more details.</p> <h2>KEYWORDS</h2>
<p>Tix(n), tixHList(n)</p>
