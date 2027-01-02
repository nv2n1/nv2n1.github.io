---
title: "iwidgets_dateentry(3)"
name: "iwidgets_dateentry"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_dateentry/"
description: "iwidgets::dateentry – Create and manipulate a dateentry widget"
---

<p>iwidgets::dateentry – Create and manipulate a dateentry widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::dateentry pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::LabeledWidget &lt;- iwidgets::Datefield &lt;- iwidgets::Dateentry</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>background   borderWidth      cursor              exportSelection</b>
<b>foreground   highlightColor   highlightThickness  insertBackground</b>
<b>justify      relief</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>disabledForeground</b>  <b>int</b>          <b>labelBitmap</b>   <b>labelFont</b>
<b>labelImage</b>          <b>labelMargin</b>  <b>labelPos</b>      <b>labelText</b>
<b>labelVariable</b>       <b>state</b>        <b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on these inherited options.</p>

<pre><b>command</b>	<b>iq</b>	<b>state</b>	<b>textBackground</b>
<b>textFont</b>	</pre>
<p>See the &quot;datefield&quot; class manual entry for details on these inherited options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>backwardImage</b>	<b>buttonForeground</b>	<b>command</b>	<b>currentDateFont</b>
<b>dateFont</b>	<b>dayFont</b>	<b>days</b>	<b>forwardImage</b>
<b>outline</b>	<b>selectColor</b>	<b>selectThickness</b>	<b>startDay</b>
<b>titleFont</b>	<b>weekdayBackground</b>	<b>weekendBackground</b></pre>
<p>See the &quot;calendar&quot; manual entry for details on the associated options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>grab</b>
Class:	<b>Grab</b>
Command-Line Switch:	<b>-grab</b></pre>
<dl> 
 
<dd>Specifies the grab level, <b>local</b> or <b>global</b>, to be obtained before bringing up the popup calendar. The default is global. For more information concerning grab levels, consult the documentation for Tk's <b>grab</b> command.</dd>
</dl>

<pre>Name:	<b>icon</b>
Class:	<b>Icon</b>
Command-Line Switch:	<b>-icon</b></pre>
<dl> 
 
<dd>Specifies the calendar icon image to be used in the dateentry. This image must have been created previously with the <b>image create</b> command. Should one not be provided, then one will be generated, pixmap if possible, bitmap otherwise.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::dateentry</b> command creates a quicken style date entry field with a popup calendar by combining the datefield and calendar widgets together. This allows a user to enter the date via the keyboard or by using the mouse and selecting the calendar icon which brings up a popup calendar. <br/>
</p>

 <h2>METHODS</h2>
<p>The <b>iwidgets::dateentry</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for dateentry widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>get</b>	<b>isvalid</b>	<b>show</b></pre>
<p>See the &quot;datefield&quot; manual entry for details on the associated methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dateentry</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dateentry</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>label</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The label component provides a label component to used to identify the date. See the &quot;label&quot; widget manual entry for details on the label component item.</dd>
</dl>

<pre>Name:	<b>iconbutton</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The iconbutton component provides a labelbutton component to act as a lightweight button displaying the calendar icon. Upon pressing the labelbutton, the calendar appears. See the &quot;label&quot; widget manual entry for details on the labelbutton component item.</dd>
</dl>

<pre>Name:	<b>date</b>
Class:	<b>Entry</b></pre>
<dl> 
 
<dd>The date component provides the entry field for date input and display. See the &quot;entry&quot; widget manual entry for details on the date component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::dateentry .de
 pack .de</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>dateentry, widget</p>
