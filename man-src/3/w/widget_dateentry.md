---
title: "widget_dateentry(3)"
name: "widget_dateentry"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget_dateentry/"
description: "widget_dateentry – Date Entry Megawidget"
---

<p>widget_dateentry – Date Entry Megawidget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require widget ?3.0?</p><p>package require widget::dateentry ?0.98?</p><p>widget::dateentry pathname ?options?</p><p>pathname get</p><p>pathname set date</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a dateentry megawidget (snidget). It is based on an ttk::entry. All widget commands of the ttk::entry are available for the dateentry.</p>
<dl> 
<dt><b>widget::dateentry</b> <i>pathname</i> ?options?</dt> 

</dl> <h2>WIDGET OPTIONS</h2>
<dl> 
<dt><b>-command</b></dt> 
<dd>A command prefix to evaluate when a date was selected. The command prefix is executed in the global namespace and given two arguments, the raw date in seconds, and the formatted date, as per option <b>-dateformat</b>.</dd> 
<dt><b>-dateformat</b></dt> 
<dd>The format of the date that is entered or returned. Default: %m/%d/%Y.</dd> 
<dt><b>-firstday</b></dt> 
<dd>See the <b>widget::calendar</b> man page.</dd> 
<dt><b>-font</b></dt> 
<dd>Select the font used in the widget. It defaults to Helvetica 9.</dd> 
<dt><b>-highlightcolor</b></dt> 
<dd>See the <b>widget::calendar</b> man page. See the calendar man page.</dd> 
<dt><b>-language</b></dt> 
<dd>See the <b>widget::calendar</b> man page.</dd> 
<dt><b>-shadecolor</b></dt> 
<dd>See the <b>widget::calendar</b> man page.</dd> 
<dt><b>-showpast</b></dt> 
<dd>See the <b>widget::calendar</b> man page.</dd> 
<dt><b>-textvariable</b></dt> 
<dd>Specifies the name of a variable whose value is linked to the entry widget's contents. Whenever the variable changes value, the widget's contents are updated, and vice versa.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<dl> 
<dt><i>pathname</i> <b>get</b></dt> 
<dd>Returns the selected date.</dd> 
<dt><i>pathname</i> <b>set</b> <i>date</i></dt> 
<dd>Programmatically sets a new date. Expects that the date is in the same format as configured by option <b>-dateformat</b>. <p>The same effect can also be achieved by setting a linked <b>-textvariable</b>.</p> </dd>
</dl> <h2>DEFAULT BINDINGS</h2>
<p>On creation of the dateentry widget the following bindings are installed. For navigation within the calendar, see its manpage.</p>
<ul> <li>Button-1 - Accept and select the date and close the calendar window.</li> <li>Return, space - Accept the selected date and close the calendar window</li> <li>Escape - Close calendar window</li> <li>Control-space - Show calendar window</li>
</ul> <h2>EXAMPLE</h2> <pre>    package require widget::dateentry; # or widget::all
    set t [widget::dateentry .de]
    pack $t -fill x -expand 1
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widget::dateentry</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>date, dateentry, megawidget, snit, widget</p> <h2>CATEGORY</h2>
<p>Widget</p>
