---
title: "tixNoteBook(3)"
name: "tixnotebook"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tixnotebook/"
description: "tixNoteBook – Create and manipulate tixNoteBook widgets"
---

<p>See the file man.macros.</p>
 <h2>NAME</h2>
<p>tixNoteBook - Create and manipulate tixNoteBook widgets</p> <h2>SYNOPSIS</h2>
<pre><code>tixNoteBook pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<p>The NoteBook widget supports all the standard options of a frame widget. See the options(n) manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<p>[<b>-dynamicgeometry</b> <i>dynamicGeometry</i>] If set to false, the size of the Notebook will match the size of the largest page. If set to true, the size of the Notebook will match the size of the current page (therefore, the size may change when the user selects different pages). The default value is false. A setting of true is discouraged. [<b>-ipadx</b> <i>ipadX</i>] The amount of internal horizontal paddings around the sides of the page subwidgets. [<b>-ipady</b> <i>ipadY</i>] The amount of internal vertical paddings around the sides of the page subwidgets.</p> <h2>SUBWIDGETS</h2>
<pre>Name:		<b>nbframe</b>
Class:		<b>tixNoteBookFrame</b></pre>
<dl> 
 
<dd>The &quot;note book frame&quot; widget that displays ths tabs of the notebook. Most of the display options of the page tabs are controlled by this subwidget. For example, if you need to choose a different font to display the tab names of the pages, the color of the inactive tabs or the color behind the tabs, you can configure the options of the <b>nbframe</b> subwidget. See the manual page of <b>tixNoteBookFrame(n)</b> for more details.</dd>
</dl>
<p>In addition, all the page subwidgets created as a result of the <b>add</b> command can be accessed by the <b>subwidget</b> command. They are identified by the <b>pageName</b> parameter to the <b>add</b> command.</p> <h2>DESCRIPTION</h2>
<p>The <b>tixNoteBook</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a NoteBook widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the NoteBook widget such as its cursor and relief.</p>
<p>The NoteBook widget can be used to display many windows in a limited space using a &quot;notebook&quot; metaphore. The notebook is divided into a stack of pages (windows). At one time only one of these pages can be shown. The user can navigate through these pages by choosing the visual &quot;tabs&quot; at the top of the NoteBook widget.</p> <h2>WIDGET COMMANDS</h2>
<p>The <b>tixNoteBook</b> command creates a new Tcl command whose name is the same as the path name of the NoteBook widget's window. This command may be used to invoke various operations on the widget. It has the following general form:</p>
<p><i>pathName option </i>?<i>arg arg ...</i>?</p><p><i>PathName</i> is the name of the command, which is the same as the NoteBook widget's path name. <i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for NoteBook widgets:</p><dl> 
<dt><i>pathName </i><b>add</b><i> pageName </i>?<i>option value ...</i>?</dt> 
<dd>Adds a new notebook page subwidget into the NoteBook widget. Additional parameters may be supplied to configure this page subwidget. Possible options are:</dd>
</dl> <dl> 
<dt><b>-anchor</b></dt> 
<dd>Specifies how the information in a tab (e.g. text or a bitmap) is to be displayed in the widget. Must be one of the values <b>n</b>, <b>ne</b>, <b>e</b>, <b>se</b>, <b>s</b>, <b>sw</b>, <b>w</b>, <b>nw</b>, or <b>center</b>. For example, nw means display the information such that its top-left corner is at the top-left corner of the widget.</dd> 
<dt><b>-bitmap</b></dt> 
<dd>Specifies a bitmap to display on the tab of this page. The bitmap is displayed only if none of the <b>-label</b> or <b>-image</b> options are specified.</dd> 
<dt><b>-createcmd</b></dt> 
<dd>Specifies a TCL command to be called the first time a page is shown on the screen. This option can be used to delay the creation of the contents of a page until necessary. Therefore, it can be used to speed up interface creation process especially when there are a large number of pages in a NoteBook widget.</dd> 
<dt><b>-image</b></dt> 
<dd>Specifies an image to display on the tab of this page. The image is displayed only if the <b>-label</b> options is not specified.</dd> 
<dt><b>-justify</b></dt> 
<dd>When there are multiple lines of text displayed in a tab, this option determines how the lines line up with each other. Must be one of left, center, or right. <b>Left</b> means that the lines' left edges all line up, <b>center</b> means that the lines' centers are aligned, and <b>right</b> means that the lines' right edges line up.</dd> 
<dt><b>-label</b></dt> 
<dd>Specifies a text label string to display on the tab of this page subwidget.</dd> 
<dt><b>-raisecmd</b></dt> 
<dd>Specifies a TCL command to be called whenever this page is raised by the user.</dd> 
<dt><b>-state</b></dt> 
<dd>Specifies whether this page can be raised by the user. Must be either <b>normal</b> or <b>disabled</b>.</dd> 
<dt><b>-underline</b></dt> 
<dd>Specifies the integer index of a character to underline in the tab. This option is used by the default bindings to implement keyboard traversal for menu buttons and menu entries. 0 corresponds to the first character of the text displayed in the widget, 1 to the next character, and so on.</dd> 
<dt><b>-wraplength</b></dt> 
<dd>This option specifies the maximum line length of the label string on this tab. If the line length of the label string exceeds this length, it is wrapped onto the next line, so that no line is longer than the specified length. The value may be specified in any of the standard forms for screen distances. If this value is less than or equal to 0 then no wrapping is done: lines will break only at newline characters in the text.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>.<i>Option</i> may have any of the values accepted by the <b>tixNoteBook</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? <i>?value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>tixNoteBook</b> command.</dd> 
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
</dl> <h2>BINDINGS</h2>
<dl> 
<dt>[1]</dt> 
<dd>When the user pressed the left mouse button over a notebook tab, the notebook page associated with that tab will be raised to the top of the stack of pages.</dd> 
<dt>[2]</dt> 
<dd>The pages can also be selected using the keyboard. The user can type the <b>&lt;Tab&gt;</b> key to cycle among the set of pages. When the focus appears on the desired page, the user can type <b>&lt;Return&gt;</b> or <b>&lt;space&gt;</b> to select that page. Or, if the user wants to cancel the selection, he/she can type the <b>&lt;Escape&gt;</b> key.</dd>
</dl> <h2>KEYWORDS</h2>
<p>Tix(n)</p>
