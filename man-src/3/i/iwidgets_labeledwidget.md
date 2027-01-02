---
title: "iwidgets_labeledwidget(3)"
name: "iwidgets_labeledwidget"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_labeledwidget/"
description: "iwidgets::labeledwidget – Create and manipulate a labeled widget"
---

<p>iwidgets::labeledwidget – Create and manipulate a labeled widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::labeledwidget pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b>	<b>foreground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>disabledForeground</b>
Class:	<b>DisabledForeground</b>
Command-Line Switch:	<b>-disabledforeground</b></pre>
<dl> 
 
<dd>Specifies the foreground to be used when the state is disabled.</dd>
</dl>

<pre>Name:	<b>labelBitmap</b>
Class:	<b>Bitmap</b>
Command-Line Switch:	<b>-labelbitmap</b></pre>
<dl> 
 
<dd>Specifies a bitmap to display in the widget, in any of the forms acceptable to <b>Tk_GetBitmap</b>. This option overrides the <i>labeltext</i> option.</dd>
</dl>

<pre>Name:	<b>labelFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-labelfont</b></pre>
<dl> 
 
<dd>Specifies the font to be used for the label.</dd>
</dl>

<pre>Name:	<b>labelImage</b>
Class:	<b>Image</b>
Command-Line Switch:	<b>-labelimage</b></pre>
<dl> 
 
<dd>Specifies a image to be used as the label. The image may be any of the values created by the <b>image create</b> command. This option overrides both the <i>labelbitmap</i> and <i>labeletext</i> options.</dd>
</dl>

<pre>Name:	<b>labelMargin</b>
Class:	<b>Margin</b>
Command-Line Switch:	<b>-labelmargin</b></pre>
<dl> 
 
<dd>Specifies the distance between the childsite and label in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 2 pixel.</dd>
</dl>

<pre>Name:	<b>labelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-labelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label along the side of the childsite: <b>nw</b>, <b>n</b>, <b>ne</b>, <b>sw</b>, <b>s</b>, <b>se</b>, <b>en</b>, <b>e</b>, <b>es</b>, <b>wn</b>, <b>w</b>, or <b>ws</b>. The default is w.</dd>
</dl>

<pre>Name:	<b>labelText</b>
Class:	<b>Text</b>
Command-Line Switch:	<b>-labeltext</b></pre>
<dl> 
 
<dd>Specifies the text of the label around the childsite.</dd>
</dl>

<pre>Name:	<b>labelVariable</b>
Class:	<b>Variable</b>
Command-Line Switch:	<b>-labelvariable</b></pre>
<dl> 
 
<dd>Specifies the text variable of the label around the childsite.</dd>
</dl>

<pre>Name:	<b>state</b>
Class:	<b>State</b>
Command-Line Switch:	<b>-state</b></pre>
<dl> 
 
<dd>Specifies one of two states for the label: <b>normal</b> or <b>disabled</b>. If the label is disabled then it is displayed in a disabled foreground color. The default is normal.</dd>
</dl>

<pre>Name:	<b>sticky</b>
Class:	<b>Sticky</b>
Command-Line Switch:	<b>-sticky</b></pre>
<dl> 
 
<dd>Specifies the &quot;sticky-ness&quot; of the childsite. The default value is nsew, which is the the same behavior of the labeledwidget before this option was added.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::labeledwidget</b> command creates a labeled widget which contains a label and child site. The child site is a frame which can filled with any widget via a derived class or though the use of the childsite method. This class was designed to be a general purpose base class for supporting the combination of label widget and a childsite. The options include the ability to position the label around the childsite widget, modify the font and margin, and control the display of the labels.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::labeledwidget</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for labeledwidget widgets:</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Return the path name of the child site.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::labeledwidget</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::labeledwidget</b> command.  </dd>
</dl> <h2>STATIC METHODS</h2>
<dl> 
<dt><b>iwidgets::Labeledwidget::alignlabels</b> <i>widget</i> ?<i>widget ...</i>?</dt> 
<dd>The alignlabels procedure takes a list of widgets derived from the Labeledwidget class and uses the label margin to make each widget have the same total space for the combination of label and margin. The net effect is to left align the labels. Generally, this method is only useful with a label position of w, which is the default.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>label</b>
Class:	<b>label</b></pre>
<dl> 
 
<dd>The label component provides the label for the labeled widget. See the &quot;label&quot; widget manual entry for details on the label component item.</dd>
</dl>

<pre>Name:	<b>lwchildsite</b>
Class:	<b>frame</b></pre>
<dl> 
 
<dd>The lwchildsite component is the user child site for the labeled widget. See the &quot;frame&quot; widget manual entry for details on the lwchildsite component item.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd>The labeledwidget was primarily meant to be a base class. The ScrolledListBox and EntryField are good examples of derived classes of the labeledwidget class. In order to provide equal support for composite classes, the 'childsite' methods also exists. The following is an example of 'childsite' method usage.</dd>
</dl>
 <pre> package require Iwidgets 4.0
 iwidgets::labeledwidget .lw -labeltext &quot;Canvas Widget&quot; -labelpos s
 pack .lw -fill both -expand yes -padx 10 -pady 10
 set cw [canvas [.lw childsite].c -relief raised -width 200 -height 200]
 pack $cw -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>labeledwidget, widget</p>
