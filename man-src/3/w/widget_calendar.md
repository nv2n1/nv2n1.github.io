---
title: "widget_calendar(3)"
name: "widget_calendar"
section: "3"
letter: "w"
url: "/docs/linux/man/3-widget_calendar/"
description: "widget_calendar – Calendar Megawidget"
---

<p>widget_calendar – Calendar Megawidget</p> <h2>SYNOPSIS</h2>
<p>package require Tcl 8.4</p><p>package require Tk 8.4</p><p>package require widget ?3.0?</p><p>package require widget::calendar ?1.0.2?</p><p>widget::calendar pathname ?options?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>This package provides a calendar megawidget (snidget).</p>
<dl> 
<dt><b>widget::calendar</b> <i>pathname</i> ?options?</dt> 

</dl> <h2>WIDGET OPTIONS</h2>
<dl> 
<dt><b>-command</b></dt> 
<dd>A script to evaluate when a date was selected.</dd> 
<dt><b>-dateformat</b></dt> 
<dd>The format of the date that is returned. Default: %m/%d/%Y.</dd> 
<dt><b>-firstday</b></dt> 
<dd>Set first day the week, Either sunday or monday. It defaults to monday.</dd> 
<dt><b>-font</b></dt> 
<dd>Select the font used in the widget. It defaults to Helvetica 9.</dd> 
<dt><b>-highlightcolor</b></dt> 
<dd>Selects the background color for the day that has been selected. Default: #FFCC00</dd> 
<dt><b>-language</b></dt> 
<dd>Specify language of the calendar contents. The language is specified by abbreviations of the languge, for example: en - english, de - german ... It defaults to en. <p>Supported languages: de en es fr gr he it ja sv pl pt zh fi tr nl ru crk crx-nak crx-lhe</p> </dd> 
<dt><b>-shadecolor</b></dt> 
<dd>Selects the color of the parts that have a shaded background. Default: #888888</dd> 
<dt><b>-showpast</b></dt> 
<dd>Specify if the past shall be shown. It is a boolean value and defaults to 1.</dd> 
<dt><b>-textvariable</b></dt> 
<dd>Specifies the name of a variable whose value is linked to the entry widget's contents. Whenever the variable changes value, the widget's contents are updated, and vice versa.</dd>
</dl> <h2>WIDGET COMMAND</h2>
<p><i>pathname</i> <b>get</b> ?<i>what</i>?</p>
<p>Returns a part of the selected date or 'all'. The argument <i>what</i> selects the part. Valid values for <i>what</i> are: day, month, year and all. ´all' is the default and returns the complete date in the format given with -dateformat.</p> <h2>DEFAULT BINDINGS</h2>
<p>On creation of the calendar widget the following bindings are installed. When pressing a key the command is invoked and the textvariable is updated. updated.</p>
<ul> <li>Home - Move to the current date</li> <li>Up - Move to week before current date</li> <li>Down - Move to week after current date</li> <li>Left - Move to day before current date</li> <li>Right - Move to day after current date</li> <li>Control-Left - Move to month before current date</li> <li>Control-Right - Move to month after current date</li> <li>Control-Up - Move to year before current date</li> <li>Control-Down - Move to year after current date</li>
</ul> <h2>EXAMPLE</h2> <pre>    package require widget::calendar ; # or widget::all
    set t [widget::calendar .t]
    pack $t -fill x -expand 1
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>widget::calendar</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>KEYWORDS</h2>
<p>calendar, date, megawidget, snit, widget</p> <h2>CATEGORY</h2>
<p>Widget</p>
