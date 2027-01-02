---
title: "widgetPlus(3)"
name: "widgetplus"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widgetplus/"
description: "widgetPlus – Enhanced Entry, Spinbox, and Combobox Widgets with Undo/Redo and other useful features"
---

<p>widgetPlus – Enhanced Entry, Spinbox, and Combobox Widgets with Undo/Redo and other useful features</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require snit</p><p>package require widgetPlus ?1.0?</p><p>widgetPlus::entryPlus ?create? pathName</p><p>widgetPlus::spinboxPlus ?create? pathName</p><p>widgetPlus::ttkEntryPlus ?create? pathName</p><p>widgetPlus::ttkSpinboxPlus ?create? pathName</p><p>widgetPlus::ttkComboboxPlus ?create? pathName</p><p>widgetPlus::EnableBWidget</p><p>pathName edit ?arg arg ...?</p><p>pathName edit canredo</p><p>pathName edit canundo</p><p>pathName edit modified ?boolean?</p><p>pathName edit redo</p><p>pathName edit reset</p><p>pathName edit separator</p><p>pathName edit undo</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>widgetPlus</b> package adds new features to the widgets <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b>.</p>
<p>The new features are Undo and Redo operations, a <b>&lt;&lt;Selection&gt;&gt;</b> event, and for the <b>Tk</b> (unthemed) widgets an <b>-inactiveselectbackground</b> option, and some minor fixes to bindings. The new facilities closely follow those of the <b></b><b>text</b> widget.</p>
<p>The revised <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b> widgets are created by the commands <b>widgetPlus::entryPlus</b>, <b>widgetPlus::spinboxPlus</b>, <b>widgetPlus::ttkEntryPlus</b>, <b>widgetPlus::ttkSpinboxPlus</b>, and <b>widgetPlus::ttkComboboxPlus</b> respectively.</p>
<p>For example, the <b>widgetPlus::entryPlus</b> widget is implemented as a <i>Snit</i> <b>snit::widgetadaptor</b> that wraps a <b>Tk</b> <b></b><b>entry</b> widget. Its <b>winfo class</b> is <b>Entry</b>, and it uses a binding tag <b>EntryPlus</b> that replaces the <b>Entry</b> binding tag. The other widgets are implemented in a similar way.</p>
<p>The package uses the namespace <b>::widgetPlus</b>, which exports (only) the five commands defined below that begin with a lower-case letter (<b>EnableBWidget</b> is not exported). These commands can be imported into the global namespace, and for simplicity, descriptive text in this manual will henceforth omit the namespace qualifier.</p> <pre>namespace import ::widgetPlus::*
</pre> <h2>WIDGET OPTIONS</h2>
<p>In addition to the usual options of the <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b> widgets, the wrappers <b></b><b>entryPlus</b>, <b></b><b>spinboxPlus</b>, <b></b><b>ttkEntryPlus</b>, <b></b><b>ttkSpinboxPlus</b>, and <b></b><b>ttkComboboxPlus</b> provide the options below.</p>

<pre>Command-Line Switch:	<b></b><b>-inactiveselectbackground</b>
Database Name:	<b>inactiveSelectBackground</b>
Database Class:	<b>Foreground</b>
</pre>
<dl> 
 
<dd>Specifies the color to use for the selection when the window does not have the input <b>focus</b>. If empty, <b>{}</b>, then no selection is shown when the window does not have the <b>focus</b>. The <b>-inactiveselectbackground</b> option has no effect on the <b>Ttk</b> (themed) widgets <b></b><b>ttkEntryPlus</b>, <b></b><b>ttkSpinboxPlus</b>, and <b></b><b>ttkComboboxPlus</b>.</dd>
</dl>

<pre>Command-Line Switch:	<b></b><b>-maxundo</b>
Database Name:	<b>maxUndo</b>
Database Class:	<b>MaxUndo</b>
</pre>
<dl> 
 
<dd>Specifies the maximum number of compound undo actions on the <i>undo stack</i>. A zero or a negative value imply an unlimited <i>undo stack</i>.</dd>
</dl>

<pre>Command-Line Switch:	<b></b><b>-undo</b>
Database Name:	<b>undo</b>
Database Class:	<b>Undo</b>
</pre>
<dl> 
 
<dd>Specifies a <i>boolean</i> that says whether the undo mechanism is active or not.</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><b>widgetPlus::entryPlus</b> ?<i>create</i>? <i>pathName</i></dt> 
<dd>Create an <b></b><b>entryPlus</b> widget; or convert an existing <b>entry</b> widget into an <b></b><b>entryPlus</b>.</dd> 
<dt><b>widgetPlus::spinboxPlus</b> ?<i>create</i>? <i>pathName</i></dt> 
<dd>Create a <b></b><b>spinboxPlus</b> widget; or convert an existing <b>spinbox</b> widget into a <b></b><b>spinboxPlus</b>.</dd> 
<dt><b>widgetPlus::ttkEntryPlus</b> ?<i>create</i>? <i>pathName</i></dt> 
<dd>Create a <b></b><b>ttkEntryPlus</b> widget; or convert an existing <b>ttk::entry</b> widget into a <b></b><b>ttkEntryPlus</b>.</dd> 
<dt><b>widgetPlus::ttkSpinboxPlus</b> ?<i>create</i>? <i>pathName</i></dt> 
<dd>Create a <b></b><b>ttkSpinboxPlus</b> widget; or convert an existing <b>ttk::spinbox</b> widget into a <b></b><b>ttkSpinboxPlus</b>.</dd> 
<dt><b>widgetPlus::ttkComboboxPlus</b> ?<i>create</i>? <i>pathName</i></dt> 
<dd>Create a <b></b><b>ttkComboboxPlus</b> widget; or convert an existing <b>ttk::combobox</b> widget into a <b></b><b>ttkComboboxPlus</b>.</dd> 
<dt><b>widgetPlus::EnableBWidget</b></dt> 
<dd>Enable <b>widgetPlus</b> to modify <b>BWidget</b> <b></b><b>Entry</b> widgets and their compounds (such as the <b>BWidget</b> <b></b><b>ComboBox</b>). The command creates a bindtag <b>BwEntryPlus</b> to replace the default bindtag <b>BwEntry</b>. This operation is not performed when the package is loaded because it requires <b>BWidget</b> to be loaded first. This command is not exported from namespace <b>::widgetPlus</b>.</dd>
</dl> <h2>WIDGET COMMANDS</h2>
<p>In addition to the usual commands of the <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b> widgets, the wrappers <b></b><b>entryPlus</b>, <b></b><b>ttkEntryPlus</b>, <b></b><b>spinboxPlus</b>, <b></b><b>ttkSpinboxPlus</b>, and <b></b><b>ttkComboboxPlus</b> provide:</p>
<dl> 
<dt><i>pathName</i> <b>edit</b> ?<i>arg arg ...</i>?</dt> 
<dd>This command controls the undo mechanism and the <i>modified flag</i>. The exact behavior of the command depends on the option argument that follows the edit argument. The following forms of the command are currently supported:</dd> 
<dt><i>pathName</i> <b>edit canredo</b></dt> 
<dd>Returns a <i>boolean</i> <b>true</b> if redo is possible, i.e. when the <i>redo stack</i> is not empty. Otherwise returns <b>false</b>.</dd> 
<dt><i>pathName</i> <b>edit canundo</b></dt> 
<dd>Returns a <i>boolean</i> <b>true</b> if undo is possible, i.e. when the <i>undo stack</i> is not empty. Otherwise returns <b>false</b>.</dd> 
<dt><i>pathName</i> <b>edit modified</b> ?<i>boolean</i>?</dt> 
<dd>If <i>boolean</i> is not specified, returns the <i>modified flag</i> of the widget. The <b>insert</b>, <b>delete</b>, <b>edit undo</b> and <b>edit redo</b> commands, or (by using this command) the user, can set or clear the <i>modified flag</i>. If <i>boolean</i> is specified, sets the <i>modified flag</i> of the widget to <i>boolean</i>.</dd> 
<dt><i>pathName</i> <b>edit redo</b></dt> 
<dd>When the <b>-undo</b> option is <b>true</b>, reapplies the last undone edits provided no other edits were done since then. Generates an error when the <i>redo stack</i> is empty. Does nothing when the <b>-undo</b> option is <b>false</b>.</dd> 
<dt><i>pathName</i> <b>edit reset</b></dt> 
<dd>Clears the <i>undo stack</i> and <i>redo stack</i>.</dd> 
<dt><i>pathName</i> <b>edit separator</b></dt> 
<dd>Included for completeness, but has no effect. <p>(N.B. An implicit separator is added to the <i>undo stack</i> for each call to a widget command (e.g. <b>insert</b> or <b>delete</b>) that changes the widget contents. These therefore separate the addition or removal of individual characters by typing, except that <i>cut</i> or <i>paste</i> operations are discrete.)</p> </dd> 
<dt><i>pathName</i> <b>edit undo</b></dt> 
<dd>Undoes the last edit action when the <b>-undo</b> option is <b>true</b>. An edit action is defined as a single <b>insert</b> or <b>delete</b> command that is recorded on the <i>undo stack</i>. Generates an error when the <i>undo stack</i> is empty. Does nothing when the <b>-undo</b> option is <b>false</b>.</dd>
</dl> <h2>BINDINGS</h2> <h3>CLASS BINDINGS</h3>
<p>The class binding tag for different widgets has these default values:</p>
<ul> <li><b></b><b>entry</b> uses <b>Entry</b></li> <li><b></b><b>spinbox</b> uses <b>Spinbox</b></li> <li><b></b><b>ttk::entry</b> uses <b>TEntry</b></li> <li><b></b><b>ttk::spinbox</b> uses <b>TSpinbox</b></li> <li><b></b><b>ttk::combobox</b> uses <b>TCombobox</b></li> <li><b></b><b>entryPlus</b> uses <b>EntryPlus</b></li> <li><b></b><b>spinboxPlus</b> uses <b>SpinboxPlus</b></li> <li><b></b><b>ttkEntryPlus</b> uses <b>TEntryPlus</b></li> <li><b></b><b>ttkSpinboxPlus</b> uses <b>TSpinboxPlus</b></li> <li><b></b><b>ttkComboboxPlus</b> uses <b>TComboboxPlus</b></li>
</ul> <h3>UNDO AND REDO</h3>
<p>The <b>&lt;&lt;Undo&gt;&gt;</b> and <b>&lt;&lt;Redo&gt;&gt;</b> virtual events are mapped to these keyboard events:</p>
<dl> 
<dt>•</dt> 
<dd>On X11 systems (Linux®, BSD®, Solaris®, etc):</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Undo&gt;&gt;</b> is mapped to <b>&lt;Control-z&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Redo&gt;&gt;</b> is mapped to <b>&lt;Control-Shift-z&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>On Windows® systems:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Undo&gt;&gt;</b> is mapped to <b>&lt;Control-z&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Redo&gt;&gt;</b> is mapped to <b>&lt;Control-y&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd>On Aqua® systems (i.e. Apple® macOS® or OS X®):</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Undo&gt;&gt;</b> is mapped to <b>&lt;Command-z&gt;</b></dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>&lt;&lt;Redo&gt;&gt;</b> is mapped to <b>&lt;Command-Shift-z&gt;</b></dd>
</dl> <h3>ENTRYPLUS</h3>
<p>The <b>EntryPlus</b> bindings are based on those of the <b>Entry</b> bindtag, with these changes:</p>
<ul> <li>New bindings to <b>&lt;&lt;Undo&gt;&gt;</b> and <b>&lt;&lt;Redo&gt;&gt;</b>.</li> <li>An adjustment to the <b>&lt;&lt;Paste&gt;&gt;</b> binding, so that it behaves the same way on X11 as on other windowing systems (i.e. it deletes the existing selection, if any exists).</li> <li>The removal of the antiquated <b>&lt;Insert&gt;</b> binding.</li> <li>New bindings to <b>&lt;FocusIn&gt;</b> and <b>&lt;FocusOut&gt;</b>, to facilitate the implementation of the <b>-inactiveselectbackground</b> option.</li>
</ul> <h3>SPINBOXPLUS</h3>
<p>The <b>SpinboxPlus</b> bindings are based on those of the <b>Spinbox</b> bindtag, with the same changes as are made when converting <b>Entry</b> to <b>EntryPlus</b>.</p> <h3>TENTRYPLUS</h3>
<p>The <b>TEntryPlus</b> bindings are based on those of the <b>TEntry</b> bindtag, with these changes:</p>
<dl> 
<dt>•</dt> 
<dd>New bindings to <b>&lt;&lt;Undo&gt;&gt;</b> and <b>&lt;&lt;Redo&gt;&gt;</b>.</dd>
</dl> <h3>TSPINBOXPLUS</h3>
<p>The <b>TSpinboxPlus</b> bindings are based on those of the <b>TSpinbox</b> bindtag, with these changes:</p>
<dl> 
<dt>•</dt> 
<dd>New bindings to <b>&lt;&lt;Undo&gt;&gt;</b> and <b>&lt;&lt;Redo&gt;&gt;</b>.</dd>
</dl> <h3>TCOMBOBOXPLUS</h3>
<p>The <b>TComboboxPlus</b> bindings are based on those of the <b>TCombobox</b> bindtag, with these changes:</p>
<dl> 
<dt>•</dt> 
<dd>New bindings to <b>&lt;&lt;Undo&gt;&gt;</b> and <b>&lt;&lt;Redo&gt;&gt;</b>.</dd>
</dl> <h2>VIRTUAL EVENT &lt;&lt;SELECTION&gt;&gt;</h2>
<p>Each <b>widgetPlus</b> widget generates a virtual event <b>&lt;&lt;Selection&gt;&gt;</b> whenever the value of its selection changes. This allows other <b>Tcl</b> code, for example the package <b>persistentSelection</b>, to monitor the selection in these widgets.</p> <h2>USE WITH MEGAWIDGETS</h2>
<p>When an <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, or <b></b><b>ttk::combobox</b> is a component of a megawidget, it is often possible to apply <b>widgetPlus</b> to that component without modifying the megawidget code.</p> <h3>COMBOBOX (BY BRYAN OAKLEY)</h3>
<p>A <b></b><b>combobox</b> with path <b>$w</b> includes an <b></b><b>entry</b> widget <b>$w.entry</b>, which uses the <b>Entry</b> binding tag. Thus <b>widgetPlus</b> can be applied to the <b></b><b>combobox</b> after creation, using the command (see <b>EXAMPLES</b>)</p> <pre>entryPlus $w.entry -undo 1 -maxundo 0
</pre> <h3>COMBOBOX (BWIDGET)</h3>
<p>A <b>BWidget</b> <b>ComboBox</b> with path <b>$w</b> includes an <b></b><b>entry</b> widget <b>$w.e</b>, which uses the <b>BwEntry</b> binding tag in place of the default tag <b>Entry</b>.</p>
<p>Package <b>widgetPlus</b> provides a replacement bindtag <b>BwEntryPlus</b>, but this is not computed when the package is loaded because it requires <b>BWidget</b> to be loaded first. The command <b>::widgetPlus::EnableBWidget</b> must be called to provide <b>BwEntryPlus</b>, and then the <b>BWidget</b> <b>ComboBox</b> can be modified (see <b>EXAMPLES</b>)</p> <pre>::widgetPlus::EnableBWidget
entryPlus $w.e -undo 1 -maxundo 0
</pre> <h2>TO DO</h2>
<ul> <li>Undo and Redo do not sync the value of the <i>modified flag</i> - they always set the value to <i>boolean</i> <b>true</b>.</li> <li>Undo and Redo do not sync the position of the insertion cursor.</li> <li>The <b>&lt;&lt;Modified&gt;&gt;</b> event is not generated.</li> <li>Undo/Redo separators, and the <b>-autoseparators</b> option, as found in the <b></b><b>text</b> widget, are not implemented. An implicit separator is added for each call to a widget command (e.g. <b>insert</b> or <b>delete</b>) that changes the widget contents. The <b>edit separator</b> command has no effect. Separator functionality would be less useful for widgets such as <b></b><b>entryPlus</b> than it is for a <b></b><b>text</b> widget.</li> <li>Add an <i>overwrite</i> mode, toggled by <b>&lt;Insert&gt;</b> on non-macOS® systems.</li>
</ul> <h2>BUGS</h2>
<p>This version of <b>widgetPlus</b> is intended to be compatible with all releases of <b>Tk</b> 8.5 and 8.6, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>widgetPlus</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist].</p> <h2>EXAMPLES</h2>
<p>To create and map an <b></b><b>entryPlus</b> widget .ep with an unlimited Undo/Redo stack:</p> <pre>package require widgetPlus
widgetPlus::entryPlus .ep -undo 1 -maxundo 0
pack .ep
</pre><p>The same but using <b>namespace import</b>:</p><pre>package require widgetPlus
namespace import widgetPlus::*
entryPlus .ep -undo 1 -maxundo 0
pack .ep
</pre><p>To convert an existing <b></b><b>entry</b> widget .ee into an <b></b><b>entryPlus</b> with an unlimited Undo/Redo stack:</p><pre>entry .ee
    .
    .
    .
package require widgetPlus
widgetPlus::entryPlus .ee -undo 1 -maxundo 0
</pre><p>The same but using <b>namespace import</b>:</p><pre>entry .ee
    .
    .
    .
package require widgetPlus
namespace import widgetPlus::*
entryPlus .ee -undo 1 -maxundo 0
</pre><p>Apply <b>widgetPlus</b> to a Bryan Oakley <b></b><b>combobox</b>:</p><pre>package require combobox
combobox::combobox .cb
    .
    .
    .
package require widgetPlus
namespace import widgetPlus::*
entryPlus .cb.entry -undo 1 -maxundo 0
</pre><p>Apply <b>widgetPlus</b> to a <b>BWidget</b> <b></b><b>ComboBox</b>. The command <b>::widgetPlus::EnableBWidget</b> must be called first.</p><pre>package require BWidget
ComboBox .cb
    .
    .
    .
package require widgetPlus
::widgetPlus::EnableBWidget
namespace import widgetPlus::*
entryPlus .cb.e -undo 1 -maxundo 0
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widgetPlus</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>BWidget, ComboBox, Entry, entry, persistentSelection, spinbox, text, ttk::combobox, ttk::entry, ttk::spinbox</p>
