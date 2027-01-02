---
title: "widget_listentry(3)"
name: "widget_listentry"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget_listentry/"
description: "widget_listentry – widget::listentry widget"
---

<p>widget_listentry – widget::listentry widget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require widget::listentry ?0.1.2?</p><p>package require widget::validator ?0.1?</p><p>package require widget::scrolledwindow</p><p>package require snit</p><p>package require tooltip</p><p>package require img::png</p><p>package require msgcat</p><p>widget::listentry pathname ?options?</p><p>widgetCmd destroy</p><p>widgetCmd configure</p><p>widgetCmd configure option value ...</p><p>widgetCmd configure option</p><p>widgetCmd cget option</p><p>{*}cmdprefix get</p><p>{*}cmdprefix set values</p><p>{*}cmdprefix text errvar</p><p>{*}cmdprefix text</p><p>{*}cmdprefix cookievar</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a megawidget for the interactive entry of ordered and unordered lists. For a simpler and more restricted megawidget please see the package <b>widget::listsimple</b>.</p> <h2>CLASS API</h2>
<p>The widget class supports a single command, for the creation of widgets.</p>
<dl> 
<dt><b>widget::listentry</b> <i>pathname</i> ?options?</dt> 
<dd>This command creates and configures new instances of the widget. <p>For details on the available options please see section <b>Widget Options</b>.</p> <p>The result of the command is the pathname of the new widget.</p> </dd>
</dl> <h2>INSTANCE API</h2>
<p>All widget instances supported the following methods.</p>
<dl> 
<dt><b>widgetCmd</b> <b>destroy</b></dt> 
<dd>This method destroys the widget. Any further access to the widget will generate errors. <p>The result of the command is the empty string.</p> </dd> 
<dt><b>widgetCmd</b> <b>configure</b></dt> 
<dd>This method comes in three variants. This variant here returns a list containing the current configuration of the widget, i.e. the values for all options. <p>For details on the available options please see section <b>Widget Options</b>.</p> </dd> 
<dt><b>widgetCmd</b> <b>configure</b> <i>option</i> <i>value</i> ...</dt> 
<dd>This method comes in three variants. This variant here reconfigures the widget, setting the specified options to the given values. <p><i>Note</i> that it is not possible to change the construction-time only options.</p> <p>For details on the available options please see section <b>Widget General Options</b>.</p> <p>The result of the command is the empty string.</p> </dd> 
<dt><b>widgetCmd</b> <b>configure</b> <i>option</i></dt> 
<dd>This method comes in three variants. This variant here is an alias for the method <b>cget</b> below and identical to it.</dd> 
<dt><b>widgetCmd</b> <b>cget</b> <i>option</i></dt> 
<dd>This method returns the current value of the specified <i>option</i>. <p>For details on the available options please see section <b>Widget Options</b>.</p> </dd>
</dl> <h2>WIDGET OPTIONS</h2>
<p>This section explains all the options available to instances of <b>widget::listentry</b>. Please note that a few of the options can be set only at instance construction time. The majority of the options can however be set both during construction- and runtime.</p> <h3>WIDGET CONSTRUCTION-TIME ONLY OPTIONS</h3>
<dl> 
<dt><b>-ordered</b> boolean</dt> 
<dd>This options tells the new widget instance whether the list it manages is ordered or not. If it is ordered the widget will show buttons with which the selected entries can be moved around, editing the order. <p>The default is <b>false</b>, indicating an unordered list.</p> </dd> 
<dt><b>-allow-duplicates</b> boolean</dt> 
<dd>This options tells the new widget instance whether we are allowed to add a string to the list multiple times, or not. <p>The default is <b>false</b>, indicating that duplicates are not allowed.</p> </dd> 
<dt><b>-values</b> cmdprefix</dt> 
<dd>This option specifies a callback for the management of a predefined list of strings a user may enter. <p>If specified the widget will use a combobox instead of a plain entry field and fill its list during widget construction using the data delivered by this callback. The callback will be further invoked whenever a new value is entered into the main list, to save the extended list of predefined values.</p> <p>The signature of this callback is</p> </dd>
</dl> <dl> 
<dt><i>{*}cmdprefix</i> <b>get</b></dt> 
<dd>In this form the callback is expected to return a list of strings. The strings are loaded into the list of the internal combobox for quick access by the user. <p>It will be invoked once, during widget construction, to load the list of predefined strings a user may enter.</p> </dd> 
<dt><i>{*}cmdprefix</i> <b>set</b> <i>values</i></dt> 
<dd>In this form the callback is given a list of new strings and expected to save them somewhere for future use. <p>The return value of the callback is ignored.</p> <p>This form is invoked whenever the user entered a new string into the main list. The order of strings in <i>values</i> represents the order used to show them in the combobox's list.</p> </dd>
</dl> <dl> 
<dt><b>-validate</b> cmdprefix</dt> 
<dd>This option specifies a callback which is invoked after every change of the contents of the internal entry field. The signature of this callback is</dd>
</dl> <dl> 
<dt><i>{*}cmdprefix</i> <i>text</i> <i>errvar</i></dt> 
<dd>where <i>text</i> is the string to validate, and <i>errvar</i> the name of a variable the callback can store an error message into when it detects invalid data. <p>The widget expects that the callback returns a boolean value, where <b>true</b> indicates that <i>text</i> is valid.</p> </dd>
<dd>The default validation, when no callback was specified, will treat the empty string as invalid, and everything else as valid. <p><i>Please note</i> that the widget will prevent the entry of duplicate values into the main list, regardless of the validity of the input otherwise. This is in keeping with that this widget is meant for the entry of unordered lists, essentially a set of strings.</p> </dd></dl>
<dl> 
<dt><b>-transform</b> cmdprefix</dt> 
<dd>This option specifies a callback which is invoked whenever a newly entered element is moved from the entry field to the main list, or the entry field is validated, as part of a check for duplicates, if such are not allowed. The callback is given the text in the entry field and has to return the text which is actually added to, or checked against the list. <p>The use case for this callback is essentially <i>input normalization</i>. The most simple case of such would be, for example the use of</p> </dd>
</dl> <pre>string tolower</pre> <dl> 
<dt>to</dt> 
<dd>case on the data. More complex example can be thought of, like rewriting of multiple syntaxes of input to a canonical form. The signature of this callback is</dd>
</dl> <dl> 
<dt><i>{*}cmdprefix</i> <i>text</i></dt> 
<dd>where <i>text</i> is the string to transform. <p>The widget expects that the callback returns the transformed string.</p> </dd>
</dl> <p>The default is to not transform the entered strings.</p>
<dl> 
<dt><b>-browse</b> cmdprefix</dt> 
<dd>If this option is specified the widget will display a &quot;Search&quot; button and invoke the callback provided by the option whenever the user clicks on that button. The signature of the callback is</dd>
</dl> <dl> 
<dt><i>{*}cmdprefix</i> <i>cookievar</i></dt> 
<dd>where the cookie variable provides access to context information the callback may wish to preserve between invokations. The initial value stored in the variable is the empty string. After that it is whatever the callback wishes to store. <p>The widget expects that the callback returns a list of strings, which are then added to the list, modulo validity and duplicate checks.</p> </dd>
</dl> <p>By default there is no browse callback and no button shown.</p> <h3>WIDGET GENERAL OPTIONS</h3>
<dl> 
<dt><b>-listvariable</b> varname</dt> 
<dd>This option specifies the variable holding the list to be manipulated by the widget. Any changes to the list outside of the widget are automatically imported into the widget. Similarly, all changes made to the list by the widget are automatically exported to this variable.</dd> 
<dt><b>-state</b> normal|disabled</dt> 
<dd>This option specifies the status of the widget, <b>normal</b> (= active), or <b>disabled</b>. A disabled widget can not be edited. <p>The default is <b>normal</b>.</p> </dd> 
<dt><b>-height</b> integer</dt> 
<dd>This option specifies the height of the internal listbox, in lines. <p>The default is <b>20</b>.</p> </dd> 
<dt><b>-skin-add</b> string</dt> 
 
<dt><b>-skin-remove</b> string</dt> 
 
<dt><b>-skin-up</b> string</dt> 
 
<dt><b>-skin-down</b> string</dt> 
 
<dt><b>-skin-browse</b> string</dt> 
 
<dt><b>-skin-tip-add</b> string</dt> 
 
<dt><b>-skin-tip-remove</b> string</dt> 
 
<dt><b>-skin-tip-up</b> string</dt> 
 
<dt><b>-skin-tip-down</b> string</dt> 
 
<dt><b>-skin-tip-browse</b> string</dt> 
 
<dt><b>-skin-tip-main</b> string</dt> 
 
<dt><b>-skin-tip-entry</b> string</dt> 
 
<dt><b>-skin-tip-list</b> string</dt> 
 
<dt><b>-skin-tip-empty</b> string</dt> 
 
<dt><b>-skin-tip-duplicate</b> string</dt> 
 
<dt><b>-skin-tip-add-none</b> string</dt> 
 
<dt><b>-skin-tip-remove-none</b> string</dt> 
 
<dt><b>-skin-img-add</b> image</dt> 
 
<dt><b>-skin-img-remove</b> image</dt> 
 
<dt><b>-skin-img-up</b> string</dt> 
 
<dt><b>-skin-img-down</b> string</dt> 
 
<dt><b>-skin-img-browse</b> string</dt> 
 
<dt><b>-skin-invalid-color</b> color</dt> 
<dd>These options all modify the appearance of the widget, i.e. its skin. <p>All options taking a string argument influence the various labels shown, with the <b>-skin-tip-*</b> options influencing the tooltips shown on hovering the over various parts in particular.</p> <p>All the strings are run through <b>msgcat</b> first, enabling text localization through message catalogs. The default values are keys into the message catalogs which are part of the package itself.</p> <p>The options taking images modify the images shown on the buttons for adding and removing elements of the list. They default to the PNG images distributed with the package itself.</p> <p>The single option taking a color value modifies the color used to highlight invalid data entered into the internal entry field of the widget. This option defaults to <b>yellow</b>.</p> </dd>
</dl>   <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widget::listentry</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>data entry lists, data entry ordered list, data entry set of strings, data entry unordered list, list entry panel, set entry panel, widget</p>
