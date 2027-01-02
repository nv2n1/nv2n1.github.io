---
title: "iwidgets_hyperhelp(3)"
name: "iwidgets_hyperhelp"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_hyperhelp/"
description: "iwidgets::hyperhelp – Create and manipulate a hyperhelp widget"
---

<p>iwidgets::hyperhelp – Create and manipulate a hyperhelp widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::hyperhelp pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Toplevel &lt;- iwidgets::Shell &lt;- iwidgets::Hyperhelp</p> <h2>STANDARD OPTIONS</h2>
<pre><b>activeBackground</b>	<b>background</b>	<b>borderWidth</b>
<b>closecmd</b>	<b>cursor</b>	<b>exportSelection</b>	
<b>foreground</b>	<b>highlightColor</b>	<b>highlightThickness</b>
<b>insertBackground</b>	<b>insertBorderWidth	</b><b>insertOffTime</b>
<b>insertOnTime</b>	<b>insertWidth</b>	<b>padX</b>
<b>padY</b>	<b>relief</b>	<b>repeatDelay</b>
<b>repeatInterval</b>	<b>selectBackground</b>	<b>selectBorderWidth</b>
<b>selectForeground</b>	<b>setGrid</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>hscrollmode</b>	<b>vscrollmode</b>	<b>textbackground</b>	<b>fontname</b>
<b>fontsize</b>	<b>fixedfont</b>	<b>link</b>	<b>linkhighlight</b>
<b>width</b>	<b>height</b>	<b>state</b>	<b>wrap</b>
<b>unknownimage</b></pre>
<p>See the &quot;scrolledhtml&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>modality</b>	<b>title</b> </pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:   <b>topics</b>
Class:  <b>Topics</b>
Command-Line Switch:    <b>-topics</b></pre>
<dl> 
 
<dd>Specifies a list of help topics in the form {?<i>topic</i>? ... }. <i>Topic</i> may either be a topic name, in which case the document associated with the topic should be in the file <b>helpdir</b>/<i>topic</i>.html, or it may be of the form {<i>name</i> <i>file</i>}. In the latter case, <i>name</i> is displayed in the topic menu, and selecting the name loads <i>file</i>. If file has a relative path, it is assumed to be relative to helpdir.</dd>
</dl>

<pre>Name:   <b>helpdir</b>
Class:  <b>Directory</b>
Command-Line Switch:    <b>-helpdir</b></pre>
<dl> 
 
<dd>Specifies the directory where help files are located.</dd>
</dl>

<pre>Name:   <b>closeCmd</b>
Class:  <b>CloseCmd</b>
Command-Line Switch:    <b>-closecmd</b></pre>
<dl> 
 
<dd>Specifies the tcl command to be executed when the close option is selected from the topics menu.</dd>
</dl>

<pre>Name:   <b>maxHistory</b>
Class:  <b>MaxHistory</b>
Command-Line Switch:    <b>-maxhistory</b></pre>
<dl> 
 
<dd>Specifies the maximum number of entries stored in the history list</dd>
</dl>

<pre>Name:   <b>beforelink</b>
Class:  <b>BeforeLink</b>
Command-Line Switch:    <b>-beforelink</b></pre>
<dl> 
 
<dd>Specifies a command to be eval'ed before a new link is displayed. The path of the link to be displayed is appended before evaling the command. A suggested use might be to busy the widget while a new page is being displayed.</dd>
</dl>

<pre>Name:   <b>afterlink</b>
Class:  <b>AfterLink</b>
Command-Line Switch:    <b>-afterlink</b></pre>
<dl> 
 
<dd>Specifies a command to be eval'ed after a new link is completely displayed. The path of the link that was displayed is appended before evaling the command.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::hyperhelp</b> command creates a shell window with a pulldown menu showing a list of topics. The topics are displayed by importing a HTML formatted file named <b>helpdir</b>/<i>topic</i>.html. For a list of supported HTML tags, see <b>scrolledhtml(n)</b>.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::hyperhelp</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for dialog widgets:</p> <h2>INHERITED METHODS</h2>
<pre><b>activate</b>	<b>center</b>	<b>childsite</b>	<b>deactivate</b></pre>
<p>See the &quot;shell&quot; manual entry for details on the above inherited methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::hyperhelp</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::hyperhelp</b> command.</dd> 
<dt><i>pathName</i> <b>showtopic</b> <i>topic</i></dt> 
<dd>Display html file <b>helpdir</b>/<i>topic</i>.html. <i>Topic</i> may optionally be of the form <i>topicname</i>#<i>anchorname</i>. In this form, either <i>topicname</i> or <i>anchorname</i> or both may be empty. If <i>topicname</i> is empty, the current topic is assumed. If <i>anchorname</i> is empty, the top of the document is assumed</dd> 
<dt><i>pathName</i> <b>followlink</b> <i>href</i></dt> 
<dd>Display html file <i>href</i>. <i>Href</i> may be optionally be of the form <i>filename</i>#<i>anchorname</i>. In this form, either <i>filename</i> or <i>anchorname</i> or both may be empty. If <i>filename</i> is empty, the current document is assumed. If <i>anchorname</i> is empty, the top of the document is assumed.</dd> 
<dt><i>pathName</i> <b>forward</b></dt> 
<dd>Display html file one forward in history list, if applicable.</dd> 
<dt><i>pathName</i> <b>back</b></dt> 
<dd>Display html file one back in history list, if applicable.  </dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::hyperhelp .h -topics { Intro Help } -helpdir ~/help
 .h showtopic Intro
 </pre>  <h2>AUTHOR</h2>
<p>Kris Raney</p> <h2>KEYWORDS</h2>
<p>hyperhelp, html, help, shell, widget</p>
