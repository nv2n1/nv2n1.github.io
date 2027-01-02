---
title: "iwidgets_radiobox(3)"
name: "iwidgets_radiobox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_radiobox/"
description: "iwidgets::radiobox – Create and manipulate a radiobox widget"
---

<p>iwidgets::radiobox – Create and manipulate a radiobox widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::radiobox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledframe &lt;- iwidgets::Radiobox</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>borderWidth</b>	<b>cursor</b>	<b>disabledForeground</b>
<b>foreground</b>	<b>relief</b>	<b>selectColor</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>	<b>labelMargin</b>
<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b></pre>
<p>See the &quot;labeledframe&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:   <b>command</b>
Class:  <b>Command</b>
Command-Line Switch:    <b>-command</b></pre>
<dl> 
 
<dd>Specifies a Tcl command procedure to be evaluated following a change in the current radio box selection.</dd>
</dl>

<pre>Name:   <b>orient</b>
Class:  <b>Orient</b>
Command-Line Switch:    <b>-orient</b>
Default Value:	<b>vertical</b></pre>
<dl> 
 
<dd>Specifies the orientation of the radiobuttons within the radiobox. Valid values are either &quot;horizontal&quot; or &quot;vertical&quot;.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::radiobox</b> command creates a radio button box widget capable of adding, inserting, deleting, selecting, and configuring radiobuttons as well as obtaining the currently selected button.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::radiobox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command.</p>
<p>Many of the widget commands for the <b>radiobox</b> take as one argument an indicator of which radiobutton of the radiobox to operate on. These indicators are called <i>indexes</i> and allow reference and manipulation of radiobuttons. Radiobox indexes may be specified in any of the following forms:</p>
<dl> 
<dt><i>number</i></dt> 
<dd>Specifies the radiobutton numerically, where 0 corresponds to the top radiobutton of the radiobox.</dd> 
<dt><b>end</b></dt> 
<dd>Indicates the last radiobutton of the radiobox.</dd> 
<dt><i>pattern</i></dt> 
<dd>If the index doesn't satisfy one of the above forms then this form is used. <i>Pattern</i> is pattern-matched against the tag of each radiobutton in the radiobox, in order from top to bottom, until a matching entry is found. The rules of <b>Tcl_StringMatch</b> are used.  </dd>
</dl> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>add</b> <i>tag</i> ?<i>option value option value</i>?</dt> 
<dd>Adds a new radiobutton to the radiobuttond window on the bottom. The command takes additional options which are passed on to the radiobutton as construction arguments. These include the standard Tk radiobutton options. The tag is returned.</dd> 
<dt><i>pathName </i><b>buttonconfigure</b> <i>index</i> ?<i>options</i>?</dt> 
<dd>This command is similar to the <b>configure</b> command, except that it applies to the options for an individual radiobutton, whereas <b>configure</b>applies to the options for the radiobox as a whole. <i>Options</i> may have any of the values accepted by the <b>add</b> widget command. If <i>options</i> are specified, options are modified as indicated in the command and the command returns an empty string. If no <i>options</i> are specified, returns a list describing the current options for entry <i>index</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list).</dd> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::radiobox</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::radiobox</b> command.</dd> 
<dt><i>pathName </i><b>delete</b> <i>index</i></dt> 
<dd>Deletes a specified radiobutton given an <i>index</i>.</dd> 
<dt><i>pathName </i><b>deselect</b> <i>index</i></dt> 
<dd>Deselects a specified radiobutton given an <i>index</i>.</dd> 
<dt><i>pathName </i><b>flash</b> <i>index</i></dt> 
<dd>Flashes a specified radiobutton given an <i>index</i>.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the tag of the currently selected radiobutton.</dd> 
<dt><i>pathName </i><b>index</b> <i>index</i></dt> 
<dd>Returns the numerical index corresponding to index.</dd> 
<dt><i>pathName </i><b>insert </b><i>index</i> <i>tag</i> ?<i>option value option value ...</i>?</dt> 
<dd>Same as the <b>add</b> command except that it inserts the new radiobutton just before the one given by <i>index</i>, instead of appending to the end of the radiobox. The <i>option</i>, and <i>value</i> arguments have the same interpretation as for the <b>add</b> widget command.</dd> 
<dt><i>pathName </i><b>select</b> <i>index</i></dt> 
<dd>Selects a specified radiobutton given an <i>index</i>.  </dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::radiobox .rb -labeltext Fonts
 .rb add times -text Times
 .rb add helvetica -text Helvetica
 .rb add courier -text Courier
 .rb add symbol -text Symbol
 .rb select courier
 pack .rb -padx 10 -pady 10 -fill both -expand yes</pre> 
 <h2>AUTHOR</h2>
<p>Michael J. McLennan <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>radiobox, widget</p>
