---
title: "Tk::Checkbutton(3)"
name: "tk-checkbutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-checkbutton/"
description: "Tk::Checkbutton – Create and manipulate Checkbutton widgets"
---

<p>Tk::Checkbutton – Create and manipulate Checkbutton widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$checkbutton = $parent-&gt;Checkbutton(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-activebackground</b> <b>-activeforeground</b> <b>-anchor</b> <b>-background</b> <b>-bitmap</b> <b>-borderwidth</b> <b>-compound</b> <b>-cursor</b> <b>-disabledforeground</b> <b>-font</b> <b>-foreground</b> <b>-highlightbackground</b> <b>-highlightcolor</b> <b>-highlightthickness</b> <b>-image</b> <b>-justify</b> <b>-padx</b> <b>-pady</b> <b>-relief</b> <b>-takefocus</b> <b>-text</b> <b>-textvariable</b> <b>-underline</b> <b>-wraplength</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Name:	<b>command</b></dt> 
 
<dt>Class:	<b>Command</b></dt> 
 
<dt>Switch:	<b>-command</b></dt> 
<dd>Specifies a perl/Tk callback to associate with the button. This command is typically invoked when mouse button 1 is released over the button window. The button's global variable (<b>-variable</b> option) will be updated before the command is invoked.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies a desired height for the button. If an image or bitmap is being displayed in the button then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option isn't specified, the button's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd> 
<dt>Name:	<b>indicatorOn</b></dt> 
 
<dt>Class:	<b>IndicatorOn</b></dt> 
 
<dt>Switch:	<b>-indicatoron</b></dt> 
<dd>Specifies whether or not the indicator should be drawn. Must be a proper boolean value. If false, the <b>relief</b> option is ignored and the widget's relief is always sunken if the widget is selected and raised otherwise.</dd> 
<dt>Command-Line Name: <b>-offrelief</b></dt> 
 
<dt>Database Name: <b>offRelief</b></dt> 
 
<dt>Database Class: <b>OffRelief</b></dt> 
<dd>Specifies the relief for the checkbutton when the indicator is not drawn and the checkbutton is off. The default value is <b>raised</b>. By setting this option to <b>flat</b> and setting <b>-indicatoron false -overrelief raised</b>, the effect is achieved of having a flat button that raises on mouse-over and which is depressed when activated. This is the behavior typically exhibited by the Bold, Italic, and Underline checkbuttons on the toolbar of a word-processor, for example.</dd> 
<dt>Name:	<b>offValue</b></dt> 
 
<dt>Class:	<b>Value</b></dt> 
 
<dt>Switch:	<b>-offvalue</b></dt> 
<dd>Specifies value to store in the button's associated variable whenever this button is deselected. Defaults to ``0''.</dd> 
<dt>Name:	<b>onValue</b></dt> 
 
<dt>Class:	<b>Value</b></dt> 
 
<dt>Switch:	<b>-onvalue</b></dt> 
<dd>Specifies value to store in the button's associated variable whenever this button is selected. Defaults to ``1''.</dd> 
<dt>Command-Line Name: <b>-overrelief</b></dt> 
 
<dt>Database Name: <b>overRelief</b></dt> 
 
<dt>Database Class: <b>OverRelief</b></dt> 
<dd>Specifies an alternative relief for the button, to be used when the mouse cursor is over the widget. This option can be used to make toolbar buttons, by configuring <b>-relief flat -overrelief</b> <b>raised</b>. If the value of this option is the empty string, then no alternative relief is used when the mouse cursor is over the button. The empty string is the default value.</dd> 
<dt>Name:	<b>selectColor</b></dt> 
 
<dt>Class:	<b>Background</b></dt> 
 
<dt>Switch:	<b>-selectcolor</b></dt> 
<dd>Specifies a background color to use when the button is selected. If <b>indicatorOn</b> is true then the color applies to the indicator. Under Windows, this color is used as the background for the indicator regardless of the select state. If <b>indicatorOn</b> is false, this color is used as the background for the entire widget, in place of <b>background</b> or <b>activeBackground</b>, whenever the widget is selected. If specified as an empty string then no special color is used for displaying when the widget is selected.</dd> 
<dt>Name:	<b>selectImage</b></dt> 
 
<dt>Class:	<b>SelectImage</b></dt> 
 
<dt>Switch:	<b>-selectimage</b></dt> 
<dd>Specifies an image to display (in place of the <b>image</b> option) when the checkbutton is selected. This option is ignored unless the <b>image</b> option has been specified.</dd> 
<dt>Name:	<b>state</b></dt> 
 
<dt>Class:	<b>State</b></dt> 
 
<dt>Switch:	<b>-state</b></dt> 
<dd>Specifies one of three states for the checkbutton: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the checkbutton is displayed using the <b>foreground</b> and <b>background</b> options. The active state is typically used when the pointer is over the checkbutton. In active state the checkbutton is displayed using the <b>activeForeground</b> and <b>activeBackground</b> options. Disabled state means that the checkbutton should be insensitive: the default bindings will refuse to activate the widget and will ignore mouse button presses. In this state the <b>disabledForeground</b> and <b>background</b> options determine how the checkbutton is displayed.</dd> 
<dt>Name:	<b>variable</b></dt> 
 
<dt>Class:	<b>Variable</b></dt> 
 
<dt>Switch:	<b>-variable</b></dt> 
<dd>Specifies reference to a variable to set to indicate whether or not this button is selected. Defaults to &quot;\$widget-&gt;{'Value'}&quot; member of the widget's hash. In general perl variables are &quot;undef&quot; unless specifically initialized which will not match either default <b>-onvalue</b> or default <b>-offvalue</b>.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies a desired width for the button. If an image or bitmap is being displayed in the button then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in characters. If this option isn't specified, the button's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Checkbutton</b> method creates a new window (given by the $widget argument) and makes it into a checkbutton widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the checkbutton such as its colors, font, text, and initial relief. The <b>checkbutton</b> command returns its $widget argument. At the time this command is invoked, there must not exist a window named $widget, but $widget's parent must exist.</p>
<p>A checkbutton is a widget that displays a textual string, bitmap or image and a square called an <i>indicator</i>. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>wrapLength</b> option) and one of the characters may optionally be underlined using the <b>underline</b> option. A checkbutton has all of the behavior of a simple button, including the following: it can display itself in either of three different ways, according to the <b>state</b> option; it can be made to appear raised, sunken, or flat; it can be made to flash; and it invokes a perl/Tk callback whenever mouse button 1 is clicked over the checkbutton.</p>
<p>In addition, checkbuttons can be <i>selected</i>. If a checkbutton is selected then the indicator is normally drawn with a selected appearance, and a Tcl variable associated with the checkbutton is set to a particular value (normally 1). Under Unix, the indicator is drawn with a sunken relief and a special color. Under Windows, the indicator is drawn with a check mark inside. If the checkbutton is not selected, then the indicator is drawn with a deselected appearance, and the associated variable is set to a different value (typically 0). Under Unix, the indicator is drawn with a raised relief and no special color. Under Windows, the indicator is drawn without a check mark inside. By default, the name of the variable associated with a checkbutton is the same as the <i>name</i> used to create the checkbutton. The variable name, and the ``on'' and ``off'' values stored in it, may be modified with options on the command line or in the option database. Configuration options may also be used to modify the way the indicator is displayed (or whether it is displayed at all). By default a checkbutton is configured to select and deselect itself on alternate button clicks. In addition, each checkbutton monitors its associated variable and automatically selects and deselects itself when the variables value changes to and from the button's ``on'' value.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Checkbutton</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The widget also inherits all the methods provided by the generic Tk::Widget class.</p>
<p>The following additional methods are available for checkbutton widgets:</p>
<dl> 
<dt><i>$checkbutton</i><i></i>-&gt;<b>deselect</b></dt> 
<dd>Deselects the checkbutton and sets the associated variable to its ``off'' value.</dd> 
<dt><i>$checkbutton</i><i></i>-&gt;<b>flash</b></dt> 
<dd>Flashes the checkbutton. This is accomplished by redisplaying the checkbutton several times, alternating between active and normal colors. At the end of the flash the checkbutton is left in the same normal/active state as when the command was invoked. This command is ignored if the checkbutton's state is <b>disabled</b>.</dd> 
<dt><i>$checkbutton</i><i></i>-&gt;<b>invoke</b></dt> 
<dd>Does just what would have happened if the user invoked the checkbutton with the mouse: toggle the selection state of the button and invoke the perl/Tk callback associated with the checkbutton, if there is one. The return value is the return value from the perl/Tk callback, or an empty string if there is no command associated with the checkbutton. This command is ignored if the checkbutton's state is <b>disabled</b>.</dd> 
<dt><i>$checkbutton</i><i></i>-&gt;<b>select</b></dt> 
<dd>Selects the checkbutton and sets the associated variable to its ``on'' value.</dd> 
<dt><i>$checkbutton</i><i></i>-&gt;<b>toggle</b></dt> 
<dd>Toggles the selection state of the button, redisplaying it and modifying its associated variable to reflect the new state.</dd>
</dl> <h2>BINDINGS</h2>
<p>Tk automatically creates class bindings for checkbuttons that give them the following default behavior:</p>
<dl> 
<dt>[1]</dt> 
<dd>On Unix systems, a checkbutton activates whenever the mouse passes over it and deactivates whenever the mouse leaves the checkbutton. On Mac and Windows systems, when mouse button 1 is pressed over a checkbutton, the button activates whenever the mouse pointer is inside the button, and deactivates whenever the mouse pointer leaves the button.</dd> 
<dt>[2]</dt> 
<dd>When mouse button 1 is pressed over a checkbutton, it is invoked (its selection state toggles and the command associated with the button is invoked, if there is one).</dd> 
<dt>[3]</dt> 
<dd>When a checkbutton has the input focus, the space key causes the checkbutton to be invoked. Under Windows, there are additional key bindings; plus (+) and equal (=) select the button, and minus (-) deselects the button. <p>If the checkbutton's state is <b>disabled</b> then none of the above actions occur: the checkbutton is completely non-responsive.</p> <p>The behavior of checkbuttons can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>checkbutton, widget</p>
