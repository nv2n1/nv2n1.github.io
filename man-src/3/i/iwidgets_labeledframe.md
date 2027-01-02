---
title: "iwidgets_labeledframe(3)"
name: "iwidgets_labeledframe"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_labeledframe/"
description: "iwidgets::labeledframe – Create and manipulate a labeled frame widget"
---

<p>iwidgets::labeledframe – Create and manipulate a labeled frame widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::labeledframe pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Archetype &lt;- iwidgets::Labeledframe</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>borderwidth</b>	<b>cursor</b>
<b>foreground</b>	<b>relief</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>iPadX</b>
Class:	<b>IPad</b>
Command-Line Switch:	<b>-ipadx</b></pre>
<dl> 
 
<dd>Specifies horizontal padding space between the border and the childsite. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 0.</dd>
</dl>

<pre>Name:	<b>iPadY</b>
Class:	<b>IPad</b>
Command-Line Switch:	<b>-ipady</b></pre>
<dl> 
 
<dd>Specifies vertical padding space between the border and the childsite. The value may have any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 0.</dd>
</dl>

<pre>Name:	<b>labelBitmap</b>
Class:	<b>Bitmap</b>
Command-Line Switch:	<b>-labelbitmap</b></pre>
<dl> 
 
<dd>Specifies a bitmap to display in the label, in any of the forms acceptable to <b>Tk_GetBitmap</b>. This option overrides the <i>labeltext</i> option.</dd>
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
 
<dd>Specifies the distance between the inner ede of the hull frames relief, and the label in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10 pixels.</dd>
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

<pre>Name:	<b>labelFont</b>
Class:	<b>Font</b>
Command-Line Switch:	<b>-labelfont</b></pre>
<dl> 
 
<dd>Specifies the font of the label around the childsite.</dd>
</dl>

<pre>Name:	<b>labelPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-labelpos</b></pre>
<dl> 
 
<dd>Specifies the position of the label within the grooved relief of the hull widget. <b> ne, n, nw, se, s, sw, en, e, es, wn, w, ws</b> Default is <b>n</b>.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::labeledframe</b> command creates a hull frame with a grooved relief, a label positioned within the grooved relief of the hull frame, and a frame childsite. The frame childsite can filled with any widget via a derived class or though the use of the childsite method. This class was designed to be a general purpose base class for supporting the combination of labeled frame and a childsite. The options include the ability to position the label at configurable locations within the grooved relief of the hull frame, and control the display of the label.</p> <h2>METHODS</h2>
<p>The <b>iwidgets::labeledframe</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for labeledframe widgets:</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Return the path name of the child site.</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::labeledframe</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::labeledframe</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>label</b>
Class:	<b>label</b></pre>
<dl> 
 
<dd>The label component provides the label for the labeled widget. See the &quot;label&quot; widget manual entry for details on the label component item.</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
 
<dd>The labeledframe was primarily meant to be a base class. The Radiobox is a good example of a derived classe of the labeledframe class. In order to provide equal support for composite classes, the 'childsite' methods also exists. The following is an example of 'childsite' method usage.</dd>
</dl>
 <pre> package require Iwidgets 4.0
 iwidgets::labeledframe .lw -labeltext &quot;Entry Frame&quot; -labelpos n
 pack .lw -fill both -expand yes -padx 10 -pady 10
 set cs [.lw childsite]
 pack [iwidgets::entryfield $cs.entry1 -labeltext &quot;Name:&quot;] -side top -fill x
 pack [iwidgets::spinint $cs.entry2 -labeltext &quot;Number:&quot;] -side top -fill x
 pack [iwidgets::pushbutton $cs.entry3 -text &quot;Details:&quot;] -side top -fill x
</pre>  <h2>AUTHOR</h2>
<p>John A. Tucker</p> <h2>KEYWORDS</h2>
<p>labeledframe, widget</p>
