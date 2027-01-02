---
title: "itk(3)"
name: "itk"
section: "3"
letter: "i"
url: "/docs/linux/man/3-itk/"
description: "itk – framework for building mega-widgets in Tcl/Tk"
---

<p>itk – framework for building mega-widgets in Tcl/Tk</p>

 <h2>DESCRIPTION</h2>
<p>Mega-widgets are high-level widgets that are constructed using Tk widgets as component parts, usually without any C code. A fileselectionbox, for example, may have a few listboxes, some entry widgets and some control buttons. These individual widgets are put together in a way that makes them act like one big widget. A fileselectionbox mega-widget can be created with a command like:</p> <pre>fileselectionbox .fsb -background blue -foreground white</pre><p>Once it has been created, it can be reconfigured with a command like:</p><pre>.fsb configure -background green -foreground black</pre><p>and all of its internal components will change color. Each mega-widget has a set of methods that can be used to manipulate it. For example, the current selection can be queried from a fileselectionbox like this:</p><pre>set fileName [.fsb get]</pre><p>In effect, a mega-widget looks and acts exactly like a Tk widget, but is considerably easier to implement.</p><p><b>[incr Tk]</b> is a framework for building mega-widgets. It uses <b>[incr Tcl]</b> to support the object paradigm, and adds base classes which provide default widget behaviors.</p>
<p>All <b>[incr Tk]</b> widgets are derived from the <b>Archetype</b> base class. This class manages internal component widgets, and provides methods like &quot;configure&quot; and &quot;cget&quot; to access configuration options.</p>
<p>The <b>Widget</b> base class inherits everything from <b>Archetype</b>, and adds a Tk frame which acts as a container for the mega-widget. It is used to build mega-widgets that sit inside of other frames and toplevels. Derived classes create other internal components and pack them into the &quot;hull&quot; frame created by the <b>Widget</b> base class.</p>
<p>The <b>Toplevel</b> base class inherits everything from <b>Archetype</b>, but adds a Tk toplevel which acts as a container for the mega-widget. It is used to build mega-widgets, such as dialog boxes, that have their own toplevel window. Derived classes create other internal components and pack them into the &quot;hull&quot; toplevel created by the <b>Toplevel</b> base class.</p>
 <h2>[incr Widgets] LIBRARY</h2>
<p><b>[incr Widgets]</b> is a mega-widget library built using <b>[incr Tk]</b>. It can be used right out of the box, and contains more than 30 different widget classes, including:</p>
<dl> 
<dt>-</dt> 
<dd>fileselectiondialog</dd> 
<dt>-</dt> 
<dd>tabnotebook</dd> 
<dt>-</dt> 
<dd>panedwindow</dd> 
<dt>-</dt> 
<dd>combobox</dd> 
<dt>-</dt> 
<dd>optionmenu</dd> 
<dt>-</dt> 
<dd>scrolledlistbox</dd> 
<dt>-</dt> 
<dd>scrolledframe</dd> 
<dt>-</dt> 
<dd>messagedialog</dd> 
<dt>-</dt> 
<dd>and many others...</dd>
</dl>
<p>The <b>catalog</b> demo in the &quot;iwidgets/demos&quot; directory shows all of the available widgets in action. Each widget class has its own man page describing the features available.</p>
 <h2>KEYWORDS</h2>
<p>class, object, object-oriented, mega-widget</p>
