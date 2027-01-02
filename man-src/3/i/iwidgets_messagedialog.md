---
title: "iwidgets_messagedialog(3)"
name: "iwidgets_messagedialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_messagedialog/"
description: "iwidgets::messagedialog – Create and manipulate a message dialog widget"
---

<p>iwidgets::messagedialog – Create and manipulate a message dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::messagedialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell &lt;- iwidgets::Dialog &lt;- iwidgets::Messagedialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>bitmap</b>	<b>cursor</b>	<b>font</b>
<b>foreground</b>	<b>image</b>	<b>text</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b>	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b>	</pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>master</b>	<b>modality</b></pre>
<p>See the &quot;shell&quot; widget manual entry for details on the above inherited options.</p>

<pre><b>title</b></pre>
<p>See the &quot;Toplevel&quot; widget manual entry for details on the above inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>imagePos</b>
Class:	<b>Position</b>
Command-Line Switch:	<b>-imagepos</b></pre>
<dl> 
 
<dd>Specifies the image position relative to the message text: <b>n</b>, <b>s</b>, <b>e</b>, or <b>w</b>. The default is w.</dd>
</dl>

<pre>Name:	<b>textPadX</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-textpadx</b></pre>
<dl> 
 
<dd>Specifies a non-negative value indicating how much extra space to request for the message text in the X direction. The value may have any of the forms acceptable to Tk_GetPixels.</dd>
</dl>

<pre>Name:	<b>textPadY</b>
Class:	<b>Pad</b>
Command-Line Switch:	<b>-textpady</b></pre>
<dl> 
 
<dd>Specifies a non-negative value indicating how much extra space to request for the message text in the X direction. The value may have any of the forms acceptable to Tk_GetPixels.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::messagedialog</b> command creates a message dialog composite widget. The messagedialog is derived from the Dialog class and is composed of an image and associated message text with commands to manipulate the dialog buttons.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::messagedialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for messagedialog widgets:</p>
 <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>insert</b>	<b>invoke</b>	<b>show</b></pre>
<p>See the &quot;buttonbox&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>childsite</b>	</pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;dialogshell&quot; widget manual entry for details on the above inherited methods.</p> <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::messagedialog</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::messagedialog</b> command.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>image</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The image component is the bitmap or image of the message dialog. See the &quot;label&quot; widget manual entry for details on the image component item.</dd>
</dl>

<pre>Name:	<b>message</b>
Class:	<b>Label</b></pre>
<dl> 
 
<dd>The message component provides the textual portion of the message dialog. See the &quot;label&quot; widget manual entry for details on the message component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 #
 # Standard question message dialog used for confirmation.
 #
 iwidgets::messagedialog .md -title &quot;Message Dialog&quot; -text &quot;Are you sure ?&quot; \
	-bitmap questhead -modality global
 .md buttonconfigure OK -text Yes
 .md buttonconfigure Cancel -text No
 if {[.md activate]} {
    .md configure -text &quot;Are you really sure ?&quot;
    if {[.md activate]} {
	puts stdout &quot;Yes&quot;
    } else {
	puts stdout &quot;No&quot;
    }
 } else {
    puts stdout &quot;No&quot;
 }
 destroy .md
 #
 # Copyright notice with automatic deactivation.
 #
 iwidgets::messagedialog .cr -title &quot;Copyright&quot; -bitmap @dsc.xbm -imagepos n \
     -text &quot;Copyright 1995 DSC Communications Corporation\n \
	    All rights reserved&quot;
 
 .cr hide Cancel
 .cr activate
 after 10000 &quot;.cr deactivate&quot;</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>messagedialog, dialog, dialogshell, shell, widget</p>
