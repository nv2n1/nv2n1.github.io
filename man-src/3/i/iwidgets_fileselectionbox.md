---
title: "iwidgets_fileselectionbox(3)"
name: "iwidgets_fileselectionbox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_fileselectionbox/"
description: "iwidgets::fileselectionbox – Create and manipulate a file selection box widget"
---

<p>iwidgets::fileselectionbox – Create and manipulate a file selection box widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::fileselectionbox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Fileselectionbox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground   background         borderWidth         cursor</b>
<b>foreground         highlightColor     highlightThickness  insertBackground</b>
<b>insertBorderWidth  insertOffTime      insertOnTime        insertWidth</b>
<b>selectBackground   selectBorderWidth  selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;entryfield&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b></pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;scrolledlistbox&quot; widget manual entry for details on the above associated options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>automount</b>
Class:	<b>Automount</b>
Command-Line Switch:	<b>-automount</b></pre>
<dl> 
 
<dd>Specifies a list of directory prefixes to ignore. Typically, this option would be used as follows: <br/> -automount {export tmp_mnt}</dd>
</dl>

<pre>Name:	<b>childSitePos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-childsitepos</b></pre>
<dl> 
 
<dd>Specifies the position of the child site in the selection box: <b>n</b>, <b>s</b>, <b>e</b>, <b>w</b>, <b>top</b>, <b>bottom</b>, or <b>center</b>. The default is s.</dd> 
 
<dd>Specifies a Tcl command procedure which is called when an file list item is double clicked. Typically this occurs when mouse button 1 is double clicked over a file name.</dd>
</dl>

<pre>Name:	<b>directory</b>
Class:	<b>Directory</b>
Command-Line Switch:	<b>-directory</b></pre>
<dl> 
 
<dd>Specifies the initial default directory. The default is the present working directory.</dd>
</dl>

<pre>Name:	<b>dirSearchCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-dirsearchcommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed to perform a directory search. The command will receive the current working directory and filter mask as arguments. The command should return a list of files which will be placed into the directory list.</dd>
</dl>

<pre>Name:	<b>dirsLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-dirslabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the directory list. The default is &quot;Directories&quot;.</dd>
</dl>

<pre>Name:	<b>dirsOn</b>
Class:	<b>DirsOn</b>
Command-Line Switch:	<b>-dirson</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the directory list. The value may be given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>fileSearchCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-filesearchcommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed to perform a file search. The command will receive the current working directory and filter mask as arguments. The command should return a list of files which will be placed into the file list.</dd>
</dl>

<pre>Name:	<b>filesLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-fileslabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the files list. The default is &quot;Files&quot;.</dd>
</dl>

<pre>Name:	<b>filesOn</b>
Class:	<b>FilesOn</b>
Command-Line Switch:	<b>-fileson</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the files list. The value may be given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>fileType</b>
Class:	<b>FileType</b>
Command-Line Switch:	<b>-filetype</b></pre>
<dl> 
 
<dd>Specify the type of files which may appear in the file list: <b>regular</b>, <b>directory</b>, or <b>any</b>. The default is regular.</dd>
</dl>

<pre>Name:	<b>filterCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-filtercommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed upon hitting the Return key in the filter entry widget.</dd>
</dl>

<pre>Name:	<b>filterLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-filterlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the filter entry field. The default is &quot;Filter&quot;.</dd>
</dl>

<pre>Name:	<b>filterOn</b>
Class:	<b>FilterOn</b>
Command-Line Switch:	<b>-filteron</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the filter entry. The value may be given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the selection box. The value may be specified in any of the forms acceptable to Tk_GetPixels. The default is 360 pixels.</dd>
</dl>

<pre>Name:	<b>invalid</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-invalid</b></pre>
<dl> 
 
<dd>Command to be executed should the filter contents be proven invalid. The default is {bell}.</dd>
</dl>

<pre>Name:	<b>mask</b>
Class:	<b>Mask</b>
Command-Line Switch:	<b>-mask</b></pre>
<dl> 
 
<dd>Specifies the initial file mask string. The default is &quot;*&quot;.</dd>
</dl>

<pre>Name:	<b>noMatchString</b>
Class:	<b>NoMatchString</b>
Command-Line Switch:	<b>-nomatchstring</b></pre>
<dl> 
 
<dd>Specifies the string to be displayed in the files list should no files match the mask. The default is &quot;&quot;.</dd>
</dl>

<pre>Name:	<b>selectDirCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-selectdirommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed following selection of a directory in the directory list.</dd>
</dl>

<pre>Name:	<b>selectFileCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-selectfileommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed following selection of a file in the files list.</dd>
</dl>

<pre>Name:	<b>selectionCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-selectioncommand</b></pre>
<dl> 
 
<dd>Specifies a Tcl command to be executed upon hitting the Return key in the selection entry widget.</dd>
</dl>

<pre>Name:	<b>selectionLabel</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-selectionlabel</b></pre>
<dl> 
 
<dd>Specifies the text of the label for the selection entry field. The default is &quot;Selection&quot;.</dd>
</dl>

<pre>Name:	<b>selectionOn</b>
Class:	<b>SelectionOn</b>
Command-Line Switch:	<b>-selectionon</b></pre>
<dl> 
 
<dd>Specifies whether or not to display the selection entry. The value may be given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the selection box. The value may be specified in any of the forms acceptable to Tk_GetPixels. The default is 470 pixels.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::fileselectionbox</b> command creates a file selection box similar to the OSF/Motif standard Xmfileselectionbox composite widget. The fileselectionbox is composed of directory and file scrolled lists as well as filter and selection entry fields. Bindings are in place such that selection of a directory list item loads the filter entry field and selection of a file list item loads the selection entry field. Options exist to control the appearance and actions of the widget.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::fileselectionbox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for fileselectionbox widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::fileselectionbox</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the child site widget path name.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::fileselectionbox</b> command.</dd> 
<dt><i>pathName </i><b>filter</b></dt> 
<dd>Update the current contents of the file selection box based on the current filter entry field value.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the current value of the selection entry widget.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>dirs</b>
Class:	<b>Scrolledlistbox</b></pre>
<dl> 
 
<dd>The dirs component is the directory list box for the file selection box. See the &quot;scrolledlistbox&quot; widget manual entry for details on the dirs component item.</dd>
</dl>

<pre>Name:	<b>files</b>
Class:	<b>Scrolledlistbox</b></pre>
<dl> 
 
<dd>The files component is the file list box for the file selection box. See the &quot;scrolledlistbox&quot; widget manual entry for details on the files component item.</dd>
</dl>

<pre>Name:	<b>filter</b>
Class:	<b>Entryfield</b></pre>
<dl> 
 
<dd>The filter component is the entry field for user input of the filter value. See the &quot;entryfield&quot; widget manual entry for details on the filter component item.</dd>
</dl>

<pre>Name:	<b>selection</b>
Class:	<b>Entryfield</b></pre>
<dl> 
 
<dd>The selection component is the entry field for user input of the currently selected file value. See the &quot;entryfield&quot; widget manual entry for details on the selection component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::fileselectionbox .fsb
pack .fsb -padx 10 -pady 10 -fill both -expand yes </pre>  <h2>AUTHOR(S)</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>fileselectionbox, widget</p>
