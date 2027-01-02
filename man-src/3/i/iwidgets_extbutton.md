---
title: "iwidgets_extbutton(3)"
name: "iwidgets_extbutton"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iwidgets_extbutton/"
description: "iwidgets::extbutton – Extends the behavior of the Tk button by allowing a bitmap or image to coexist with text."
---

<p>iwidgets::extbutton – Extends the behavior of the Tk button by allowing a bitmap or image to coexist with text.</p> <h2>SYNOPSIS</h2>
<pre><code>iwidgets::extbutton pathName ?options?</code></pre><h2>INHERITANCE</h2>
<p>itk::Widget &lt;- iwidgets::Extbutton</p> <h2>STANDARD OPTIONS</h2>
<pre><b></b>
<b>activebackground    activeforeground  bitmap</b>
<b>background          bd                cursor</b>
<b>disabledforeground  font              foreground</b>
<b>image               justify           relief      text</b></pre>
<p>See the &quot;options&quot; manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>

<pre>Name:	<b>bitmapforeground</b>
Class:	<b>Foreground</b>
Command-Line Switch:	<b>-bitmapforeground</b></pre>
<dl> 
 
<dd>Configures the foreground color of the bitmap.</dd>
</dl>

<pre>Name:	<b>command</b>
Class:	<b>Command</b>
Command-Line Switch:	<b>-command</b></pre>
<dl> 
 
<dd>Associate a command with the extbutton. Simulates a Tk button's -command option. Invoked by either &lt;1&gt; events or by explicitly calling the public invoke() method.</dd>
</dl>

<pre>Name:   <b>defaultring</b>
Class:  <b>DefaultRing</b>
Command-Line Switch:    <b>-defaultring</b></pre>
<dl> 
 
<dd>Boolean describing whether the extbutton displays its default ring given in any of the forms acceptable to <b>Tcl_GetBoolean</b>. The default is false.</dd>
</dl>

<pre>Name:   <b>defaultringpad</b>
Class:  <b>Pad</b>
Command-Line Switch:    <b>-defaultringpad</b></pre>
<dl> 
 
<dd>Specifies the amount of space to be allocated to the indentation of the default ring ring given in any of the forms acceptable to <b>Tcl_GetPixels</b>. The option has no effect if the defaultring option is set to false. The default is 4 pixels.</dd>
</dl>

<pre>Name:   <b>imagePos</b>
Class:  <b>Position</b>
Command-Line Switch:    <b>-imagepos</b></pre>
<dl> 
 
<dd>Specifies the image position relative to the message text: <b>n</b>, <b>ne</b>, <b>nw</b>, <b>s</b>, <b>se</b>, <b>sw</b>, <b>w</b>, <b>wn</b>, <b>ws</b>, <b>e</b>, <b>en</b>, or <b>es</b>. The default is w.</dd>
</dl>

<pre>Name:	<b>ringBackground</b>
Class:	<b>Background</b>
Command-Line Switch:	<b>-ringbackground</b></pre>
<dl> 
 
<dd>Configures the background color of the default ring frame (if -defaultring is set to boolean true).</dd>
</dl>

 <h2>DESCRIPTION</h2>
<p>The <b>extbutton</b> extends the behavior of the atomic Tk button by allowing text and an image or bitmap to coexist. The user may use the -image or -bitmap options to specify an image as well as the -imagepos option to specify image position relative to the text. Note that the extbutton is not intended to be used without an image/bitmap. There will be an emtpy space next to the text if no image/bitmap is specified.</p>
 <h2>METHODS</h2>
<p>The <b>iwidgets::extbutton</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg arg ...</i>?</pre> 
 <h2>INHERITED METHODS</h2>
<p>Each of the following methods are inherited from itk::Archetype. See that man page for details.</p> <pre><i>pathName </i><b>cget</b>
<i>pathName </i><b>component</b>
<i>pathName </i><b>config</b>
<i>pathName </i><b>configure</b></pre> 
 <h2>WIDGET-SPECIFIC METHODS</h2>
<dl> 
<dt><i>pathName </i><b>invoke</b></dt> 
<dd>Evaluates the command fragment associated with the -command option.</dd> 
<dt><i>pathName </i><b>flash</b></dt> 
<dd>Simulates the Tk button's flash command.</dd>
</dl>

 <h2>EXAMPLES</h2> <pre>package require Iwidgets 4.0
iwidgets::extbutton .eb -text &quot;Bitmap example&quot; -bitmap info \
  -background bisque -activeforeground red -bitmapforeground blue \
  -defaultring 1 -command {puts &quot;Bisque is beautiful&quot;}
pack .eb -expand 1
iwidgets::extbutton .eb -text &quot;Image example&quot; -relief ridge -image \
  [image create photo -file $itk::library/../iwidgets/demos/images/clear.gif] \
  -font 9x15bold -background lightgreen -imagepos e \
  -activebackground lightyellow
pack .eb -expand 1</pre>  <h2>AUTHOR</h2>
<p>Chad Smith</p> <h2>KEYWORDS</h2>
<p>button, pushbutton</p>
