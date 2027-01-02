---
title: "iwidgets_canvasprintdialog(3)"
name: "iwidgets_canvasprintdialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_canvasprintdialog/"
description: "iwidgets::canvasprintdialog – Create and manipulate a canvas print dialog widget"
---

<p>iwidgets::canvasprintdialog – Create and manipulate a canvas print dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::canvasprintdialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Dialogshell &lt;- iwidgets::Dialog &lt;- iwidgets::Canvasprintdialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background           borderWidth      cursor</b>
<b>foreground        highlightBackground  highlightColor   highlightThickness</b>
<b>insertBackground  insertBorderWidth    insertOffTime    insertOnTime</b>
<b>insertWidth       relief               repeatDelay      repeatInterval</b>
<b>selectBackground  selectBorderWidth    selectForeground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>filename</b>	<b>hpagecnt</b>	<b>orient</b>	<b>output</b>
<b>pagesize</b>	<b>posterize</b>	<b>printcmd</b>	<b>printregion</b>
<b>vpagecnt</b></pre>
<p>See the &quot;canvasprintbox&quot; widget manual entry for details on the above associated options.</p>
 <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b>	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>master</b>	<b>modality</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>title</b></pre>
<p>See the &quot;Toplevel&quot; widget manual entry for details on the above inherited options.</p> 

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::canvasprintdialog</b> command creates a print dialog for printing the contents of a canvas widget to a printer or a file. It is possible to specify page orientation, the number of pages to print the image on and if the output should be stretched to fit the page.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::canvasprintdialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for canvasprintdialog widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>getoutput</b>	<b>setcanvas</b>	<b>refresh</b>	<b>print</b></pre>
<p>See the &quot;canvasprintbox&quot; class manual entry for details on the associated methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>insert</b>	<b>invoke</b>	<b>show</b>	</pre>
<p>See the &quot;buttonbox&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>deactivate</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::canvasprintdialog</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::canvasprintdialog</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>cpb</b>
Class:	<b>Canvasprintbox</b></pre>
<dl> 
 
<dd>The cpb component is the canvas print box for the canvas print dialog. See the &quot;canvasprintbox&quot; widget manual entry for details on the cpb component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::canvasprintdialog .cpb 
 .cpb activate</pre>  <h2>AUTHOR</h2>
<p>Tako Schotanus</p>
<p>Tako.Schotanus@bouw.tno.nl</p> <h2>KEYWORDS</h2>
<p>canvasprintdialog, canvasprintbox, dialog, widget</p>
