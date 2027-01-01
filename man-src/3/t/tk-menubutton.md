---
title: "Tk::Menubutton(3)"
name: "tk-menubutton"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-menubutton/"
description: "Tk::Menubutton – Create and manipulate Menubutton widgets"
---

<p>Tk::Menubutton – Create and manipulate Menubutton widgets</p> <h2>SYNOPSIS</h2>
<pre><code>$menubutton = $parent-&gt;Menubutton(?options?);</code></pre><h2>STANDARD OPTIONS</h2>
<p><b>-activebackground</b>	<b>-cursor</b>	<b>-highlightthickness</b>	<b>-takefocus</b> <b>-activeforeground</b>	<b>-disabledforeground</b>	<b>-image</b>	<b>-text</b> <b>-anchor</b>	<b>-font</b>	<b>-justify</b>	<b>-textvariable</b> <b>-background</b>	<b>-foreground</b>	<b>-padx</b>	<b>-underline</b> <b>-bitmap</b>	<b>-highlightbackground</b>	<b>-pady</b>	<b>-wraplength</b> <b>-borderwidth</b>	<b>-highlightcolor</b>	<b>-relief</b></p>
<p>See Tk::options for details of the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<dl> 
<dt>Command-Line Name: <b>-compound</b></dt> 
 
<dt>Database Name: <b>compound</b></dt> 
 
<dt>Database Class: <b>Compound</b></dt> 
<dd>Specifies whether the button should display both an image and text, and if so, where the image should be placed relative to the text. Valid values for this option are <b>bottom</b>, <b>center</b>, <b>left</b>, <b>none</b>, <b>right</b> and <b>top</b>. The default value is <b>none</b>, meaning that the button will display either an image or text, depending on the values of the -image and -bitmap options.</dd> 
<dt>Name:	<b>direction</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-direction</b></dt> 
<dd>Specifies where the menu is going to be popup up. <b>above</b> tries to pop the menu above the menubutton. <b>below</b> tries to pop the menu below the menubutton. <b>left</b> tries to pop the menu to the left of the menubutton. <b>right</b> tries to pop the menu to the right of the menu button. <b>flush</b> pops the menu directly over the menubutton.</dd> 
<dt>Name:	<b>height</b></dt> 
 
<dt>Class:	<b>Height</b></dt> 
 
<dt>Switch:	<b>-height</b></dt> 
<dd>Specifies a desired height for the menubutton. If an image or bitmap is being displayed in the menubutton then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option isn't specified, the menubutton's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd> 
<dt>Name:	<b>indicatorOn</b></dt> 
 
<dt>Class:	<b>IndicatorOn</b></dt> 
 
<dt>Switch:	<b>-indicatoron</b></dt> 
<dd>The value must be a proper boolean value. If it is true then a small indicator rectangle will be displayed on the right side of the menubutton and the default menu bindings will treat this as an option menubutton. If false then no indicator will be displayed.</dd> 
<dt>Name:	<b>menu</b></dt> 
 
<dt>Class:	<b>MenuName</b></dt> 
 
<dt>Switch:	<b>-menu</b></dt> 
<dd>Specifies the path name of the menu associated with this menubutton. The menu must be a child of the menubutton.</dd> 
<dt>Name:	<b>state</b></dt> 
 
<dt>Class:	<b>State</b></dt> 
 
<dt>Switch:	<b>-state</b></dt> 
<dd>Specifies one of three states for the menubutton: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the menubutton is displayed using the <b>foreground</b> and <b>background</b> options. The active state is typically used when the pointer is over the menubutton. In active state the menubutton is displayed using the <b>activeForeground</b> and <b>activeBackground</b> options. Disabled state means that the menubutton should be insensitive: the default bindings will refuse to activate the widget and will ignore mouse button presses. In this state the <b>disabledForeground</b> and <b>background</b> options determine how the button is displayed.</dd> 
<dt>Name:	<b>width</b></dt> 
 
<dt>Class:	<b>Width</b></dt> 
 
<dt>Switch:	<b>-width</b></dt> 
<dd>Specifies a desired width for the menubutton. If an image or bitmap is being displayed in the menubutton then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in characters. If this option isn't specified, the menubutton's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>Menubutton</b> method creates a new window (given by the $widget argument) and makes it into a menubutton widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the menubutton such as its colors, font, text, and initial relief. The <b>menubutton</b> command returns its $widget argument. At the time this command is invoked, there must not exist a window named $widget, but $widget's parent must exist.</p>
<p>A menubutton is a widget that displays a textual string, bitmap, or image and is associated with a menu widget. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>wrapLength</b> option) and one of the characters may optionally be underlined using the <b>underline</b> option. In normal usage, pressing mouse button 1 over the menubutton causes the associated menu to be posted just underneath the menubutton. If the mouse is moved over the menu before releasing the mouse button, the button release causes the underlying menu entry to be invoked. When the button is released, the menu is unposted.</p>
<p>Menubuttons are typically organized into groups called menu bars that allow scanning: if the mouse button is pressed over one menubutton (causing it to post its menu) and the mouse is moved over another menubutton in the same menu bar without releasing the mouse button, then the menu of the first menubutton is unposted and the menu of the new menubutton is posted instead.</p>
<p>There are several interactions between menubuttons and menus; see the <b>menu</b> manual entry for information on various menu configurations, such as pulldown menus and option menus.</p> <h2>WIDGET METHODS</h2>
<p>The <b>Menubutton</b> method creates a widget object. This object supports the <b>configure</b> and <b>cget</b> methods described in Tk::options which can be used to enquire and modify the options described above. The <b>menu</b> method returns the menu associated with the widget. The widget also inherits all the methods provided by the generic Tk::Widget class.</p> <h2>DEFAULT BINDINGS</h2>
<p>Tk automatically creates class bindings for menubuttons that give them the following default behavior:</p>
<dl> 
<dt>[1]</dt> 
<dd>A menubutton activates whenever the mouse passes over it and deactivates whenever the mouse leaves it.</dd> 
<dt>[2]</dt> 
<dd>Pressing mouse button 1 over a menubutton posts the menubutton: its relief changes to raised and its associated menu is posted under the menubutton. If the mouse is dragged down into the menu with the button still down, and if the mouse button is then released over an entry in the menu, the menubutton is unposted and the menu entry is invoked.</dd> 
<dt>[3]</dt> 
<dd>If button 1 is pressed over a menubutton and then released over that menubutton, the menubutton stays posted: you can still move the mouse over the menu and click button 1 on an entry to invoke it. Once a menu entry has been invoked, the menubutton unposts itself.</dd> 
<dt>[4]</dt> 
<dd>If button 1 is pressed over a menubutton and then dragged over some other menubutton, the original menubutton unposts itself and the new menubutton posts.</dd> 
<dt>[5]</dt> 
<dd>If button 1 is pressed over a menubutton and released outside any menubutton or menu, the menubutton unposts without invoking any menu entry.</dd> 
<dt>[6]</dt> 
<dd>When a menubutton is posted, its associated menu claims the input focus to allow keyboard traversal of the menu and its submenus. See the <b>menu</b> documentation for details on these bindings.</dd> 
<dt>[7]</dt> 
<dd>If the <b>underline</b> option has been specified for a menubutton then keyboard traversal may be used to post the menubutton: Alt+<i>x</i>, where <i>x</i> is the underlined character (or its lower-case or upper-case equivalent), may be typed in any window under the menubutton's toplevel to post the menubutton.</dd> 
<dt>[8]</dt> 
<dd>The F10 key may be typed in any window to post the first menubutton under its toplevel window that isn't disabled.</dd> 
<dt>[9]</dt> 
<dd>If a menubutton has the input focus, the space and return keys post the menubutton. <p>If the menubutton's state is <b>disabled</b> then none of the above actions occur: the menubutton is completely non-responsive.</p> <p>The behavior of menubuttons can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>menubutton, widget</p>
