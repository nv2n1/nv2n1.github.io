---
title: "iwidgets_pushbutton(3)"
name: "iwidgets_pushbutton"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_pushbutton/"
description: "iwidgets::pushbutton – Create and manipulate a push button widget"
---

<p>iwidgets::pushbutton – Create and manipulate a push button widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::pushbutton pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Pushbutton</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground       activeForeground       background</b>
<b>bitmap                 borderWidth            command</b>
<b>cursor                 disabledForeground     font</b>
<b>foreground             highlightBackground    highlightColor</b>
<b>highlightThickness     image                  padX</b>
<b>padY                   state                  text</b>
<b>underline              wrapLength</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>defaultRing</b>
Class:	<b>DefaultRing</b>
Command-Line Switch:	<b>-defaultring</b></pre>
<dl> 
 
<dd>Boolean describing whether the button displays its default ring given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is false.</dd>
</dl>

<pre>Name:	<b>defaultRingPad</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-defaultringpad</b></pre>
<dl> 
 
<dd>Specifies the amount of space to be allocated to the indentation of the default ring ring given in any of the forms acceptable to <b>Tcl_GetPixels</b>. The option has no effect if the defaultring option is set to false. The default is 2 pixels.</dd>
</dl>

<pre>Name:	<b>height</b>
Class:	<b>Height</b>
Command-Line Switch:	<b>-height</b></pre>
<dl> 
 
<dd>Specifies the height of the button inclusive of any default ring given in any of the forms acceptable to <b>Tk_GetPixels</b>. A value of zero lets the push button determine the height based on the requested height plus highlightring and defaultringpad.</dd>
</dl>

<pre>Name:	<b>width</b>
Class:	<b>Width</b>
Command-Line Switch:	<b>-width</b></pre>
<dl> 
 
<dd>Specifies the width of the button inclusive of any default ring given in any of the forms acceptable to <b>Tk_GetPixels</b>. A value of zero lets the push button determine the width based on the requested width plus highlightring and defaultringpad.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::pushbutton</b> command creates a push button with an optional default ring used for default designation and traversal.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::pushbutton</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for pushbutton widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>flash</b>	<b>invoke</b></pre>
<p>See the &quot;button&quot; manual entry for details on the associated methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::pushbutton</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::pushbutton</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>pushbutton</b>
Class:	<b>Button</b></pre>
<dl> 
 
<dd>The pushbutton component is the button surrounded by the optional default ring. See the &quot;button&quot; widget manual entry for details on the pushbutton component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Iwidgets 4.0
iwidgets::pushbutton .pb -text &quot;Hello&quot; -command {puts &quot;Hello World&quot;} -defaultring 1
pack .pb -padx 10 -pady 10</pre>  <h2>AUTHOR</h2>
<p>Bret A. Schuhmacher <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>pushbutton, widget</p>
