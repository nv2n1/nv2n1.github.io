---
title: "Tk::overview(3)"
name: "tk-overview"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-overview/"
description: "Tk::overview – An overview of an Object Oriented Tk8 extension for perl5"
---

<p>Tk::overview – An overview of an Object Oriented Tk8 extension for perl5</p> <h2>SYNOPSIS</h2>
<p>"use Tk;"</p><p>"$main = MainWindow-&gt;new();"</p><p>"$widget = $main-&gt;Widget(...);"</p><p>"$widget-&gt;pack(...);"</p><p>...</p><p>"MainLoop;"</p><h2>DESCRIPTION</h2>
<p>In writing the perl Tk extension, the goals were to provide a complete interface to the latest production version of John Ousterhout's Tk, while providing an Object Oriented interface to perl code.</p> <h2>CONTENTS</h2>
<p>The package is composed of three loosely connected parts:</p>
<dl> 
<dt><i>pTk</i> - Converted Tk source</dt> 
<dd>The <i>pTk</i> sub-directory is a copy of the C code of Tk8.x, modified to allow use by languages other than the original Tcl. (The pTk can be read as 'perl' Tk or 'portable' Tk, depending on your sensibilities.)</dd> 
<dt><b>Tk</b> to Perl 'Glue'</dt> 
<dd>The top level directory provides <i>Tk.xs</i> and <i>tkGlue.c</i> which provide the perl-callable interfaces to pTk</dd> 
<dt>Perl code for 'Widget' Classes</dt> 
<dd>The <i>Tk</i> sub-directory contains the various perl modules that comprise the &quot;Classes&quot; that are visible to Tk applications. <p>The &quot;major&quot; widgets such as <b>Tk::Text</b> are actually in separate directories at the top level (e.g. <i>Text/*</i> for <b>Tk::Text</b>) and are dynamically loaded as needed on platforms which support perl5's <b>DynaLoader</b>.</p> </dd>
</dl> <h2>CLASS HIERARCHY</h2>
<dl> 
<dt><b>package Tk;</b> - the 'base class'</dt> 
<dd>All the &quot;command names&quot; documented in Tcl/Tk are made to look like perl sub's and reside in the Tk package. Their names are all lower case. Typically there are very few commands at this level which are called directly by applications.</dd> 
<dt><b>package Tk::Widget;</b> - the 'Widget class'</dt> 
<dd>There are no actual objects of the <b>Tk::Widget</b> class; however all the various Tk window &quot;widgets&quot; inherit from it, and it in turn inherits all the core Tk functions from Tk. <p><b>Tk::Widget</b> provides various functions and interfaces which are common to all Widgets.</p> <p>A widget is represented to perl as a blessed reference to a hash. There are some members of the hash which are private to Tk and its tkGlue code. Keys starting with <b>'.'</b> and of the form <b>/^_[A-Z][A-Za-z_]+_$/</b> (i.e. starting and ending in _ and with first char after _ being upper case) should be considered reserved to <b>Tk</b>.</p> </dd> 
<dt><b>Tk::Button</b>, <b>Tk::Entry</b>, <b>Tk::Text</b> ...</dt> 
<dd>There is one class for each of the &quot;Tk&quot; widget item types. Some of them like <b>Tk::Frame</b> do very little indeed, and really only exist so that they can be derived from or so that focus or menu traversal can discover the &quot;kind&quot; of window being processed. <p>Other classes, <b>Tk::Text</b> for example, provide a lot of methods used with Tk's &quot;bind&quot; to provide a rich keyboard/mouse interface to the widgets' data.</p> <p>These widget classes also include conversions of the Tcl code for event bindings, keyboard focus traversal, menu bars, and menu keyboard traversal. All the Tcl functions have been converted, but the names have changed (systematically) and they have been split up between the various classes in what I hope is an appropriate manner. Name changes are normally: dropping initial tk_ as the Tk-ness is implicit in the <b>Tk::</b> prefix, and similarly dropping say Menu from the name if it has been moved the Tk::Menu class. Thus 'proc tkMenuNextEntry' becomes 'sub NextEntry' in the Tk::Menu package.</p> </dd> 
<dt><b>Tk::Image</b></dt> 
<dd>This does for Tk8.x's &quot;images&quot; what <b>Tk::Widget</b> does for widgets. Images are new to Tk8.x and the class structure is not mature either. <p>There are three sub-classes <b>Tk::Bitmap</b>, <b>Tk::Pixmap</b> and <b>Tk::Photo</b>.</p> <p>It is possible to create dynamic or auto-loaded image types inherited from <b>Tk::Image</b> for other image types or photo formats (e.g. support for TIFF format).</p> </dd> 
<dt>Composite Widgets</dt> 
<dd>A composite is some kind of 'frame' with subwidgets which give it useful behaviour. <b>Tk::Dialog</b> is an example of a composite widget classes built from the basic <b>Tk</b> ones. It is intended that user code should not need to be aware that a particular class is a composite, and create and configure such widgets in the same manner as any other kind. The <b>configure</b> mechanism and the methods of the class manipulate the subwidgets as required. <p>Composite widgets are implemented via <b>Tk::Frame</b> and multiple inheritance. The two 'frame' base classes <b>Tk::Frame</b> and <b>Tk::Toplevel</b> include the additional class <b>Tk::Derived</b> in their inheritance. <b>Tk::Derived</b> provides methods to allow additional <b>configure</b> options to be defined for a widget.</p> <p>A Composite widget is typically defined as derived from <b>Tk::Frame</b> or <b>Tk::Toplevel</b> (e.g. <b>Tk::Dialog</b>).</p> </dd>
</dl>
