---
title: "Tk::BrowseEntry(3)"
name: "tk-browseentry"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-browseentry/"
description: "Tk::BrowseEntry – entry widget with popup choices."
---

<p>Tk::BrowseEntry – entry widget with popup choices.</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::BrowseEntry;
    $b = $frame-&gt;BrowseEntry(-label =&gt; "Label", -variable =&gt; \$var);
    $b-&gt;insert("end", "opt1");
    $b-&gt;insert("end", "opt2");
    $b-&gt;insert("end", "opt3");
    ...
    $b-&gt;pack;</code></pre><h2>SUPER-CLASS</h2>
<p>The &quot;BrowseEntry&quot; class is derived from the &quot;Frame&quot; class and inherits all the methods, options and subwidgets of its super-class. By default, options and methods are delegated to the entry subwidget.</p> <h2>DESCRIPTION</h2>
<p>BrowseEntry is a poor man's ComboBox. It may be considered an enhanced version of LabEntry which provides a button to popup the choices of the possible values that the Entry may take. BrowseEntry supports all the options LabEntry supports except <b>-textvariable</b>. This is replaced by <b>-variable</b>. Other options that BrowseEntry supports:</p>
<dl> 
<dt><b>-arrowimage</b></dt> 
<dd>Specifies the image to be used in the arrow button beside the entry widget. The default is an downward arrow image in the file cbxarrow.xbm</dd> 
<dt><b>-autolimitheight</b></dt> 
<dd>If set to a true value, then the height of the listbox will be at most the number of entries in the list. The overall maximum of &quot;-listheight&quot; still applies.</dd> 
<dt><b>-autolistwidth</b></dt> 
<dd>If set to a true value, then the width of the listbox will match the width of the largest entry.</dd> 
<dt><b>-browsecmd</b></dt> 
<dd>Specifies a function to call when a selection is made in the popped up listbox. It is passed the widget and the text of the entry selected. This function is called after the entry variable has been assigned the value.</dd> 
<dt><b>-browse2cmd</b></dt> 
<dd>Like &quot;-browsecmd&quot;, but the callback is called with the listbox index instead of the selected value.</dd> 
<dt><b>-buttontakefocus</b></dt> 
<dd>Set the &quot;-takefocus&quot; option of the button subwidget.</dd> 
<dt><b>-choices</b></dt> 
<dd>Specifies the list of choices to pop up. This is a reference to an array of strings specifying the choices.</dd> 
<dt><b>-colorstate</b></dt> 
<dd>The state of the widget is reflected by color. A non-editable entry widget will get a light gray background, while an editable entry will be almost white. [This may change]</dd> 
<dt><b>-listcmd</b></dt> 
<dd>Specifies the function to call when the button next to the entry is pressed to popup the choices in the listbox. This is called before popping up the listbox, so can be used to populate the entries in the listbox.</dd> 
<dt><b>-listheight</b></dt> 
<dd>Set the height of the listbox. See also &quot;-autolimitheight&quot;.</dd> 
<dt><b>-listwidth</b></dt> 
<dd>Specifies the width of the popup listbox.</dd> 
<dt><b>-state</b></dt> 
<dd>Specifies one of three states for the widget: normal, readonly, or disabled. If the widget is disabled then the value may not be changed and the arrow button won't activate. If the widget is readonly, the entry may not be edited, but it may be changed by choosing a value from the popup listbox. normal is the default.</dd> 
<dt><b>-style</b></dt> 
<dd>Set the &quot;style&quot; of the widget. Permitted values are &quot;MSWin32&quot; and &quot;unix&quot;. By default &quot;-style&quot; is set to the current platform. Widgets with the &quot;unix&quot; style will look like a normal &quot;BrowseEntry&quot; widget, whereas with the &quot;MSWin32&quot; style the arrow will look close to the Windows' standard combobox widget, while moving the mouse the entries will be highlighted, and probably includes other changes.</dd> 
<dt><b>-variable</b></dt> 
<dd>Specifies the variable in which the entered value is to be stored.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>insert(</b><i>index</i>, <i>string</i><b>)</b></dt> 
<dd>Inserts the text of <i>string</i> at the specified <i>index</i>. This string then becomes available as one of the choices.</dd> 
<dt><b>delete(</b><i>index1</i>, <i>index2</i><b>)</b></dt> 
<dd>Deletes items from <i>index1</i> to <i>index2</i>.</dd> 
<dt><b>get</b></dt> 
<dd>The get method is delegated to the choices listbox.</dd>
</dl> <h2>ADVERTISED WIDGETS</h2>
<p>The following widgets are advertised:</p>
<dl> 
<dt>entry</dt> 
<dd>The entry widget.</dd> 
<dt>arrow</dt> 
<dd>The button with the arrow image.</dd> 
<dt>choices</dt> 
<dd>The toplevel widget containing the choice listbox.</dd> 
<dt>slistbox</dt> 
<dd>The scrolled listbox with the choices.</dd>
</dl> <h2>SUBCLASSING</h2>
<p>To make subclassing easier, the following methods may be overridden to use other standard widgets in composing the mega widget:</p>
<dl> 
<dt>LabEntryWidget</dt> 
<dd>A widget class compatible with Tk::LabEntry used for the entry.</dd> 
<dt>ButtonWidget</dt> 
<dd>A widget class compatible with Tk::Button used for the arrow button.</dd> 
<dt>ListboxWidget</dt> 
<dd>A widget class compatible with Tk::Listbox used for the choices listbox.</dd>
</dl>
<p>For example to use a &quot;NumEntry&quot; widget (from the Tk-GBARR CPAN distribution) instead of the normal &quot;Entry&quot; widget:</p>

<pre>    package Tk::NumBrowseEntry;
    use base qw(Tk::BrowseEntry);
    use Tk::NumEntry;
    Construct Tk::Widget 'NumBrowseEntry';
    sub LabEntryWidget { &quot;NumEntry&quot; }
</pre> <h2>BUGS</h2>
<p>BrowseEntry should really provide more of the ComboBox options.</p> <h2>AUTHOR</h2>
<p><b>Rajappa Iyer</b> rsi@earthling.net</p>
<p><b>Chris Dean</b> ctdean@cogit.com made additions.</p>
<p>More additions by <b>Slaven Rezic</b> slaven@rezic.de</p>
<p>This code was inspired by ComboBox.tcl in Tix4.0 by Ioi Lam and bears more than a passing resemblance to ComboBox code. This may be distributed under the same conditions as Perl.</p>
