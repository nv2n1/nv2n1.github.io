---
title: "iwidgets_selectiondialog(3)"
name: "iwidgets_selectiondialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_selectiondialog/"
description: "iwidgets::selectiondialog – Create and manipulate a selection dialog widget"
---

<p>iwidgets::selectiondialog – Create and manipulate a selection dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::selectiondialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell &lt;- iwidgets::Dialog &lt;- iwidgets::Selectiondialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background         borderWidth        cursor</b>
<b>exportSelection   foreground         highlightColor     highlightThickness</b>
<b>insertBackground  insertBorderWidth  insertOffTime      insertOnTime</b>
<b>insertWidth       selectBackground   selectBorderWidth  selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>textBackground</b>	<b>textFont</b></pre>
<p>See the &quot;entryfield&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b>	</pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget class manual entry for details on the above associated options.</p>

<pre><b>textBackground</b>	<b>textFont</b>	</pre>
<p>See the &quot;scrolledlistbox&quot; widget class manual entry for details on the above associated options. <b>childsitepos</b>	<b>itemsCommand</b>	<b>itemsLabel</b>	<b>itemsOn</b> <b>selectionCommand</b>	<b>selectionLabel</b>	<b>selectionOn</b> <br/>
</p>
<p>See the &quot;selectionbox&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b> 	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; widget manual entry for details on the above inherited options.</p>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::selectiondialog</b> command creates a selection box similar to the OSF/Motif standard selection dialog composite widget. The selectiondialog is derived from the Dialog class and is composed of a selectionbox with commands to manipulate the dialog buttons.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::selectiondialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for selectiondialog widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>childsite</b>	<b>clear</b>	<b>get</b>	<b>insert</b>
<b>selectitem</b></pre>
<p>See the &quot;selectionbox&quot; widget manual entry for details on the above associated methods.</p>

<pre><b>curselection</b>	<b>delete</b>	<b>index</b>	<b>nearest</b>
<b>scan</b>	<b>selection</b>	<b>size</b></pre>
<p>See the &quot;listbox&quot; widget manual entry for details on the above associated methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>invoke</b>	<b>show</b>	</pre>
<p>See the &quot;buttonbox&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::selectiondialog</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::selectiondialog</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>selectionbox</b>
Class:	<b>Selectionbox</b></pre>
<dl> 
 
<dd>The selectionbox component is the selection box for the selection dialog. See the &quot;selectionbox&quot; widget manual entry for details on the selectionbox component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::selectiondialog .sd 
 .sd activate</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>selectiondialog, selectionbox, dialog, dialogshell, shell, widget</p>
