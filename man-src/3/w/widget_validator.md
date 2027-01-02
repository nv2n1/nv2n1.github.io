---
title: "widget_validator(3)"
name: "widget_validator"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget_validator/"
description: "widget_validator – widget::validator behaviour"
---

<p>widget_validator – widget::validator behaviour</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.5</p><p>package require Tk 8.5</p><p>package require widget::validator ?0.1?</p><p>widget::validator attach w color cmdprefix</p><p>widget::validator detach w</p><p>widget::validator validate w</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a unified validation API for <b>ttk</b>'s entry and combobox widgets.</p>
<p>Please note that the validation behaviour defined in this package will not reject invalid edits. It will only highlight the entry containing invalid data and set the proper state flag.</p>
<p>It is the responsibility of the using package or application to decide how and when to actually reject such invalid content.</p>
<dl> 
<dt><b>widget::validator</b> <b>attach</b> <i>w</i> <i>color</i> <i>cmdprefix</i></dt> 
<dd>This method adds a validating behaviour to the widget <i>w</i>. <p>Whenever the content of the widget's entry field changes the specified <i>cmdprefix</i> is invoked and has to return a boolean value, where <b>true</b> means that content is ok, and <b>false</b> that the content is invalid. For more information on the command prefix see section <b>Validation</b>. In case of the latter the background color of the entry field is changed to <i>color</i> to indicate the invalidity.</p> <p>The system does not support nesting of validators on a widget, nor the attachment of multiple validators. To change validating conditions <b>detach</b> the current validator first before attaching the new.</p> <p>An error is thrown if the widget has already validating behaviour attached to it.</p> <p>The result of the method is the empty string.</p> <p>To achieve its aims the package overrides various configuration options of the widget the behaviour is attached to. These options are restored to their previous values on <b>detach</b>.</p> <p>If other behaviours are attached the validator may be rendered temporarily (partially) non-functional. Similarly, if the validator is detached while a different behaviour is also attached its restoration of configuration settings may render the other non-functional</p> </dd> 
<dt><b>widget::validator</b> <b>detach</b> <i>w</i></dt> 
<dd>This method removes the validating behaviour from the widget <i>w</i> and restores it to its original state. <p>An error is thrown if the widget has no validating behaviour attached to it.</p> <p>The result of the method is the empty string.</p> </dd> 
<dt><b>widget::validator</b> <b>validate</b> <i>w</i></dt> 
<dd>Invoking this method forces a validation of the widget <i>w</i>, assuming that it has a validator behaviour attached to it. <p>The result of the method is the empty string.</p> </dd>
</dl> <h2>VALIDATION</h2>
<p>The command prefix for used for validation has to have the following signature:</p>
<dl> 
<dt>{*}<i>cmdprefix</i> <i>text</i></dt> 
<dd>The argument is the text to validate. <p>The result of the callback has to be a boolean value where <b>true</b> means that <i>text</i> is ok, and <b>false</b> that <i>text</i> is invalid.</p> </dd>
</dl> <h2>EXAMPLE</h2> <pre>package require Tk 8.5
package require widget::validator
set TE {}
set TC {}
ttk::entry    .e -textvariable TE
ttk::combobox .c -textvariable TC -values {fruit vegetable corn}
ttk::combobox .n -values {fruit vegetable corn}
ttk::button   .x -command ::exit -text Exit
pack .e -expand 1 -fill both -side top
pack .c -expand 1 -fill both -side top
pack .n -expand 1 -fill both -side top
pack .x -expand 1 -fill both -side top
widget::validator attach .e lightblue {apply {text {
    expr {$text ne {}}
}}}
widget::validator attach .c yellow {apply {text {
    expr {$text ni {{} hello world}}
}}}
widget::validator attach .n pink {apply {text {
    expr {$text ni {{} blub}}
}}}
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widget::validator</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>invalid, state management, ttk::combobox, ttk::entry, validation, widget validation</p>
