---
title: "iwidgets_dialog(3)"
name: "iwidgets_dialog"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_dialog/"
description: "iwidgets::dialog – Create and manipulate a dialog widget"
---

<p>iwidgets::dialog – Create and manipulate a dialog widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::dialog pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Dialogshell &lt;- iwidgets::Dialog</p> <h2>STANDARD OPTIONS</h2>
<pre><b>background</b>	<b>cursor</b>	<b>foreground</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>buttonBoxPadX</b>	<b>buttonBoxPadY</b> 	<b>buttonBoxPos</b>	<b>padX</b>
<b>padY</b>	<b>separator</b>	<b>thickness</b>	</pre>
<p>See the &quot;dialogshell&quot; manual entry for details on the above inherited options.</p>

<pre><b>height</b>	<b>master</b>	<b>modality</b>	<b>width</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited options.</p>

<pre><b>title</b> </pre>
<p>See the &quot;Toplevel&quot; manual entry for details on the above inherited options.</p>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::dialog</b> command creates a dialog box providing standard buttons and a child site for use in derived classes. The buttons include ok, apply, cancel, and help. Methods and Options exist to configure the buttons and their containing box.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::dialog</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for dialog widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>add</b>	<b>buttonconfigure</b>	<b>default</b>	<b>hide</b>
<b>index</b>	<b>insert</b>	<b>invoke</b>	<b>show</b></pre>
<p>See the &quot;buttonbox&quot; manual entry for details on the above inherited methods.</p>

<pre><b>childsite</b>	</pre>
<p>See the &quot;dialogshell&quot; manual entry for details on the above inherited methods.</p>

<pre><b>activate</b>	<b>center</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dialog</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::dialog</b> command.  </dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::dialog .d -modality global
 .d buttonconfigure OK -command {puts OK; .d deactivate 1}
 .d buttonconfigure Apply -command {puts Apply}
 .d buttonconfigure Cancel -command {puts Cancel; .d deactivate 0}
 .d buttonconfigure Help -command {puts Help}
 
 listbox [.d childsite].lb -relief sunken
 pack [.d childsite].lb -expand yes -fill both
 if {[.d activate]} {
     puts &quot;Exit via OK button&quot;
 } else {
     puts &quot;Exit via Cancel button&quot;
 }</pre>  <h2>AUTHOR</h2>
<p>Mark L. Ulferts <br/>
</p>
<p>Bret A. Schuhmacher</p> <h2>KEYWORDS</h2>
<p>dialog, dialogshell, shell, widget</p>
