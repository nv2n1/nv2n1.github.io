---
title: "persistentSelection(3)"
name: "persistentselection"
section: "3"
letter: "p"
url: "/docs/linux/man/3-persistentselection/"
description: "persistentSelection – Enhanced PRIMARY selection"
---

<p>persistentSelection – Enhanced PRIMARY selection</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require persistentSelection ?1.0?</p><p>persistentSelection::fixText</p><p>persistentSelection::getClassicPrimarySel ?displayOf? ?withOthers?</p><p>persistentSelection::getPrimarySel ?displayOf?</p><p>persistentSelection::report type pathName</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>Consider a <b>Tk</b> widget that sets its <b>-exportselection</b> option to boolean <b>true</b>, thereby exporting its selection. When the selection in the widget is canceled, by default <b>Tk</b> also cancels the <b>PRIMARY</b> selection. In this situation, an attempt to read the <b>PRIMARY</b> selection, e.g. by a <b>&lt;&lt;PasteSelection&gt;&gt;</b> event, will fail.</p>
<p>The <b>persistentSelection</b> package offers more convenient behavior. It will sustain as the <b>PRIMARY</b> selection the last non-empty value set by any <b>Tk</b> widget that it monitors, as long as the <b>PRIMARY</b> selection is not claimed by another process, or by a widget that it does not monitor.</p>
<p>The <b>persistentSelection</b> package works by binding to the <b>&lt;&lt;Selection&gt;&gt;</b> event on the widgets of interest, and using this binding to monitor any change of the selection in the widget. Its commands are confined to the namespace <b>::persistentSelection</b>.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>persistentSelection::fixText</b></dt> 
<dd>Call this command once to resolve problems with <b></b><b>text</b> widgets that use the default <b>Text</b> bindtag (rather than <b>Ntext</b>). See <b>Text widgets</b> for an explanation. <p>The command adjusts some <b>Text</b> bindings to generate <b>&lt;&lt;Selection&gt;&gt;</b> events; and it re-orders calls to the <b></b><b>text</b> widget <b>tag</b> command in the private command <b>::tk::TextSelectTo</b>, so that this command cooperates better with <b>persistentSelection</b>.</p> <p>These adjustments are needed only to older versions of <b>Tk</b>. The command <b>persistentSelection::fixText</b> has no effect on sufficiently recent releases. It can safely be called for any version of <b>Tk</b>.</p> </dd> 
<dt><b>persistentSelection::getClassicPrimarySel</b> ?<i>displayOf</i>? ?<i>withOthers</i>?</dt> 

</dl> <ul> <li><i>displayOf</i> - a <b>Tk</b> window path on the display to be interrogated (optional, default {<b>.</b>})</li> <li><i>withOthers</i> - whether to return the <b>PRIMARY</b> selection if it is owned by another process or interpreter (optional, boolean, default <b>false</b>)</li>
</ul> <dl> 
 
<dd>A command to return the classic (non-persistent) form of the <b>PRIMARY</b> selection. If the selection does not exist, or is sustained only by <b>persistentSelection</b>, the command returns the empty string.</dd>
</dl>
<dl> 
<dt><b>persistentSelection::getPrimarySel</b> ?<i>displayOf</i>?</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd><i>displayOf</i> - a <b>Tk</b> window on the display to be interrogated (optional, default {<b>.</b>})</dd>
<dd>A command to return the value of the <b>PRIMARY</b> selection. If the selection does not exist, the command returns the empty string. The usual <b>Tk</b> commands are perfectly valid, but they raise an error if the selection does not exist.</dd></dl>
<dl> 
<dt><b>persistentSelection::report</b> <i>type</i> <i>pathName</i></dt> 

</dl> <ul> <li><i>type</i> - (value <b>text</b> or <b>entry</b>) classification of the widget whose selection has changed</li> <li><i>pathName</i> - the <b>Tk</b> window path of the widget whose selection has changed</li>
</ul> <dl> 
 
<dd>To make package <b>persistentSelection</b> monitor a widget, this command must be bound to the <b>&lt;&lt;Selection&gt;&gt;</b> event on that widget. The command records changes in the widget's selection, and uses the information to sustain a non-empty <b>PRIMARY</b> selection on each display.</dd>
</dl> <h2>USAGE</h2> <h3>SCRIPT REQUIREMENTS</h3>
<p>For each widget that will be monitored by <b>persistentSelection</b>, the command <b>persistentSelection::report</b> must be bound to event <b>&lt;&lt;Selection&gt;&gt;</b> in one of the widget's binding tags.</p>
<p>For example, the developer may wish to use <b>persistentSelection</b> with every <b></b><b>text</b> and <b></b><b>entryPlus</b> widget in an application: this can be achieved by adding the <b>&lt;&lt;Selection&gt;&gt;</b> binding to the <b>Text</b> and <b>EntryPlus</b> bindtags. See <b>EXAMPLES</b>.</p>
<p>If <b>persistentSelection</b> is not required for all widgets of a particular class, the binding can be added to per-widget bindtags. See <b>EXAMPLES</b>.</p> <h3>WIDGET REQUIREMENTS</h3>
<p>To be capable of being monitored by <b>persistentSelection</b>, a widget must satisfy three conditions:</p>
<ul> <li>It must have an <b>-exportselection</b> option that allows it to export its selection to the <b>PRIMARY</b> selection.</li> <li>It must generate a <b>&lt;&lt;Selection&gt;&gt;</b> event whenever its selection changes.</li> <li>its bindings to other events should be suitable - specifically, in versions of <b>Tk</b> older than <b>8.6.6</b>, a GUI event that extends or reduces the selection from one non-empty value to another should not use an intermediate state that has an empty selection, because this confuses <b>persistentStore</b>.</li>
</ul>
<p>The <b>Tk</b> and <b>Ttk</b> widgets that can export their selection are <b></b><b>text</b>, <b></b><b>entry</b>, <b></b><b>listbox</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b>.</p> <h3>TEXT WIDGETS</h3>
<p>In versions of <b>Tk</b> older than <b>8.6.9</b>, the <b></b><b>text</b> widget does not generate <b>&lt;&lt;Selection&gt;&gt;</b> events in a few &quot;corner cases&quot; in which its selection changes. These omissions can be corrected by changes to the <b>Text</b> bindings, in order to satisfy the second condition of <b>Widget requirements</b>.</p>
<p>In addition, versions of <b>Tk</b> older than <b>8.6.6</b> process selection events slightly differently from newer versions, and in combination with the <b>Text</b> bindings this confuses <b>persistentStore</b>. If an upgrade to the current version of <b>Tcl/Tk</b> is not feasible, this problem can be resolved by making a slight modification to the widget bindings, in order to satisfy the third condition of <b>Widget requirements</b>.</p>
<p>Either the script should call the command <b>persistentSelection::fixText</b> to adjust the <b>Text</b> bindings and the commands that they call; or the widget can use the <b>Ntext</b> binding tag (for <b>ntext</b> version 1.0 or above) instead of the default <b>Text</b> bindtag.</p>
<p>In either case, the argument <i>type</i> supplied to command <b>persistentSelection::report</b> should have the value <b>text</b>.</p> <h3>ENTRY, SPINBOX, TTK::ENTRY, TTK::SPINBOX, AND TTK::COMBOBOX WIDGETS</h3>
<p>The <b></b><b>entry</b>, <b></b><b>spinbox</b>, <b></b><b>ttk::entry</b>, <b></b><b>ttk::spinbox</b>, and <b></b><b>ttk::combobox</b> widgets do not generate a <b>&lt;&lt;Selection&gt;&gt;</b> event when their selection changes, and therefore require modification.</p>
<p>The package <b>widgetPlus</b> provides <b>snit</b> wrappers <b></b><b>widgetPlus::entryPlus</b>, <b></b><b>widgetPlus::spinboxPlus</b>, <b></b><b>widgetPlus::ttkEntryPlus</b>, <b></b><b>widgetPlus::ttkSpinboxPlus</b>, and <b></b><b>widgetPlus::ttkComboboxPlus</b> respectively. Each <b>widgetPlus</b> widget generates the required <b>&lt;&lt;Selection&gt;&gt;</b> events.</p>
<p>In all these cases, the argument <i>type</i> supplied to command <b>persistentSelection::report</b> should have the value <b>entry</b>. This argument determines how <b>persistentSelection</b> will inspect the widget's selection, and the commands that do so are the same for all these widgets.</p> <h3>LISTBOX WIDGETS</h3>
<p>A similar wrapper has not been created for the <b></b><b>listbox</b> widget, which has the complication of permitting multiple selections.</p> <h2>TO DO</h2>
<dl> 
<dt>•</dt> 
<dd>Test on a system with multiple displays.</dd>
</dl> <h2>BUGS</h2>
<p>This version of <b>persistentSelection</b> is intended to be compatible with all releases of <b>Tk</b> 8.5- and 8.6, and with the branches <i>core-8-5-branch</i>, <i>core-8-6-branch</i>, <i>revised_text</i>, and <i>trunk</i> in the source code repository for <b>Tk</b>. Any incompatibility with any of these versions, for any <b>Tk</b> windowing system, should be reported as a bug. Please report such in the category <i>persistentSelection</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist].</p> <h2>EXAMPLES</h2>
<p>Each example uses <b>persistentSelection</b> to retain the last non-empty value of the selection in certain widgets. Each example also includes the creation of sample widgets.</p>
<p>Monitor all <b></b><b>entryPlus</b> widgets.</p> <pre>package require widgetPlus
widgetPlus::entryPlus .ep
pack .ep
package require persistentSelection
bind EntryPlus &lt;&lt;Selection&gt;&gt; {::persistentSelection::report entry %W}
</pre><p>Monitor all <b></b><b>text</b> widgets that use the default <b>Text</b> bindings.</p><pre>text .t
pack .t
package require persistentSelection
::persistentSelection::fixText
bind Text &lt;&lt;Selection&gt;&gt; {::persistentSelection::report text %W}
</pre><p>Monitor all <b></b><b>text</b> widgets that use the default <b>Text</b> bindings, and all <b></b><b>entryPlus</b> widgets.</p><pre>text .t
pack .t
package require widgetPlus
widgetPlus::entryPlus .ep
pack .ep
package require persistentSelection
::persistentSelection::fixText
bind Text &lt;&lt;Selection&gt;&gt; {::persistentSelection::report text %W}
bind EntryPlus &lt;&lt;Selection&gt;&gt; {::persistentSelection::report entry %W}
</pre><p>Monitor all <b></b><b>text</b> widgets that use <b>Ntext</b> bindings.</p><pre>text .t
pack .t
package require ntext
bindtags .t {.t Ntext . all}
package require persistentSelection
bind Ntext &lt;&lt;Selection&gt;&gt; {::persistentSelection::report text %W}
</pre><p>Monitor a single <b></b><b>entryPlus</b> widget <b>.ep</b></p><pre>package require widgetPlus
widgetPlus::entryPlus .ep
pack .ep
package require persistentSelection
bind .ep &lt;&lt;Selection&gt;&gt; {::persistentSelection::report entry %W}
</pre><p>Monitor a single <b></b><b>text</b> widget <b>.t</b></p><pre>text .t
pack .t
package require persistentSelection
bind .t &lt;&lt;Selection&gt;&gt; {::persistentSelection::report text %W}
</pre> <h2>SEE ALSO</h2>
<p>bindtags, ntext, text, widgetPlus</p>
