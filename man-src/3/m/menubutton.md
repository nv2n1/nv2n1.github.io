---
title: "menubutton(3)"
name: "menubutton"
section: "3"
letter: "m"
url: "/docs/linux/man/3-menubutton/"
description: "menubutton – Create and manipulate 'menubutton' pop-up menu indicator widgets"
---

<p>menubutton – Create and manipulate 'menubutton' pop-up menu indicator widgets</p> <h2>SYNOPSIS</h2>
<pre><code>menubutton pathName ?options?</code></pre><h2>STANDARD OPTIONS</h2>
<pre><b>-activebackground	-disabledforeground	-padx</b>
<b>-activeforeground	-font	-pady</b>
<b>-anchor	-foreground	-relief</b>
<b>-background	-highlightbackground	-takefocus</b>
<b>-bitmap	-highlightcolor	-text</b>
<b>-borderwidth	-highlightthickness	-textvariable</b>
<b>-cursor	-image	-underline</b>
<b>-compound	-justify	-wraplength</b></pre>
<p>See the <b>options</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-direction</b>
Database Name:	<b>direction</b>
Database Class:	<b>Direction</b></pre>
<dl> 
 
<dd>Specifies where the menu is going to be popup up. <b>above</b> tries to pop the menu above the menubutton. <b>below</b> tries to pop the menu below the menubutton. <b>left</b> tries to pop the menu to the left of the menubutton. <b>right</b> tries to pop the menu to the right of the menu button. <b>flush</b> pops the menu directly over the menubutton. In the case of <b>above</b> or <b>below</b>, the direction will be reversed if the menu would show offscreen.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies a desired height for the menubutton. If an image or bitmap is being displayed in the menubutton then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in lines of text. If this option is not specified, the menubutton's desired height is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl>

<pre>Command-Line Name:	<b>-indicatoron</b>
Database Name:	<b>indicatorOn</b>
Database Class:	<b>IndicatorOn</b></pre>
<dl> 
 
<dd>The value must be a proper boolean value. If it is true then a small indicator rectangle will be displayed on the right side of the menubutton and the default menu bindings will treat this as an option menubutton. If false then no indicator will be displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-menu</b>
Database Name:	<b>menu</b>
Database Class:	<b>MenuName</b></pre>
<dl> 
 
<dd>Specifies the path name of the menu associated with this menubutton. The menu must be a child of the menubutton.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>Specifies one of three states for the menubutton: <b>normal</b>, <b>active</b>, or <b>disabled</b>. In normal state the menubutton is displayed using the <b>foreground</b> and <b>background</b> options. The active state is typically used when the pointer is over the menubutton. In active state the menubutton is displayed using the <b>-activeforeground</b> and <b>-activebackground</b> options. Disabled state means that the menubutton should be insensitive: the default bindings will refuse to activate the widget and will ignore mouse button presses. In this state the <b>-disabledforeground</b> and <b>-background</b> options determine how the button is displayed.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies a desired width for the menubutton. If an image or bitmap is being displayed in the menubutton then the value is in screen units (i.e. any of the forms acceptable to <b>Tk_GetPixels</b>); for text it is in characters. If this option is not specified, the menubutton's desired width is computed from the size of the image or bitmap or text being displayed in it.</dd>
</dl> <h2>INTRODUCTION</h2>
<p>The <b>menubutton</b> command creates a new window (given by the <i>pathName</i> argument) and makes it into a menubutton widget. Additional options, described above, may be specified on the command line or in the option database to configure aspects of the menubutton such as its colors, font, text, and initial relief. The <b>menubutton</b> command returns its <i>pathName</i> argument. At the time this command is invoked, there must not exist a window named <i>pathName</i>, but <i>pathName</i>'s parent must exist.</p>
<p>A menubutton is a widget that displays a textual string, bitmap, or image and is associated with a menu widget. If text is displayed, it must all be in a single font, but it can occupy multiple lines on the screen (if it contains newlines or if wrapping occurs because of the <b>-wraplength</b> option) and one of the characters may optionally be underlined using the <b>-underline</b> option. In normal usage, pressing mouse button 1 over the menubutton causes the associated menu to be posted just underneath the menubutton. If the mouse is moved over the menu before releasing the mouse button, the button release causes the underlying menu entry to be invoked. When the button is released, the menu is unposted.</p>
<p>Menubuttons are used to construct a <b>tk_optionMenu</b>, which is the preferred mechanism for allowing a user to select one item from a list on macOS.</p>
<p>Menubuttons were also typically organized into groups called menu bars that allow scanning: if the mouse button is pressed over one menubutton (causing it to post its menu) and the mouse is moved over another menubutton in the same menu bar without releasing the mouse button, then the menu of the first menubutton is unposted and the menu of the new menubutton is posted instead. <i>This use is deprecated</i> in favor of setting a <b>menu</b> directly as a menubar; see the <b>toplevel</b>'s <b>-menu</b> option for how to do that.</p>
<p>There are several interactions between menubuttons and menus; see the <b>menu</b> manual entry for information on various menu configurations, such as pulldown menus and option menus.</p> <h2>WIDGET COMMAND</h2>
<p>The <b>menubutton</b> command creates a new Tcl command whose name is <i>pathName</i>. This command may be used to invoke various operations on the widget. It has the following general form:</p> <pre><i>pathName option </i>?<i>arg ...</i>?</pre><p><i>Option</i> and the <i>arg</i>s determine the exact behavior of the command. The following commands are possible for menubutton widgets:</p><dl> 
<dt><i>pathName </i><b>cget </b><i>option</i></dt> 
<dd>Returns the current value of the configuration option given by <i>option</i>. <i>Option</i> may have any of the values accepted by the <b>menubutton</b> command.</dd> 
<dt><i>pathName </i><b>configure</b> ?<i>option</i>? ?<i>value option value ...</i>?</dt> 
<dd>Query or modify the configuration options of the widget. If no <i>option</i> is specified, returns a list describing all of the available options for <i>pathName</i> (see <b>Tk_ConfigureInfo</b> for information on the format of this list). If <i>option</i> is specified with no <i>value</i>, then the command returns a list describing the one named option (this list will be identical to the corresponding sublist of the value returned if no <i>option</i> is specified). If one or more <i>option-value</i> pairs are specified, then the command modifies the given widget option(s) to have the given value(s); in this case the command returns an empty string. <i>Option</i> may have any of the values accepted by the <b>menubutton</b> command.</dd>
</dl> <h2>DEFAULT BINDINGS</h2>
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
<dd>When a menubutton is posted, its associated menu claims the input focus to allow keyboard traversal of the menu and its submenus. See the <b>menu</b> manual entry for details on these bindings.</dd> 
<dt>[7]</dt> 
<dd>If the <b>-underline</b> option has been specified for a menubutton then keyboard traversal may be used to post the menubutton: Alt+<i>x</i>, where <i>x</i> is the underlined character (or its lower-case or upper-case equivalent), may be typed in any window under the menubutton's toplevel to post the menubutton.</dd> 
<dt>[8]</dt> 
<dd>The F10 key may be typed in any window to post the first menubutton under its toplevel window that is not disabled.</dd> 
<dt>[9]</dt> 
<dd>If a menubutton has the input focus, the space and return keys post the menubutton.</dd>
</dl>
<p>If the menubutton's state is <b>disabled</b> then none of the above actions occur: the menubutton is completely non-responsive.</p>
<p>The behavior of menubuttons can be changed by defining new bindings for individual widgets or by redefining the class bindings.</p> <h2>SEE ALSO</h2>
<p>ttk::menubutton(3tk), menu(3tk)</p> <h2>KEYWORDS</h2>
<p>menubutton, widget</p>
