---
title: "iwidgets_finddialog(3)"
name: "iwidgets_finddialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_finddialog/"
description: "iwidgets::finddialog – Create and manipulate a find dialog widget"
---

<p>iwidgets::finddialog – Create and manipulate a find dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::finddialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell &lt;- iwidgets::Finddialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground   activeForeground    background        borderWidth</b>
<b>cursor             disabledForeground  font              foreground</b>
<b>highlightColor     highlightThickness  insertBackground  insertBorderWidth</b>
<b>insertOffTime      insertOnTime        insertWidth       selectBackground</b>
<b>selectBorderWidth  selectColor         selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>selectColor</b></pre>
<p>See the &quot;checkbutton&quot; widget manual entry for details on the above associated options.</p>

<pre><b>selectColor</b></pre>
<p>See the &quot;entryfield&quot; widget manual entry for details on the above associated options.</p>

<pre><b>labelFont</b>	</pre>
<p>See the &quot;labeledwidget&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b> 	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; widget manual entry for details on the above inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>clearCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-clearcommand</b></pre>
<dl> 
 
<dd>Specifies a command to be invoked following a clear operation. The option is meant to be used as means of notification that the clear has taken place and allow other actions to take place such as disabling a find again menu.</dd>
</dl>

<pre>Name:	<b>matchCommand</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-matchcommand</b></pre>
<dl> 
 
<dd>Specifies a command to be invoked following a find operation. The command is called with a match point as an argument which identifies where exactly where in the text or scrolledtext widget that the match is located. Should a match not be found the match point is {}. The option is meant to be used as a means of notification that the find operation has completed and allow other actions to take place such as disabling a find again menu option if the match point was {}.</dd>
</dl>

<pre>Name:	<b>patternBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-patternbackground</b></pre>
<dl> 
 
<dd>Specifies the background color of the text matching the search pattern. It may have any of the forms accepted by Tk_GetColor. The default is gray44.</dd>
</dl>

<pre>Name:	<b>patternForeground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-patternforeground</b></pre>
<dl> 
 
<dd>Specifies the foreground color of the text matching the search pattern. It may have any of the forms accepted by Tk_GetColor. The default is white.</dd>
</dl>

<pre>Name:	<b>searchBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-searchbackground</b></pre>
<dl> 
 
<dd>Specifies the background color of the line containing the matching the search pattern. It may have any of the forms accepted by Tk_GetColor. The default is gray77.</dd>
</dl>

<pre>Name:	<b>searchForeground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-searchforeground</b></pre>
<dl> 
 
<dd>Specifies the foreground color of the line containing the matching the search pattern. It may have any of the forms accepted by Tk_GetColor. The default is black.</dd>
</dl>

<pre>Name:	<b>textWidget</b>
Class:	<b>TextWidget</b>
Command-Line Switch:	<b>-textwidget</b></pre>
<dl> 
 
<dd>Specifies the text or scrolledtext widget to be searched.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::finddialog</b> command creates a find dialog that works in conjunction with a text or scrolledtext widget to provide a means of performing search operations. The user is prompted for a text pattern to be found in the text or scrolledtext widget. The search can be for all occurances, by regular expression, considerate of the case, or backwards.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::finddialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for finddialog widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>invoke</b>	<b>show</b>	</pre>
<p>See the &quot;buttonbox&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::finddialog</b> command.</dd> 
<dt><i>pathName </i><b>clear</b></dt> 
<dd>Clears the pattern in the entry field and the pattern matchin indicators in the text or scrolledtext widget.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::finddialog</b> command.</dd> 
<dt><i>pathName </i><b>find</b></dt> 
<dd>Search for a specific text string in the text widget given by the -textwidget option. This method is the standard callback for the Find button. It is made available such that it can be bound to a find again action.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>all</b>
Class:	<b>Checkbutton</b></pre>
<dl> 
 
<dd>The all component specifies that all the matches of the pattern should be found when performing the search. See the &quot;checkbutton&quot; widget manual entry for details on the all component item.</dd>
</dl>

<pre>Name:	<b>backwards</b>
Class:	<b>Checkbutton</b></pre>
<dl> 
 
<dd>The backwards component specifies that the search should continue in a backwards direction towards the beginning of the text or scrolledtext widget. See the &quot;checkbutton&quot; widget manual entry for details on the backwards component item.</dd>
</dl>

<pre>Name:	<b>case</b>
Class:	<b>Checkbutton</b></pre>
<dl> 
 
<dd>The case component specifies that the case of the pattern should be taken into consideration when performing the search. See the &quot;checkbutton&quot; widget manual entry for details on the case component item.</dd>
</dl>

<pre>Name:	<b>pattern</b>
Class:	<b>Entryfield</b></pre>
<dl> 
 
<dd>The pattern component provides the pattern entry field. See the &quot;entryfield&quot; widget manual entry for details on the pattern component item.</dd>
</dl>

<pre>Name:	<b>regexp</b>
Class:	<b>Checkbutton</b></pre>
<dl> 
 
<dd>The regexp component specifies that the pattern is a regular expression. See the &quot;checkbutton&quot; widget manual entry for details on the regexp component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::scrolledtext .st
 pack .st
 .st insert end &quot;Now is the time for all good men\n&quot; 
 .st insert end &quot;to come to the aid of their country&quot;
 iwidgets::finddialog .fd -textwidget .st
 .fd center .st
 .fd activate</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>finddialog, dialogshell, shell, widget</p>
