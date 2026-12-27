---
title: "ttk_combobox(3)"
name: "ttk_combobox"
section: "3"
letter: "t"
url: "/docs/linux/man/3-ttk_combobox/"
description: "ttk::combobox – text field with popdown selection list"
---

<p>ttk::combobox – text field with popdown selection list</p> <h2>SYNOPSIS</h2>
<p>ttk::combobox pathName ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>A <b>ttk::combobox</b> combines a text field with a pop-down list of values; the user may select the value of the text field from among the values in the list.</p> <h2>STANDARD OPTIONS</h2>
<pre><b>-class	-cursor	-takefocus</b>
<b>-style</b></pre>
<p>See the <b>ttk_widget</b> manual entry for details on the standard options.</p> <h2>WIDGET-SPECIFIC OPTIONS</h2>
<pre>Command-Line Name:	<b>-exportselection</b>
Database Name:	<b>exportSelection</b>
Database Class:	<b>ExportSelection</b></pre>
<dl> 
 
<dd>Boolean value. If set, the widget selection is linked to the X selection.</dd>
</dl>

<pre>Command-Line Name:	<b>-justify</b>
Database Name:	<b>justify</b>
Database Class:	<b>Justify</b></pre>
<dl> 
 
<dd>Specifies how the text is aligned within the widget. Must be one of <b>left</b>, <b>center</b>, or <b>right</b>.</dd>
</dl>

<pre>Command-Line Name:	<b>-height</b>
Database Name:	<b>height</b>
Database Class:	<b>Height</b></pre>
<dl> 
 
<dd>Specifies the height of the pop-down listbox, in rows.</dd>
</dl>

<pre>Command-Line Name:	<b>-postcommand</b>
Database Name:	<b>postCommand</b>
Database Class:	<b>PostCommand</b></pre>
<dl> 
 
<dd>A Tcl script to evaluate immediately before displaying the listbox. The <b>-postcommand</b> script may specify the <b>-values</b> to display.</dd>
</dl>

<pre>Command-Line Name:	<b>-state</b>
Database Name:	<b>state</b>
Database Class:	<b>State</b></pre>
<dl> 
 
<dd>One of <b>normal</b>, <b>readonly</b>, or <b>disabled</b>. In the <b>readonly</b> state, the value may not be edited directly, and the user can only select one of the <b>-values</b> from the dropdown list. In the <b>normal</b> state, the text field is directly editable. In the <b>disabled</b> state, no interaction is possible.</dd>
</dl>

<pre>Command-Line Name:	<b>-textvariable</b>
Database Name:	<b>textVariable</b>
Database Class:	<b>TextVariable</b></pre>
<dl> 
 
<dd>Specifies the name of a global variable whose value is linked to the widget value. Whenever the variable changes value the widget value is updated, and vice versa.</dd>
</dl>

<pre>Command-Line Name:	<b>-values</b>
Database Name:	<b>values</b>
Database Class:	<b>Values</b></pre>
<dl> 
 
<dd>Specifies the list of values to display in the drop-down listbox.</dd>
</dl>

<pre>Command-Line Name:	<b>-width</b>
Database Name:	<b>width</b>
Database Class:	<b>Width</b></pre>
<dl> 
 
<dd>Specifies an integer value indicating the desired width of the entry window, in average-size characters of the widget's font.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p>The following subcommands are possible for combobox widgets:</p>
<dl> 
<dt><i>pathName </i><b>current</b> ?<i>newIndex</i>?</dt> 
<dd>If <i>newIndex</i> is supplied, sets the combobox value to the element at position <i>newIndex</i> in the list of <b>-values</b> (in addition to integers, the <b>end</b> index is supported and indicates the last element of the list). Otherwise, returns the index of the current value in the list of <b>-values</b> or <b>-1</b> if the current value does not appear in the list.</dd> 
<dt><i>pathName </i><b>get</b></dt> 
<dd>Returns the current value of the combobox.</dd> 
<dt><i>pathName </i><b>set</b> <i>value</i></dt> 
<dd>Sets the value of the combobox to <i>value</i>.</dd>
</dl>
<p>The combobox widget also supports the following <b>ttk::entry</b> widget subcommands (see <i>ttk::entry(3tk)</i> for details):</p> <pre><b>bbox</b>	<b>delete</b>	<b>icursor</b>
<b>index</b>	<b>insert</b>	<b>selection</b>
<b>xview</b></pre> <p>The combobox widget also supports the following generic <b>ttk::widget</b> widget subcommands (see <i>ttk::widget(3tk)</i> for details):</p> <pre><b>cget</b>	<b>configure</b>	<b>identify</b>
<b>instate</b>	<b>state</b></pre>  <h2>VIRTUAL EVENTS</h2>
<p>The combobox widget generates a <b>&lt;&lt;ComboboxSelected&gt;&gt;</b> virtual event when the user selects an element from the list of values. If the selection action unposts the listbox, this event is delivered after the listbox is unposted.</p> <h2>STYLING OPTIONS</h2>
<p>The class name for a <b>ttk::combobox</b> is <b>TCombobox</b>. The <b>ttk::combobox</b> uses the <b>entry</b> and <b>listbox</b> widgets internally. The listbox frame has a class name of <b>ComboboxPopdownFrame</b>.</p>
<p>Dynamic states: <b>disabled</b>, <b>focus</b>, <b>pressed</b>, <b>readonly</b>.</p>
<p><b>TCombobox</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-arrowcolor</b> <i>color</i> <br/> <b>-arrowsize</b> <i>amount</i> <br/> <b>-background</b> <i>color</i> <br/> <b>-bordercolor</b> <i>color</i> <br/> <b>-darkcolor</b> <i>color</i> <br/> <b>-focusfill</b> <i>color</i> <br/> <b>-foreground</b> <i>color</i> <br/> <b>-fieldbackground</b> <i>color</i></p>
<p>Can only be changed when using non-native and non-graphical themes.</p><p><b>-insertcolor</b> <i>color</i>
<br/>
<b>-insertwidth</b> <i>amount</i>
<br/>
<b>-lightcolor</b> <i>color</i>
<br/>
<b>-padding</b> <i>padding</i>
<br/>
<b>-postoffset</b> <i>padding</i>
<br/>
<b>-selectbackground</b> <i>color</i></p><p>Text entry select background.</p><p><b>-selectforeground</b> <i>color</i></p><p>Text entry select foreground.</p>
<p>The <b>ttk::combobox</b> popdown listbox cannot be configured using <b>ttk::style</b> nor via the widget <b>configure</b> command. The listbox can be configured using the option database.</p>
<p>option add *TCombobox*Listbox.background <i>color</i> <br/> option add *TCombobox*Listbox.font <i>font</i> <br/> option add *TCombobox*Listbox.foreground <i>color</i> <br/> option add *TCombobox*Listbox.selectBackground <i>color</i> <br/> option add *TCombobox*Listbox.selectForeground <i>color</i></p>
<p>To configure a specific listbox (subject to future change):</p> <pre>set popdown [ttk::combobox::PopdownWindow .mycombobox]
$popdown.f.l configure -font <i>font</i></pre> <p><b>ComboboxPopdownFrame</b> styling options configurable with <b>ttk::style</b> are:</p>
<p><b>-borderwidth</b> <i>amount</i> <br/> <b>-relief</b> <i>relief</i></p>
<p>Some options are only available for specific themes.</p>
<p>See the <b>ttk::style</b> manual page for information on how to configure ttk styles.</p> <h2>SEE ALSO</h2>
<p>ttk::widget(3tk), ttk::entry(3tk)</p> <h2>KEYWORDS</h2>
<p>choice, entry, list box, text box, widget</p>
