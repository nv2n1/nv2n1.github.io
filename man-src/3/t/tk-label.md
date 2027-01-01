---
title: "Tk::Label(3)"
name: "tk-label"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-label/"
description: "Tk::Label – Create and manipulate Label widgets"
---

<p>Tk::Label – Create and manipulate Label widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$label = $parent-&gt;Label(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-activebackground</b> <b>-activeforeground</b> <b>-anchor</b> <b>-background</b> <b>-bitmap</b> <b>-borderwidth</b> <b>-compound</b> <b>-cursor</b> <b>-disabledforeground</b> <b>-font</b> <b>-foreground</b> <b>-highlightbackground</b> <b>-highlightcolor</b> <b>-highlightthickness</b> <b>-image</b> <b>-justify</b> <b>-padx</b> <b>-pady</b> <b>-relief</b> <b>-takefocus</b> <b>-text</b> <b>-textvariable</b> <b>-underline</b> <b>-wraplength</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies a desired height for the label. If an image or bitmap is being displayed in the label then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option isn't specified, the label's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd> 
<dt>Name:	<b>state</b></dt> 
 
<dt>Class:	<b>State</b></dt> 
 
<dt>Switch:	<b>-state</b></dt> 
<dd>Specifies one of three states for the label: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the label is displayed using the <b>foreground</b> and <b>background</b> options. In active state the label is displayed using the <b>activeForeground</b> and <b>activeBackground</b> options. In the disabled state the <b>disabledForeground</b> and <b>background</b> options determine how the button is displayed.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies a desired width for the label. If an image or bitmap is being displayed in the label then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in characters. If this option isn't specified, the label's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Label</b> method creates a new window (given by the $widget argument) and makes it into a label widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the label such as its colors, font, text, and initial relief. The <b>label</b> command returns its $widget argument. At the time this command is invoked, there must not exist a window named $widget, but $widget's parent must exist.</p>
<p>A label is a widget that displays a textual string, bitmap or image. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>wrapLength</b> option) and one of the characters may optionally be underlined using the <b>underline</b> option. The label can be manipulated in a few simple ways, such as changing its relief or text, using the commands described below.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Label</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p> <h2>BINDINGS</h2>
<p>When a new label is created, it has no default event bindings: labels are not intended to be interactive.</p> <h2>KEYWORDS</h2>
<p>label, widget</p>
