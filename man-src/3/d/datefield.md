---
title: "datefield(3)"
name: "datefield"
section: "3"
letter: "d"
url: "/docs/linux/man/3-datefield/"
description: "datefield – Tk datefield widget"
---

<p>datefield – Tk datefield widget</p> <h2>SYNOPSIS</h2>
<p>package require Tk</p><p>package require datefield ?0.3?</p><p>::datefield::datefield widgetpath ?options?</p><p>-format</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>datefield</b> package provides the datefield widget which is an enhanced text entry widget for the purpose of date entry. There are three valid formats for the dates which can be entered:</p>
<dl> 
<dt>[1]</dt> 
<dd>English form MM/DD/YYYY using <i>-format &quot;%m/%d/%Y&quot;</i> (default)</dd> 
<dt>[2]</dt> 
<dd>German form DD.MM.YYYY using <i>-format &quot;%d.%m.%Y&quot;</i></dd> 
<dt>[3]</dt> 
<dd>ISO form YYYY-MM-DD using <i>-format &quot;%Y-%m-%d&quot;</i></dd>
</dl>
<p>The datefield widget is, in fact, just an entry widget with specialized bindings. This means all the command and options for an entry widget apply equally here.</p> <h2>COMMANDS</h2>
<dl> 
<dt><b>::datefield::datefield</b> <i>widgetpath</i> ?<i>options</i>?</dt> 
<dd>Creates and configures a date field widget.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><i>-format</i></dt> 
<dd>One of &quot;%m/%d/%Y&quot; (English, default if option left), &quot;%d.%m.%Y&quot; (German), or &quot;%Y-%m-%d&quot; (ISO).</dd>
</dl>
<p>See the <b>entry</b> manual entry for details on all remaining/available options.</p> <h2>EXAMPLE</h2> <pre> package require datefield
 wm title . &quot;Datefield example&quot;
 proc DayOfWeek {args} {
     set now [clock scan $::myDate]
     set ::myDate2 [clock format $now -format %A]
 }
 trace variable myDate w DayOfWeek
 ::datefield::datefield .df -textvariable myDate -format &quot;%m/%d/%Y&quot;
 label .l1 -text &quot;Enter a date:&quot;   -anchor e
 label .l2 -text &quot;That date is a:&quot; -anchor e
 label .l3 -textvariable myDate2 -relief sunken -width 12
 grid .l1 .df -sticky ew
 grid .l2 .l3 -sticky ew
 focus .df
</pre> <h2>BUGS, IDEAS, FEEDBACK</h2>
<p>This document, and the package it describes, will undoubtedly contain bugs and other problems. Please report such in the category <i>datefield</i> of the <i>Tklib Trackers</i> [http://core.tcl.tk/tklib/reportlist]. Please also report any ideas for enhancements you may have for either package and/or documentation.</p> <h2>SEE ALSO</h2>
<p>clock(3tcl), entry(3tk)</p> <h2>KEYWORDS</h2>
<p>clock, date, dateentry, entry, widget</p> <h2>CATEGORY</h2>
<p>Widget</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) Keith Vetter &lt;keith@ebook.gemstar.com&gt;
Copyright (c) Thomas Wunderlich &lt;tcl.tk@blindenfreizeiten.de&gt;
</pre>
