---
title: "iwidgets_scrolledhtml(3)"
name: "iwidgets_scrolledhtml"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_scrolledhtml/"
description: "iwidgets::scrolledhtml – Create and manipulate a scrolled text widget with the capability of displaying HTML formatted documents."
---

<p>iwidgets::scrolledhtml – Create and manipulate a scrolled text widget with the capability of displaying HTML formatted documents.</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::scrolledhtml pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Labeledwidget &lt;- iwidgets::Scrolledtext &lt;- iwidgets::Scrolledhtml</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activeBackground  background         borderWidth       cursor</b>
<b>exportSelection   foreground         highlightColor    highlightThickness</b>
<b>insertBackground  insertBorderWidth  insertOffTime     insertOnTime</b>
<b>insertWidth       padX               padY              relief</b>
<b>repeatDelay       repeatInterval     selectBackground  selectBorderWidth</b>
<b>selectForeground  setGrid</b> </pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>ASSOCIATED OPTIONS</h2>
<pre><b>activeRelief</b>	<b>elementBorderWidth</b>	<b>jump</b>	<b>troughColor</b></pre>
<p>See the &quot;scrollbar&quot; widget manual entry for details on the above associated options.</p>

<pre><b>spacing1</b>	<b>spacing2</b>	<b>spacing3</b>	<b>state</b>
<b>tabs</b>	<b>wrap</b></pre>
<p>See the &quot;text&quot; widget manual entry for details on the above associated options.</p> <h2>INHERITED OPTIONS</h2>
<pre><b>labelBitmap</b>	<b>labelFont</b>	<b>labelImage</b>	<b>labelMargin</b>
<b>labelPos</b>	<b>labelText</b>	<b>labelVariable</b> 		<b>height</b>
<b>hscrollMode</b>	<b>sbWidth</b>	<b>scrollMargin</b>	<b>visibleitems</b>
<b>vscrollMode</b>	<b>width</b></pre>
<p>See the &quot;scrolledtext&quot; class manual entry for details on the inherited options.</p>

<pre><b>sticky</b></pre>
<p>See the &quot;labeledwidget&quot; class manual entry for details on the inherited options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Name:	<b>feedback</b>
Class:	<b>FeedBack</b>
Command-Line Switch:	<b>-feedback</b></pre>
<dl> 
 
<dd>Specifies the callback command to use to give feedback on current status. The command is executed in the form <i>command</i> <i>&lt;number of</i> <i>characters remaining&gt;</i></dd>
</dl>

<pre>Name:	<b>fixedfont</b>
Class:	<b>FixedFont</b>
Command-Line Switch:	<b>-fixedfont</b></pre>
<dl> 
 
<dd>Specifies the name of the font to be used for fixed-width character text (such as &lt;pre&gt;...&lt;/pre&gt; or &lt;tt&gt;...&lt;/tt&gt;.) The size, style, and other font attributes are determined by the format tags in the document. The default is courier.</dd>
</dl>

<pre>Name:	<b>fontname</b>
Class:	<b>FontName</b>
Command-Line Switch:	<b>-fontname</b></pre>
<dl> 
 
<dd>Specifies the name of the font to be used for normal-width character spaced text. The size, style, and other font attributes are determined by the format tags in the document. The default is times.</dd>
</dl>

<pre>Name:	<b>fontsize</b>
Class:	<b>FontSize</b>
Command-Line Switch:	<b>-fontsize</b></pre>
<dl> 
 
<dd>Specifies the general size of the fonts used. One of small, medium, large, or huge. The default is medium.</dd>
</dl>

<pre>Name:	<b>foreground</b>
Class:	<b>Foreground</b>
Command-Line Switch:	<b>-foreground</b></pre>
<dl> 
 
<dd>Specifies the color of text other than hypertext links, in any of the forms acceptable to <b>Tk_GetColor</b>. This value may be overridden in a particular document by the <i>text</i> attribute of the <b>Body</b> HTML tag.</dd>
</dl>

<pre>Name:	<b>link</b>
Class:	<b>Link</b>
Command-Line Switch:	<b>-link</b></pre>
<dl> 
 
<dd>Specifies the default color of hypertext links in any of the forms acceptable to <b>Tk_GetColor</b>. This value may be overridden in a particular document by the <i>link</i> attribute of the <b>Body</b> HTML tag. The default is blue.</dd>
</dl>

<pre>Name:	<b>linkcommand</b>
Class:	<b>LinkCommand</b>
Command-Line Switch:	<b>-linkcommand</b></pre>
<dl> 
 
<dd>Specifies the command to execute when the user clicks on a hypertext link. Execution is of the form <b>linkcommand href</b>, where <b>href</b> is the value given in the <i>href</i> attribute of the <b>A</b> HTML tag.</dd>
</dl>

<pre>Name:	<b>alink</b>
Class:	<b>alink</b>
Command-Line Switch:	<b>-alink</b></pre>
<dl> 
 
<dd>Specifies the color of hypertext links when the cursor is over the link in any of the forms acceptable to <b>Tk_GetColor</b>. The default is red.</dd>
</dl>

<pre>Name:	<b>textBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-textbackground</b></pre>
<dl> 
 
<dd>Specifies the background color for the text area in any of the forms acceptable to <b>Tk_GetColor</b>. This value may be overridden in a particular document by the <i>bgcolor</i> attribute of the <b>Body</b> HTML tag.</dd>
</dl>

<pre>Name:	<b>unknownimage</b>
Class:	<b>UnknownImage</b>
Command-Line Switch:	<b>-unknownimage</b></pre>
<dl> 
 
<dd>Specifies the name of the image file to display when an <b>img</b> specified in the html document cannot be loaded.</dd>
</dl>

<pre>Name:	<b>update</b>
Class:	<b>Update</b>
Command-Line Switch:	<b>-alink</b></pre>
<dl> 
 
<dd>A boolean value indicating whether to call update during html rendering.</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>iwidgets::scrolledhtml</b> command creates a scrolled text widget with the additional capability to display html formatted documents. An import method is provided to read an html document file, and a render method is provided to display a html formatted text string.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::scrolledhtml</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> <p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for scrolledhtml widgets:</p> <h2>ASSOCIATED METHODS</h2>
<pre><b>bbox</b>	<b>compare</b>	<b>debug</b>	<b>delete</b>	
<b>dlineinfo</b>	<b>get</b>	<b>index</b>	<b>insert</b>
<b>mark</b>	<b>scan</b>	<b>search</b>	<b>see</b>
<b>tag</b>	<b>window</b>	<b>xview</b>	<b>yview</b></pre>
<p>See the &quot;text&quot; manual entry for details on the standard methods.</p> <h2>INHERITED METHODS</h2>
<pre><b>export</b>	<b>clear</b></pre>
<p>See the &quot;scrolledhtml&quot; manual entry for details on the inherited methods.</p>
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>cget</b> <i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledhtml</b> command.</dd> 
<dt><i>pathName</i> <b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>iwidgets::scrolledhtml</b> command.</dd> 
<dt><i>pathName</i> <b>import</b> ?<i>option</i>? <i>href</i></dt> 
<dd>Load html formatted text from a file. <i>Href</i> must exist. If <i>option</i> is -link, <i>href</i> is assumed to be relative to the application's current working directory. Otherwise, <i>href</i> is assumed to be relative to the path of the last page loaded. <i>Href</i> is either a filename, or a reference of the form <i>filename</i>#<i>anchorname</i>. In the latter form, fIFilename and/or <i>anchorname</i> may be empty. If <i>filename</i> is empty, the current document is assumed. If <i>anchorname</i> is empty, the top of the document is assumed.</dd> 
<dt><i>pathName</i> <b>pwd</b></dt> 
<dd>Print the current working directory of the widget, i.e. the directory of the last page loaded.</dd> 
<dt><i>pathName</i> <b>render</b> <i>htmltext</i> ?<i>wd</i>?</dt> 
<dd>Display HTML formatted text <i>htmltext</i>. <i>Wd</i> gives the base path to use for all links and images in the document. <i>Wd</i> defaults to the application's current working directory.</dd> 
<dt><i>pathName</i> <b>title</b></dt> 
<dd>Return the title of the current page, as given in the &lt;title&gt;...&lt;/title&gt; field in the document.  </dd>
</dl> <h2>HTML COMPLIANCE</h2>
<p>This widget is compliant with HTML 3.2 with the following exceptions:</p>
<p>No features requiring a connection to an http server are supported.</p>
<p>Some image alignments aren't supported, because they are not supported by the text widget.</p>
<p>The &lt;br&gt; attributes dealing with image alignments aren't supported.</p>
<p>Automatic table sizing is not supported very well, due to limitations of the text widget</p> <h2>EXAMPLE</h2> <pre> package require Iwidgets 4.0
 option add *textBackground white
 iwidgets::scrolledhtml .sh -fontname helvetica -linkcommand &quot;this import -link&quot;
 pack .sh -padx 10 -pady 10 -fill both -expand yes
 .sh import ~/public_html/index.html</pre>  <h2>BUGS</h2>
<dl> 
 
<dd>Cells in a table can be caused to overlap. ex: <br/> &lt;table border width=&quot;100%&quot;&gt; <br/> &lt;tr&gt;&lt;td&gt;cell1&lt;/td&gt;&lt;td align=right rowspan=2&gt;cell2&lt;/td&gt;&lt;/tr&gt; <br/> &lt;tr&gt;&lt;td colspan=2&gt;cell3 w/ overlap&lt;/td&gt; <br/> &lt;/table&gt; It hasn't been fixed because 1) it's a pain to fix, 2) it will slow tables down by a significant amount, and 3) netscape has the same bug, as of V3.01.</dd>
</dl> <h2>ACKNOWLEDGEMENTS</h2>
<p>Sam Shen</p>
<dl> 
 
<dd>This code is based largely on his tkhtml.tcl code from tk inspect. Tkhtml is copyright 1995 Lawrence Berkeley Laboratory.</dd>
</dl> <h2>AUTHOR</h2>
<p>Kris Raney</p> <h2>KEYWORDS</h2>
<p>scrolledhtml, html, text, widget</p>
