---
title: "iwidgets_dialogshell(3)"
name: "iwidgets_dialogshell"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_dialogshell/"
description: "iwidgets::dialogshell – Create and manipulate a dialog shell widget"
---

<p>iwidgets::dialogshell – Create and manipulate a dialog shell widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::dialogshell pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b>	<b>foreground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited options.</p>

<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; manual entry for details on the above inherited options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>buttonBoxPadX</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-buttonboxpadx</b></pre>
<dl> 
 
<dd>Specifies a non-negative padding distance to leave between the button group and the outer edge of the button box in the x direction. The value may be given in any of the forms accpetable to <b>Tk_GetPixels</b>. The default is 5 pixels.</dd>
</dl>

<pre>Name:	<b>buttonBoxPadY</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-buttonboxpady</b></pre>
<dl> 
 
<dd>Specifies a non-negative padding distance to leave between the button group and the outer edge of the button box in the y direction. The value may be given in any of the forms accpetable to <b>Tk_GetPixels</b>. The default is 5 pixels.</dd>
</dl>

<pre>Name:	<b>buttonBoxPos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-buttonboxpos</b></pre>
<dl> 
 
<dd>Attaches buttons to the given side of the dialog: <b>n</b>, <b>s</b>, <b>e</b> or <b>w</b>. The default is s.</dd>
</dl>

<pre>Name:	<b>padX</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-padx</b></pre>
<dl> 
 
<dd>Specifies a padding distance for the childsite in the X-direction in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10.</dd>
</dl>

<pre>Name:	<b>padY</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-pady</b></pre>
<dl> 
 
<dd>Specifies a padding distance for the childsite in the Y-direction in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 10.</dd>
</dl>

<pre>Name:	<b>separator</b>
Class:	<b>Separator</b>
Command-Line Switch:	<b>-separator</b></pre>
<dl> 
 
<dd>Specifies whether a line is drawn to separate the buttons from the dialog box contents in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is true.</dd>
</dl>

<pre>Name:	<b>thickness</b>
Class:	<b>Thickness</b>
Command-Line Switch:	<b>-thickness</b></pre>
<dl> 
 
<dd>Specifies the thickness of the separator in any of the forms acceptable to <b>Tk_GetPixels</b>. The default is 3 pixels.   </dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::dialogshell</b> command creates a dialog shell which is a top level widget composed of a button box, separator, and child site area. The class also has methods to control button construction.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::dialogshell</b> command create a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for dialogshell widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited methods.</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>delete</b>
<b>hide</b>	<b>index</b>	<b>insert</b>	<b>invoke</b>
<b>show</b></pre>
<p>See the &quot;buttonbox&quot; manual entry for details on the associated methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dialogshell</b> command.</dd> 
<dt><i>pathName </i><b>childsite</b></dt> 
<dd>Returns the pathname of the child site widget.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dialogshell</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>dschildsite</b>
Class:	<b>frame</b></pre>
<dl> 
 
<dd>The dschildsite component is the user child site for the dialog shell. See the &quot;frame&quot; widget manual entry for details on the dschildsite component item.</dd>
</dl>

<pre>Name:	<b>separator</b>
Class:	<b>frame</b></pre>
<dl> 
 
<dd>The separator component devides the area between the user child site and the button box. See the &quot;frame&quot; widget manual entry for details on the separator component item.</dd>
</dl>

<pre>Name:	<b>bbox</b>
Class:	<b>ButtonBox</b></pre>
<dl> 
 
<dd>The bbox component is the button box containing the buttons for the dialog shell. See the &quot;ButtonBox&quot; widget manual entry for details on the bbox component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::dialogshell .ds -modality none
 
 .ds add OK -text &quot;OK&quot; 
 .ds add Cancel -text &quot;Cancel&quot;
 .ds default OK
 
 .ds activate</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>dialogshell, dialog, shell, widget</p>
