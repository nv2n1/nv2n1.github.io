---
title: "iwidgets_messagebox(3)"
name: "iwidgets_messagebox"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_messagebox/"
description: "iwidgets::messagebox – Create and manipulate a messagebox text widget"
---

<p>iwidgets::messagebox – Create and manipulate a messagebox text widget</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::messagebox pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledwidget &lt;- iwidgets::Messagebox</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  activeForeground    background  borderWidth</b>
<b>cursor            exportSelection     font        foreground</b>
<b>highlightColor    highlightThickness  padX        padY</b>
<b>relief            setGrid</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>	<b>labelMargin</b>
<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the above associated options.</p>

<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget manual entry for details on the above associated options.</p>

<pre><b>height</b>	<b>hscrollMode</b>	<b>sbWidth</b>	<b>scrollMargin</b>
<b>textBackground</b>	<b>visibleItems</b>	<b>vscrollMode</b>	<b>width</b></pre>
<p>See the &quot;scrolledtext&quot; widget manual entry for details on the above associated options.</p>

<pre><b>spacing1</b>	<b>spacing2</b>	<b>spacing3</b></pre>
<p>See the &quot;text&quot; widget manual entry for details on the above associated options.</p>
 <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>fileName</b>
Class:	<b>FileName</b>
Command-Line Switch:	<b>-filename</b></pre>
<dl> 
 
<dd>Specifies the filename to be displayed in the file selection dialog when it pops up during a save of the messagebox contents operation.</dd>
</dl>

<pre>Name:	<b>maxLines</b>
Class:	<b>MaxLines</b>
Command-Line Switch:	<b>-maxlines</b></pre>
<dl> 
 
<dd>Specifies the maximum number of lines allowed in the text area of the messagebox. When this limit is reached, the oldest line will be deleted such that the total number of lines remains <i>maxlines</i>.</dd>
</dl>

<pre>Name:	<b>saveDir</b>
Class:	<b>SaveDir</b>
Command-Line Switch:	<b>-savedir</b></pre>
<dl> 
 
<dd>Specifies the default directory to display when the file selection dialog pops up during a save of the messagebox contents operation. If this parameter is not specified, then the files in the current working directory are displayed.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::messagebox</b> command creates a scrolled information messages area widget. Message types can be user defined and configured. Their options include foreground, background, font, bell, and their display mode of on or off. This allows message types to defined as needed, removed when no longer so, and modified when necessary. An export method is provided for file I/O.</p>

<p>The number of lines displayed may be limited with the default being 1000. When this limit is reached, the oldest line is removed. A popup menu which appears when the right mouse button has been pressed in the message area has been predefined. The contents of the popup menu by default support clearing the area and saving its contents to a file. Additional operations may be defined or existing operations removed by using the component command to access the popup menu.</p>
 <h2>MESSAGE TYPES</h2>
<p>The display characteristics of messages issued to the messagebox vary with the message type. Types are defined by the user and they may be added, removed, and configured. The options of the message type control the display include the following:</p>
<dl> 
<dt><b>-background </b><i>color</i></dt> 
<dd><i>Color</i> specifies the background color to use for characters associated with the message type. It may have any of the forms accepted by <b>Tk_GetColor</b>.</dd> 
<dt><b>-bell </b><i>boolean</i></dt> 
<dd>Specifies whether or not to ring the bell whenenver a message of this type is issued. <i>Boolean</i> may have any of the forms accepted by <b>Tk_GetBoolean</b>. The default is 0.</dd> 
<dt><b>-font </b><i>fontName</i></dt> 
<dd><i>FontName</i> is the name of a font to use for drawing characters. It may have any of the forms accepted by Tk_GetFontStruct.</dd> 
<dt><b>-foreground </b><i>color</i></dt> 
<dd><i>Color</i> specifies the foreground color to use for characters associated with the message type. It may have any of the forms accepted by <b>Tk_GetColor</b>.</dd> 
<dt><b>-show </b><i>boolean</i></dt> 
<dd>Specifies whether of not to display this message type when issued. <i>Boolean</i> may have any of the forms accepted by <b>Tk_GetBoolean</b>. The default is 1.  </dd>
</dl> <h2>METHODS</h2>
<p>The <b>iwidgets::messagebox</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for messagebox widgets:</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::messagebox</b> command.</dd> 
<dt><i>pathName </i><b>clear</b></dt> 
<dd>Clear the messagebox of all messages.</dd> 
<dt><i>pathName </i><b>export</b> <i>filename</i></dt> 
<dd>Write text to a file. If <i>filename</i> exists then contents are replaced with text widget contents.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::messagebox</b> command.</dd> 
<dt><i>pathName </i><b>type</b> <i>option</i> <i>msgtype</i> ?<i>arg arg ...</i>?</dt> 
<dd>This command is used to manipulate message types. The behavior of the command depends on the option argument that follows the type keyword. The following forms of the command are supported:</dd>
</dl> <dl> 
<dt><i>pathName </i><b>type add</b> <i>msgtype</i> ?<i>option value ...</i>?</dt> 
<dd>Adds a new message type given by <i>msgtype</i> with the display properties defined by the option value pairs. See MESSAGE TYPES for information on the options that are supported.</dd> 
<dt><i>pathName </i><b>type cget</b> <i>msgtype option</i></dt> 
<dd>Returns the value of a configuration option for a message type. <i>Msgtype</i> identifies the message type, and <i>option</i> specifies a particular configuration option, which must be one of the ones listed in the section MESSAGE TYPES.</dd> 
<dt><i>pathName </i><b>type configure </b><i>msgtype</i> ?<i>option value ...</i>?</dt> 
<dd>Query or modify the configuration options for a message type. If no <i>option</i> is specified, returns a list describing all of the available options for the message type <i>msgtype</i>. If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option. If one or more <i>option-value</i> pairs are specified, then the command modifies the given option(s) to have the given value(s); in this case the command returns an empty string. See MESSAGE TYPES for information on the options that are supported. <i>pathName </i><b>type remove</b> <i>msgtype</i> Removes an existing message type given by <i>msgtype</i>.</dd>
</dl> <dl> 
<dt><i>pathName </i><b>issue</b> <i>string</i> <i>?level?</i> <i>?tags?</i></dt> 
<dd>Print a <i>string</i> to the text area at the given level and with any additional tags specified.  </dd>
</dl> <h2>COMPONENTS</h2>
<pre>Name:	<b>itemMenu</b>
Class:	<b>Menu</b></pre>
<dl> 
 
<dd>This is the popup menu that gets displayed when you right-click in the text area of the messagebox. Its contents may be modified via the component command.</dd>
</dl>

<pre>Name:	<b>text</b>
Class:	<b>Scrolledtext</b></pre>
<dl> 
 
<dd>The text component is the scrolledtext widget. See the &quot;scrolledtext&quot; widget manual entry for details on the text component item.</dd>
</dl> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 iwidgets::messagebox .mb -hscrollmode dynamic \
    -labeltext &quot;Messages&quot; -labelpos n \
    -height 120 -width 550 -savedir &quot;/tmp&quot; -textbackground #d9d9d9
 pack .mb -padx 5 -pady 5 -fill both -expand yes
 .mb type add ERROR -background red -foreground white -bell 1
 .mb type add WARNING -background yellow -foreground black
 .mb type add INFO -background white -foreground black
 .mb issue &quot;This is an error message in red with a beep&quot; ERROR
 .mb issue &quot;This warning message in yellow&quot; WARNING
 .mb issue &quot;This is an informational message&quot; INFO</pre>  <h2>AUTHOR</h2>
<p>Alfredo Jahn V <br/>
</p>
<p>Mark L. Ulferts</p> <h2>KEYWORDS</h2>
<p>messagebox, scrolledtext, text, widget</p>
