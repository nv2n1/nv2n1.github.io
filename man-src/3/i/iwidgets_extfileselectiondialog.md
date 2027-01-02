---
title: "iwidgets_extfileselectiondialog(3)"
name: "iwidgets_extfileselectiondialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_extfileselectiondialog/"
description: "iwidgets::extfileselectiondialog – Create and manipulate a file selection dialog widget"
---

<p>iwidgets::extfileselectiondialog – Create and manipulate a file selection dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::extfileselectiondialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell &lt;- iwidgets::Dialog &lt;- iwidgets::Extfileselectiondialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground   background         borderWidth         cursor</b>
<b>foreground         highlightColor     highlightThickness  insertBackground</b>
<b>insertBorderWidth  insertOffTime      insertOnTime        insertWidth</b>
<b>selectBackground   selectBorderWidth  selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>popupCursor</b>	<b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;combobox&quot; widget manual entry for details on the above associated options.</p>

<pre><b>childSitePos</b>	<b>directory</b>	<b>dirsLabel</b>	<b>dirSearchCommand</b>
<b>dirsOn</b>	<b>filesLabel</b>	<b>filesLabelOn</b>	<b>fileSearchCommand</b>
<b>filesOn</b>	<b>fileType</b>	<b>filterLabel</b>	<b>filterOn</b>
<b>invalid</b>	<b>mask</b>	<b>noMatchString</b>	<b>selectionLabel</b>
<b>selectionOn</b></pre>
<p>See the &quot;extfileselectionbox&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b></pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above associated options.</p>

<pre><b>sashCursor</b></pre>
<p>See the &quot;panedwindow&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b></pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;scrolledlistbox&quot; widget manual entry for details on the above associated options.</p>
 <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b>	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; widget manual entry for details on the above inherited options.</p>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::extfileselectiondialog</b> command creates an extended file selection dialog which is slightly different than the fileselectiondialog widget. The differences are mostly cosmetic in that the listboxes are within a panedwindow and the entryfields for the filter and selection have been replaced by comboboxes. Other than that the interface is practically the same.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::extfileselectiondialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for extfileselectiondialog widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>get</b>	<b>childsite</b>	<b>filter</b></pre>
<p>See the &quot;fileselectionbox&quot; class manual entry for details on the associated methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>insert</b>	<b>invoke</b>	<b>show</b>	</pre>
<p>See the &quot;buttonbox&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::extfileselectiondialog</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::extfileselectiondialog</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>fsb</b>
Class:	<b>Fileselectionbox</b></pre>
<dl> 
 
<dd>The fsb component is the extfileselectionbox for the extfileselectiondialog. See the &quot;extfileselectionbox&quot; widget manual entry for details on the fsb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 #
 # Non-modal example
 #
 proc okCallback {} {
     puts &quot;You selected [.nmfsd get]&quot;
     .nmfsd deactivate
 }
 iwidgets::extfileselectiondialog .nmfsd -title Non-Modal
 .nmfsd buttonconfigure OK -command okCallback
 .nmfsd activate
 #
 # Modal example
 #
 iwidgets::extfileselectiondialog .mfsd -modality application
 .mfsd center
 if {[.mfsd activate]} {
     puts &quot;You selected [.mfsd get]&quot;
 } else {
     puts &quot;You cancelled the dialog&quot;
 }</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts <br/>
</p>
<p>Anthony L. Parent</p> <h2>KEYWORDS</h2>
<p>extfileselectiondialog, extfileselectionbox, dialog, dialogshell, shell, widget</p>
